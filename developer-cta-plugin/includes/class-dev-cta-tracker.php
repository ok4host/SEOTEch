<?php
if ( ! defined( 'ABSPATH' ) ) {
    exit;
}

class Dev_CTA_Tracker {

    public function __construct() {
        add_action( 'wp_ajax_dev_cta_track', array( $this, 'track_click' ) );
        add_action( 'wp_ajax_nopriv_dev_cta_track', array( $this, 'track_click' ) );
    }

    public function track_click() {
        check_ajax_referer( 'dev_cta_nonce', 'nonce' );

        $allowed_types = array( 'whatsapp', 'phone' );
        $cta_type = isset( $_POST['cta_type'] ) ? sanitize_text_field( wp_unslash( $_POST['cta_type'] ) ) : '';

        if ( ! in_array( $cta_type, $allowed_types, true ) ) {
            wp_send_json_error( 'Invalid CTA type' );
        }

        $page_url     = isset( $_POST['page_url'] ) ? esc_url_raw( wp_unslash( $_POST['page_url'] ) ) : '';
        $referrer     = isset( $_POST['referrer'] ) ? esc_url_raw( wp_unslash( $_POST['referrer'] ) ) : '';
        $utm_source   = isset( $_POST['utm_source'] ) ? sanitize_text_field( wp_unslash( $_POST['utm_source'] ) ) : '';
        $utm_medium   = isset( $_POST['utm_medium'] ) ? sanitize_text_field( wp_unslash( $_POST['utm_medium'] ) ) : '';
        $utm_campaign = isset( $_POST['utm_campaign'] ) ? sanitize_text_field( wp_unslash( $_POST['utm_campaign'] ) ) : '';
        $utm_term     = isset( $_POST['utm_term'] ) ? sanitize_text_field( wp_unslash( $_POST['utm_term'] ) ) : '';
        $utm_content  = isset( $_POST['utm_content'] ) ? sanitize_text_field( wp_unslash( $_POST['utm_content'] ) ) : '';
        $gclid        = isset( $_POST['gclid'] ) ? sanitize_text_field( wp_unslash( $_POST['gclid'] ) ) : '';
        $fbclid       = isset( $_POST['fbclid'] ) ? sanitize_text_field( wp_unslash( $_POST['fbclid'] ) ) : '';

        // Hash IP for privacy
        $ip = isset( $_SERVER['REMOTE_ADDR'] ) ? sanitize_text_field( wp_unslash( $_SERVER['REMOTE_ADDR'] ) ) : '';
        $ip_hash = hash( 'sha256', $ip . wp_salt( 'auth' ) );

        $user_agent = isset( $_SERVER['HTTP_USER_AGENT'] ) ? sanitize_text_field( wp_unslash( $_SERVER['HTTP_USER_AGENT'] ) ) : '';

        global $wpdb;
        $table = $wpdb->prefix . 'dev_cta_clicks';

        // Rate limit: max 10 clicks per IP hash per minute
        $recent = $wpdb->get_var( $wpdb->prepare(
            "SELECT COUNT(*) FROM {$table} WHERE ip_hash = %s AND clicked_at > DATE_SUB(NOW(), INTERVAL 1 MINUTE)",
            $ip_hash
        ) );

        if ( (int) $recent >= 10 ) {
            wp_send_json_error( 'Rate limited' );
        }

        $wpdb->insert(
            $table,
            array(
                'cta_type'     => $cta_type,
                'page_url'     => $page_url,
                'referrer'     => $referrer,
                'utm_source'   => $utm_source,
                'utm_medium'   => $utm_medium,
                'utm_campaign' => $utm_campaign,
                'utm_term'     => $utm_term,
                'utm_content'  => $utm_content,
                'gclid'        => $gclid,
                'fbclid'       => $fbclid,
                'user_agent'   => $user_agent,
                'ip_hash'      => $ip_hash,
                'clicked_at'   => current_time( 'mysql' ),
            ),
            array( '%s', '%s', '%s', '%s', '%s', '%s', '%s', '%s', '%s', '%s', '%s', '%s', '%s' )
        );

        wp_send_json_success( 'Tracked' );
    }

    public static function get_stats( $days = 30 ) {
        global $wpdb;
        $table = $wpdb->prefix . 'dev_cta_clicks';

        $summary = $wpdb->get_results( $wpdb->prepare(
            "SELECT cta_type, COUNT(*) as total
             FROM {$table}
             WHERE clicked_at >= DATE_SUB(NOW(), INTERVAL %d DAY)
             GROUP BY cta_type",
            $days
        ) );

        $daily = $wpdb->get_results( $wpdb->prepare(
            "SELECT DATE(clicked_at) as click_date, cta_type, COUNT(*) as total
             FROM {$table}
             WHERE clicked_at >= DATE_SUB(NOW(), INTERVAL %d DAY)
             GROUP BY click_date, cta_type
             ORDER BY click_date ASC",
            $days
        ) );

        $by_source = $wpdb->get_results( $wpdb->prepare(
            "SELECT utm_source, cta_type, COUNT(*) as total
             FROM {$table}
             WHERE clicked_at >= DATE_SUB(NOW(), INTERVAL %d DAY) AND utm_source != ''
             GROUP BY utm_source, cta_type
             ORDER BY total DESC
             LIMIT 50",
            $days
        ) );

        $by_campaign = $wpdb->get_results( $wpdb->prepare(
            "SELECT utm_campaign, cta_type, COUNT(*) as total
             FROM {$table}
             WHERE clicked_at >= DATE_SUB(NOW(), INTERVAL %d DAY) AND utm_campaign != ''
             GROUP BY utm_campaign, cta_type
             ORDER BY total DESC
             LIMIT 50",
            $days
        ) );

        $google_ads = $wpdb->get_var( $wpdb->prepare(
            "SELECT COUNT(*) FROM {$table}
             WHERE clicked_at >= DATE_SUB(NOW(), INTERVAL %d DAY) AND gclid != ''",
            $days
        ) );

        $facebook = $wpdb->get_var( $wpdb->prepare(
            "SELECT COUNT(*) FROM {$table}
             WHERE clicked_at >= DATE_SUB(NOW(), INTERVAL %d DAY) AND fbclid != ''",
            $days
        ) );

        $top_pages = $wpdb->get_results( $wpdb->prepare(
            "SELECT page_url, COUNT(*) as total
             FROM {$table}
             WHERE clicked_at >= DATE_SUB(NOW(), INTERVAL %d DAY)
             GROUP BY page_url
             ORDER BY total DESC
             LIMIT 20",
            $days
        ) );

        return array(
            'summary'     => $summary,
            'daily'       => $daily,
            'by_source'   => $by_source,
            'by_campaign' => $by_campaign,
            'google_ads'  => (int) $google_ads,
            'facebook'    => (int) $facebook,
            'top_pages'   => $top_pages,
        );
    }
}
