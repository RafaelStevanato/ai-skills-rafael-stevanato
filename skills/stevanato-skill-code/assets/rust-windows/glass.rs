use eframe::egui::{
    Color32, ColorImage, Context, Painter, Rect, Shape, TextureHandle, TextureOptions,
    emath::RectTransform,
    epaint::{PathStroke, RectShape, tessellator::path},
    vec2,
};
use image::DynamicImage;

pub struct Glass {
    art: TextureHandle,
    frost: TextureHandle,
}

impl Glass {
    pub fn from_png(ctx: &Context, bytes: &[u8]) -> image::ImageResult<Self> {
        let mut source = image::load_from_memory_with_format(bytes, image::ImageFormat::Png)?;
        let limit = ctx.input(|i| i.max_texture_side as u32);
        if source.width().max(source.height()) > limit {
            source = source.thumbnail(limit, limit);
        }
        let upload = |name: &str, image: DynamicImage| {
            let rgba = image.into_rgba8();
            let size = [rgba.width() as usize, rgba.height() as usize];
            let pixels = ColorImage::from_rgba_unmultiplied(size, &rgba);
            ctx.load_texture(name, pixels, TextureOptions::LINEAR)
        };
        Ok(Self {
            frost: upload("glass-frost", source.thumbnail(360, 225).blur(3.1)),
            art: upload("glass-art", source),
        })
    }

    fn uv(&self, screen: Rect, area: Rect) -> Rect {
        // invariante: a janela inteira define a escala até quando o painel está recortado.
        let size = self.art.size_vec2();
        let cover = size * (screen.size() / size).max_elem();
        let bounds = Rect::from_center_size(screen.center(), cover);
        let unit = Rect::from_x_y_ranges(0.0..=1.0, 0.0..=1.0);
        RectTransform::from_to(bounds, unit).transform_rect(area)
    }

    pub fn background(&self, painter: &Painter) {
        let screen = painter.ctx().content_rect();
        if screen.is_positive() {
            painter.image(
                self.art.id(),
                screen,
                self.uv(screen, screen),
                Color32::WHITE,
            );
        }
    }

    pub fn pane(&self, painter: &Painter, rect: Rect, radius: u8) {
        let screen = painter.ctx().content_rect();
        if !screen.is_positive() || !rect.is_positive() || !painter.clip_rect().intersects(rect) {
            return;
        }
        let inset = 4.0_f32.min(rect.size().min_elem() * 0.1);
        let uv = self.uv(screen, rect.shrink(inset));
        let shadow = rect.translate(vec2(0.0, 5.0));
        painter.add(
            RectShape::filled(shadow, radius, Color32::from_black_alpha(56)).with_blur_width(14.0),
        );
        painter
            .add(RectShape::filled(rect, radius, Color32::WHITE).with_texture(self.frost.id(), uv));
        painter.rect_filled(
            rect,
            radius,
            Color32::from_rgba_unmultiplied(45, 46, 52, 116),
        );

        let r = f32::from(radius).min(rect.size().min_elem() * 0.5);
        let core = Rect::from_center_size(rect.center(), rect.size() - vec2(r, r) * 2.0);
        let mut edge = Vec::new();
        path::rounded_rectangle(&mut edge, rect, r.into());
        let rim = PathStroke::new_uv(1.3_f32, move |_, p| {
            let normal = (p - core.clamp(p)).normalized();
            // motivo: fio de 7% em volta e luz de 17% só no alto, as medidas do padrão da casa
            let light = (-normal.y).max(0.0).powi(6);
            Color32::from_white_alpha((18.0 + 25.0 * light) as u8)
        });
        painter.add(Shape::closed_line(edge, rim));
    }
}
