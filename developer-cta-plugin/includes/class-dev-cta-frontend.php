<?php
if ( ! defined( 'ABSPATH' ) ) {
    exit;
}

class Dev_CTA_Frontend {

    public function __construct() {
        add_action( 'wp_enqueue_scripts', array( $this, 'enqueue_assets' ) );
        add_action( 'wp_footer', array( $this, 'render_cta' ) );
    }

    public function enqueue_assets() {
        if ( Dev_CTA_Settings::get( 'enabled', '1' ) !== '1' ) {
            return;
        }

        wp_enqueue_style(
            'dev-cta-style',
            DEV_CTA_PLUGIN_URL . 'assets/css/frontend.css',
            array(),
            DEV_CTA_VERSION
        );

        wp_enqueue_script(
            'dev-cta-script',
            DEV_CTA_PLUGIN_URL . 'assets/js/frontend.js',
            array(),
            DEV_CTA_VERSION,
            true
        );

        wp_localize_script( 'dev-cta-script', 'devCtaData', array(
            'ajax_url' => admin_url( 'admin-ajax.php' ),
            'nonce'    => wp_create_nonce( 'dev_cta_nonce' ),
        ) );
    }

    public function render_cta() {
        $settings = Dev_CTA_Settings::get_all();

        if ( $settings['enabled'] !== '1' ) {
            return;
        }

        $whatsapp = $settings['whatsapp_number'];
        $phone    = $settings['phone_number'];

        if ( empty( $whatsapp ) && empty( $phone ) ) {
            return;
        }

        $position      = $settings['position'] === 'left' ? 'left' : 'right';
        $wa_color       = esc_attr( $settings['whatsapp_color'] );
        $phone_color    = esc_attr( $settings['phone_color'] );
        $show_mobile    = $settings['show_on_mobile'] === '1';
        $show_desktop   = $settings['show_on_desktop'] === '1';

        $visibility_class = '';
        if ( ! $show_mobile ) {
            $visibility_class .= ' dev-cta-hide-mobile';
        }
        if ( ! $show_desktop ) {
            $visibility_class .= ' dev-cta-hide-desktop';
        }

        echo '<div id="dev-cta-wrapper" class="dev-cta-' . esc_attr( $position ) . esc_attr( $visibility_class ) . '">';

        if ( ! empty( $whatsapp ) ) {
            $wa_link = 'https://wa.me/' . esc_attr( preg_replace( '/[^0-9]/', '', $whatsapp ) );
            echo '<a href="' . esc_url( $wa_link ) . '" target="_blank" rel="noopener noreferrer" '
                . 'class="dev-cta-btn dev-cta-whatsapp" '
                . 'data-cta-type="whatsapp" '
                . 'style="background-color:' . $wa_color . ';" '
                . 'title="' . esc_attr( $settings['whatsapp_text'] ) . '">'
                . '<svg xmlns="http://www.w3.org/2000/svg" width="28" height="28" viewBox="0 0 24 24" fill="white">'
                . '<path d="M17.472 14.382c-.297-.149-1.758-.867-2.03-.967-.273-.099-.471-.148-.67.15-.197.297-.767.966-.94 1.164-.173.199-.347.223-.644.075-.297-.15-1.255-.463-2.39-1.475-.883-.788-1.48-1.761-1.653-2.059-.173-.297-.018-.458.13-.606.134-.133.298-.347.446-.52.149-.174.198-.298.298-.497.099-.198.05-.371-.025-.52-.075-.149-.669-1.612-.916-2.207-.242-.579-.487-.5-.669-.51-.173-.008-.371-.01-.57-.01-.198 0-.52.074-.792.372-.272.297-1.04 1.016-1.04 2.479 0 1.462 1.065 2.875 1.213 3.074.149.198 2.096 3.2 5.077 4.487.709.306 1.262.489 1.694.625.712.227 1.36.195 1.871.118.571-.085 1.758-.719 2.006-1.413.248-.694.248-1.289.173-1.413-.074-.124-.272-.198-.57-.347m-5.421 7.403h-.004a9.87 9.87 0 01-5.031-1.378l-.361-.214-3.741.982.998-3.648-.235-.374a9.86 9.86 0 01-1.51-5.26c.001-5.45 4.436-9.884 9.888-9.884 2.64 0 5.122 1.03 6.988 2.898a9.825 9.825 0 012.893 6.994c-.003 5.45-4.437 9.884-9.885 9.884m8.413-18.297A11.815 11.815 0 0012.05 0C5.495 0 .16 5.335.157 11.892c0 2.096.547 4.142 1.588 5.945L.057 24l6.305-1.654a11.882 11.882 0 005.683 1.448h.005c6.554 0 11.89-5.335 11.893-11.893a11.821 11.821 0 00-3.48-8.413z"/>'
                . '</svg>'
                . '<span class="dev-cta-label">' . esc_html( $settings['whatsapp_text'] ) . '</span>'
                . '</a>';
        }

        if ( ! empty( $phone ) ) {
            $tel_link = 'tel:' . esc_attr( preg_replace( '/[^0-9+]/', '', $phone ) );
            echo '<a href="' . esc_url( $tel_link ) . '" '
                . 'class="dev-cta-btn dev-cta-phone" '
                . 'data-cta-type="phone" '
                . 'style="background-color:' . $phone_color . ';" '
                . 'title="' . esc_attr( $settings['phone_text'] ) . '">'
                . '<svg xmlns="http://www.w3.org/2000/svg" width="28" height="28" viewBox="0 0 24 24" fill="white">'
                . '<path d="M6.62 10.79c1.44 2.83 3.76 5.14 6.59 6.59l2.2-2.2c.27-.27.67-.36 1.02-.24 1.12.37 2.33.57 3.57.57.55 0 1 .45 1 1V20c0 .55-.45 1-1 1-9.39 0-17-7.61-17-17 0-.55.45-1 1-1h3.5c.55 0 1 .45 1 1 0 1.25.2 2.45.57 3.57.11.35.03.74-.25 1.02l-2.2 2.2z"/>'
                . '</svg>'
                . '<span class="dev-cta-label">' . esc_html( $settings['phone_text'] ) . '</span>'
                . '</a>';
        }

        echo '</div>';
    }
}
