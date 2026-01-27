<?php
if ( ! defined( 'ABSPATH' ) ) {
    exit;
}

class Dev_CTA_Settings {

    public static function get( $key, $default = '' ) {
        return get_option( 'dev_cta_' . $key, $default );
    }

    public static function sanitize_phone( $value ) {
        return preg_replace( '/[^0-9+]/', '', sanitize_text_field( $value ) );
    }

    public static function sanitize_hex_color( $color ) {
        if ( preg_match( '/^#([A-Fa-f0-9]{3}){1,2}$/', $color ) ) {
            return $color;
        }
        return '';
    }

    public static function get_all() {
        return array(
            'whatsapp_number' => self::get( 'whatsapp_number' ),
            'phone_number'    => self::get( 'phone_number' ),
            'whatsapp_color'  => self::get( 'whatsapp_color', '#25D366' ),
            'phone_color'     => self::get( 'phone_color', '#0088cc' ),
            'position'        => self::get( 'position', 'right' ),
            'whatsapp_text'   => self::get( 'whatsapp_text', 'Chat on WhatsApp' ),
            'phone_text'      => self::get( 'phone_text', 'Call Us' ),
            'enabled'         => self::get( 'enabled', '1' ),
            'show_on_mobile'  => self::get( 'show_on_mobile', '1' ),
            'show_on_desktop' => self::get( 'show_on_desktop', '1' ),
        );
    }
}
