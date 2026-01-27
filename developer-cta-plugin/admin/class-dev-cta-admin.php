<?php
if ( ! defined( 'ABSPATH' ) ) {
    exit;
}

class Dev_CTA_Admin {

    public function __construct() {
        add_action( 'admin_menu', array( $this, 'add_menu' ) );
        add_action( 'admin_init', array( $this, 'register_settings' ) );
        add_action( 'admin_enqueue_scripts', array( $this, 'enqueue_admin_assets' ) );
    }

    public function add_menu() {
        add_menu_page(
            __( 'CTA Settings', 'developer-cta' ),
            __( 'CTA Buttons', 'developer-cta' ),
            'manage_options',
            'dev-cta-settings',
            array( $this, 'render_settings_page' ),
            'dashicons-phone',
            80
        );

        add_submenu_page(
            'dev-cta-settings',
            __( 'Click Analytics', 'developer-cta' ),
            __( 'Analytics', 'developer-cta' ),
            'manage_options',
            'dev-cta-analytics',
            array( $this, 'render_analytics_page' )
        );
    }

    public function enqueue_admin_assets( $hook ) {
        if ( strpos( $hook, 'dev-cta' ) === false ) {
            return;
        }
        wp_enqueue_style( 'wp-color-picker' );
        wp_enqueue_script( 'wp-color-picker' );
        wp_enqueue_style(
            'dev-cta-admin',
            DEV_CTA_PLUGIN_URL . 'assets/css/admin.css',
            array(),
            DEV_CTA_VERSION
        );
    }

    public function register_settings() {
        $fields = array(
            'dev_cta_whatsapp_number' => array( $this, 'sanitize_phone' ),
            'dev_cta_phone_number'    => array( $this, 'sanitize_phone' ),
            'dev_cta_whatsapp_color'  => array( $this, 'sanitize_color' ),
            'dev_cta_phone_color'     => array( $this, 'sanitize_color' ),
            'dev_cta_position'        => array( $this, 'sanitize_position' ),
            'dev_cta_whatsapp_text'   => 'sanitize_text_field',
            'dev_cta_phone_text'      => 'sanitize_text_field',
            'dev_cta_enabled'         => array( $this, 'sanitize_checkbox' ),
            'dev_cta_show_on_mobile'  => array( $this, 'sanitize_checkbox' ),
            'dev_cta_show_on_desktop' => array( $this, 'sanitize_checkbox' ),
        );

        foreach ( $fields as $name => $cb ) {
            register_setting( 'dev_cta_settings_group', $name, array(
                'sanitize_callback' => $cb,
            ) );
        }
    }

    public function sanitize_phone( $value ) {
        return preg_replace( '/[^0-9+]/', '', sanitize_text_field( $value ) );
    }

    public function sanitize_color( $value ) {
        if ( preg_match( '/^#([A-Fa-f0-9]{3}){1,2}$/', $value ) ) {
            return $value;
        }
        return '#25D366';
    }

    public function sanitize_position( $value ) {
        return in_array( $value, array( 'left', 'right' ), true ) ? $value : 'right';
    }

    public function sanitize_checkbox( $value ) {
        return $value === '1' ? '1' : '0';
    }

    public function render_settings_page() {
        if ( ! current_user_can( 'manage_options' ) ) {
            return;
        }

        $settings = Dev_CTA_Settings::get_all();
        ?>
        <div class="wrap dev-cta-admin">
            <h1><?php esc_html_e( 'CTA Buttons Settings', 'developer-cta' ); ?></h1>

            <form method="post" action="options.php">
                <?php settings_fields( 'dev_cta_settings_group' ); ?>

                <table class="form-table">
                    <tr>
                        <th scope="row"><?php esc_html_e( 'Enable CTA', 'developer-cta' ); ?></th>
                        <td>
                            <label>
                                <input type="checkbox" name="dev_cta_enabled" value="1" <?php checked( $settings['enabled'], '1' ); ?>>
                                <?php esc_html_e( 'Show CTA buttons on the website', 'developer-cta' ); ?>
                            </label>
                        </td>
                    </tr>

                    <tr>
                        <th scope="row"><?php esc_html_e( 'WhatsApp Number', 'developer-cta' ); ?></th>
                        <td>
                            <input type="text" name="dev_cta_whatsapp_number" value="<?php echo esc_attr( $settings['whatsapp_number'] ); ?>" class="regular-text" placeholder="+966500000000">
                            <p class="description"><?php esc_html_e( 'International format with country code (e.g. +966500000000)', 'developer-cta' ); ?></p>
                        </td>
                    </tr>

                    <tr>
                        <th scope="row"><?php esc_html_e( 'Phone Number', 'developer-cta' ); ?></th>
                        <td>
                            <input type="text" name="dev_cta_phone_number" value="<?php echo esc_attr( $settings['phone_number'] ); ?>" class="regular-text" placeholder="+966500000000">
                            <p class="description"><?php esc_html_e( 'International format with country code', 'developer-cta' ); ?></p>
                        </td>
                    </tr>

                    <tr>
                        <th scope="row"><?php esc_html_e( 'WhatsApp Button Color', 'developer-cta' ); ?></th>
                        <td>
                            <input type="text" name="dev_cta_whatsapp_color" value="<?php echo esc_attr( $settings['whatsapp_color'] ); ?>" class="dev-cta-color-picker" data-default-color="#25D366">
                        </td>
                    </tr>

                    <tr>
                        <th scope="row"><?php esc_html_e( 'Phone Button Color', 'developer-cta' ); ?></th>
                        <td>
                            <input type="text" name="dev_cta_phone_color" value="<?php echo esc_attr( $settings['phone_color'] ); ?>" class="dev-cta-color-picker" data-default-color="#0088cc">
                        </td>
                    </tr>

                    <tr>
                        <th scope="row"><?php esc_html_e( 'WhatsApp Button Text', 'developer-cta' ); ?></th>
                        <td>
                            <input type="text" name="dev_cta_whatsapp_text" value="<?php echo esc_attr( $settings['whatsapp_text'] ); ?>" class="regular-text">
                        </td>
                    </tr>

                    <tr>
                        <th scope="row"><?php esc_html_e( 'Phone Button Text', 'developer-cta' ); ?></th>
                        <td>
                            <input type="text" name="dev_cta_phone_text" value="<?php echo esc_attr( $settings['phone_text'] ); ?>" class="regular-text">
                        </td>
                    </tr>

                    <tr>
                        <th scope="row"><?php esc_html_e( 'Position', 'developer-cta' ); ?></th>
                        <td>
                            <select name="dev_cta_position">
                                <option value="right" <?php selected( $settings['position'], 'right' ); ?>><?php esc_html_e( 'Right', 'developer-cta' ); ?></option>
                                <option value="left" <?php selected( $settings['position'], 'left' ); ?>><?php esc_html_e( 'Left', 'developer-cta' ); ?></option>
                            </select>
                        </td>
                    </tr>

                    <tr>
                        <th scope="row"><?php esc_html_e( 'Visibility', 'developer-cta' ); ?></th>
                        <td>
                            <label>
                                <input type="checkbox" name="dev_cta_show_on_mobile" value="1" <?php checked( $settings['show_on_mobile'], '1' ); ?>>
                                <?php esc_html_e( 'Show on Mobile', 'developer-cta' ); ?>
                            </label>
                            <br>
                            <label>
                                <input type="checkbox" name="dev_cta_show_on_desktop" value="1" <?php checked( $settings['show_on_desktop'], '1' ); ?>>
                                <?php esc_html_e( 'Show on Desktop', 'developer-cta' ); ?>
                            </label>
                        </td>
                    </tr>
                </table>

                <?php submit_button(); ?>
            </form>
        </div>

        <script>
        jQuery(document).ready(function($) {
            $('.dev-cta-color-picker').wpColorPicker();
        });
        </script>
        <?php
    }

    public function render_analytics_page() {
        if ( ! current_user_can( 'manage_options' ) ) {
            return;
        }

        $days  = isset( $_GET['days'] ) ? absint( $_GET['days'] ) : 30;
        if ( $days < 1 || $days > 365 ) {
            $days = 30;
        }
        $stats = Dev_CTA_Tracker::get_stats( $days );

        $wa_total    = 0;
        $phone_total = 0;
        if ( $stats['summary'] ) {
            foreach ( $stats['summary'] as $row ) {
                if ( $row->cta_type === 'whatsapp' ) {
                    $wa_total = (int) $row->total;
                }
                if ( $row->cta_type === 'phone' ) {
                    $phone_total = (int) $row->total;
                }
            }
        }
        ?>
        <div class="wrap dev-cta-admin">
            <h1><?php esc_html_e( 'CTA Click Analytics', 'developer-cta' ); ?></h1>

            <div class="dev-cta-filter">
                <form method="get">
                    <input type="hidden" name="page" value="dev-cta-analytics">
                    <label for="days"><?php esc_html_e( 'Period:', 'developer-cta' ); ?></label>
                    <select name="days" id="days" onchange="this.form.submit()">
                        <option value="7" <?php selected( $days, 7 ); ?>>7 <?php esc_html_e( 'days', 'developer-cta' ); ?></option>
                        <option value="30" <?php selected( $days, 30 ); ?>>30 <?php esc_html_e( 'days', 'developer-cta' ); ?></option>
                        <option value="90" <?php selected( $days, 90 ); ?>>90 <?php esc_html_e( 'days', 'developer-cta' ); ?></option>
                        <option value="365" <?php selected( $days, 365 ); ?>>365 <?php esc_html_e( 'days', 'developer-cta' ); ?></option>
                    </select>
                </form>
            </div>

            <div class="dev-cta-cards">
                <div class="dev-cta-card">
                    <h3><?php esc_html_e( 'WhatsApp Clicks', 'developer-cta' ); ?></h3>
                    <span class="dev-cta-number"><?php echo esc_html( $wa_total ); ?></span>
                </div>
                <div class="dev-cta-card">
                    <h3><?php esc_html_e( 'Phone Clicks', 'developer-cta' ); ?></h3>
                    <span class="dev-cta-number"><?php echo esc_html( $phone_total ); ?></span>
                </div>
                <div class="dev-cta-card">
                    <h3><?php esc_html_e( 'Total Clicks', 'developer-cta' ); ?></h3>
                    <span class="dev-cta-number"><?php echo esc_html( $wa_total + $phone_total ); ?></span>
                </div>
                <div class="dev-cta-card">
                    <h3><?php esc_html_e( 'Google Ads Clicks', 'developer-cta' ); ?></h3>
                    <span class="dev-cta-number"><?php echo esc_html( $stats['google_ads'] ); ?></span>
                </div>
                <div class="dev-cta-card">
                    <h3><?php esc_html_e( 'Facebook Clicks', 'developer-cta' ); ?></h3>
                    <span class="dev-cta-number"><?php echo esc_html( $stats['facebook'] ); ?></span>
                </div>
            </div>

            <?php if ( ! empty( $stats['by_source'] ) ) : ?>
            <h2><?php esc_html_e( 'Clicks by UTM Source', 'developer-cta' ); ?></h2>
            <table class="widefat striped">
                <thead>
                    <tr>
                        <th><?php esc_html_e( 'Source', 'developer-cta' ); ?></th>
                        <th><?php esc_html_e( 'CTA Type', 'developer-cta' ); ?></th>
                        <th><?php esc_html_e( 'Clicks', 'developer-cta' ); ?></th>
                    </tr>
                </thead>
                <tbody>
                    <?php foreach ( $stats['by_source'] as $row ) : ?>
                    <tr>
                        <td><?php echo esc_html( $row->utm_source ); ?></td>
                        <td><?php echo esc_html( $row->cta_type ); ?></td>
                        <td><?php echo esc_html( $row->total ); ?></td>
                    </tr>
                    <?php endforeach; ?>
                </tbody>
            </table>
            <?php endif; ?>

            <?php if ( ! empty( $stats['by_campaign'] ) ) : ?>
            <h2><?php esc_html_e( 'Clicks by Campaign', 'developer-cta' ); ?></h2>
            <table class="widefat striped">
                <thead>
                    <tr>
                        <th><?php esc_html_e( 'Campaign', 'developer-cta' ); ?></th>
                        <th><?php esc_html_e( 'CTA Type', 'developer-cta' ); ?></th>
                        <th><?php esc_html_e( 'Clicks', 'developer-cta' ); ?></th>
                    </tr>
                </thead>
                <tbody>
                    <?php foreach ( $stats['by_campaign'] as $row ) : ?>
                    <tr>
                        <td><?php echo esc_html( $row->utm_campaign ); ?></td>
                        <td><?php echo esc_html( $row->cta_type ); ?></td>
                        <td><?php echo esc_html( $row->total ); ?></td>
                    </tr>
                    <?php endforeach; ?>
                </tbody>
            </table>
            <?php endif; ?>

            <?php if ( ! empty( $stats['top_pages'] ) ) : ?>
            <h2><?php esc_html_e( 'Top Pages', 'developer-cta' ); ?></h2>
            <table class="widefat striped">
                <thead>
                    <tr>
                        <th><?php esc_html_e( 'Page URL', 'developer-cta' ); ?></th>
                        <th><?php esc_html_e( 'Clicks', 'developer-cta' ); ?></th>
                    </tr>
                </thead>
                <tbody>
                    <?php foreach ( $stats['top_pages'] as $row ) : ?>
                    <tr>
                        <td><?php echo esc_html( $row->page_url ); ?></td>
                        <td><?php echo esc_html( $row->total ); ?></td>
                    </tr>
                    <?php endforeach; ?>
                </tbody>
            </table>
            <?php endif; ?>

        </div>
        <?php
    }
}
