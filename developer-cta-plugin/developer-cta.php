<?php
/**
 * Plugin Name: Developer CTA - WhatsApp & Call Buttons
 * Plugin URI: https://developer-cta.com
 * Description: Floating CTA buttons for WhatsApp and Phone calls with click tracking, color customization, and Google Ads/Social Media campaign compatibility.
 * Version: 1.0.0
 * Author: Developer
 * Author URI: https://developer-cta.com
 * License: GPL v2 or later
 * License URI: https://www.gnu.org/licenses/gpl-2.0.html
 * Text Domain: developer-cta
 * Domain Path: /languages
 * Requires at least: 4.7
 * Requires PHP: 7.0
 * Tested up to: 6.7
 */

if ( ! defined( 'ABSPATH' ) ) {
    exit;
}

define( 'DEV_CTA_VERSION', '1.0.0' );
define( 'DEV_CTA_PLUGIN_DIR', plugin_dir_path( __FILE__ ) );
define( 'DEV_CTA_PLUGIN_URL', plugin_dir_url( __FILE__ ) );
define( 'DEV_CTA_PLUGIN_BASENAME', plugin_basename( __FILE__ ) );

require_once DEV_CTA_PLUGIN_DIR . 'includes/class-dev-cta-settings.php';
require_once DEV_CTA_PLUGIN_DIR . 'includes/class-dev-cta-tracker.php';
require_once DEV_CTA_PLUGIN_DIR . 'includes/class-dev-cta-frontend.php';

if ( is_admin() ) {
    require_once DEV_CTA_PLUGIN_DIR . 'admin/class-dev-cta-admin.php';
    new Dev_CTA_Admin();
}

new Dev_CTA_Frontend();
new Dev_CTA_Tracker();

register_activation_hook( __FILE__, 'dev_cta_activate' );
register_uninstall_hook( __FILE__, 'dev_cta_uninstall' );

function dev_cta_activate() {
    global $wpdb;
    $table = $wpdb->prefix . 'dev_cta_clicks';
    $charset = $wpdb->get_charset_collate();

    $sql = "CREATE TABLE IF NOT EXISTS {$table} (
        id BIGINT UNSIGNED NOT NULL AUTO_INCREMENT,
        cta_type VARCHAR(20) NOT NULL,
        page_url TEXT NOT NULL,
        referrer TEXT,
        utm_source VARCHAR(255) DEFAULT '',
        utm_medium VARCHAR(255) DEFAULT '',
        utm_campaign VARCHAR(255) DEFAULT '',
        utm_term VARCHAR(255) DEFAULT '',
        utm_content VARCHAR(255) DEFAULT '',
        gclid VARCHAR(255) DEFAULT '',
        fbclid VARCHAR(255) DEFAULT '',
        user_agent TEXT,
        ip_hash VARCHAR(64) DEFAULT '',
        clicked_at DATETIME NOT NULL DEFAULT CURRENT_TIMESTAMP,
        PRIMARY KEY (id),
        KEY cta_type (cta_type),
        KEY clicked_at (clicked_at)
    ) {$charset};";

    require_once ABSPATH . 'wp-admin/includes/upgrade.php';
    dbDelta( $sql );

    $defaults = array(
        'dev_cta_whatsapp_number' => '',
        'dev_cta_phone_number'    => '',
        'dev_cta_whatsapp_color'  => '#25D366',
        'dev_cta_phone_color'     => '#0088cc',
        'dev_cta_position'        => 'right',
        'dev_cta_whatsapp_text'   => 'Chat on WhatsApp',
        'dev_cta_phone_text'      => 'Call Us',
        'dev_cta_enabled'         => '1',
        'dev_cta_show_on_mobile'  => '1',
        'dev_cta_show_on_desktop' => '1',
    );

    foreach ( $defaults as $key => $value ) {
        if ( false === get_option( $key ) ) {
            add_option( $key, $value );
        }
    }
}

function dev_cta_uninstall() {
    global $wpdb;
    $wpdb->query( "DROP TABLE IF EXISTS {$wpdb->prefix}dev_cta_clicks" );

    $options = array(
        'dev_cta_whatsapp_number', 'dev_cta_phone_number',
        'dev_cta_whatsapp_color', 'dev_cta_phone_color',
        'dev_cta_position', 'dev_cta_whatsapp_text',
        'dev_cta_phone_text', 'dev_cta_enabled',
        'dev_cta_show_on_mobile', 'dev_cta_show_on_desktop',
    );
    foreach ( $options as $opt ) {
        delete_option( $opt );
    }
}
