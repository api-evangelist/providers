---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - authentication
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-ready
  dimensions:
    agent_card: false
    agent_skills: verified
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: bearer
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: verified
    event_surface_described: verified
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: false
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 29.8
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 157
  human_in_the_loop: 2
  name: RomM Agentic Access
  operation_count: 284
  slug: romm-agentic-access
  summary_line: 284 operations · 157 acting · 2 human-in-the-loop
api_count: 1
apis:
- baseURL: https://demo.romm.app
  baseurl_source: declared
  description: The activity API from RomM — 3 operation(s) for activity.
  name: RomM Activity API
  phrasing_intents:
  - id: get_all_activity_api_activity_get
    intent: List all active play sessions
    question: Which ROMs are currently being played by anyone?
  - id: get_rom_activity_api_activity_rom__rom_id__get
    intent: List active sessions for a ROM
    question: How many people are currently playing a particular ROM?
  - id: device_heartbeat_api_activity_heartbeat_post
    intent: Report a device's play session heartbeat
    question: How does a device report that it is still playing a ROM?
  - id: clear_device_activity_api_activity_heartbeat_delete
    intent: Clear a device's active session
    question: How do I end a device's play session when it exits gracefully?
  phrasing_ops: 4
  slug: romm-activity-api
- baseURL: https://demo.romm.app
  baseurl_source: declared
  description: The audit API from RomM — 1 operation(s) for audit.
  name: RomM Audit API
  phrasing_intents:
  - id: get_audit_events_api_audit_events_get
    intent: List audit events
    question: Who changed what in my account recently?
  phrasing_ops: 1
  slug: romm-audit-api
- baseURL: https://demo.romm.app
  baseurl_source: declared
  description: The auth API from RomM — 7 operation(s) for auth.
  name: RomM Auth API
  phrasing_intents:
  - id: login_api_login_post
    intent: Log in with a username and password
    question: How do I log in to RomM with my username and password?
  - id: logout_api_logout_post
    intent: Log out of the current session
    question: How do I log myself out of the web app?
  - id: token_api_token_post
    intent: Get an OAuth2 access token
    question: How do I exchange a refresh token for a new access token?
  - id: login_via_openid_api_login_openid_get
    intent: Start an OIDC login
    question: How do I sign in with my OpenID Connect identity provider?
  - id: auth_openid_api_oauth_openid_get
    intent: Complete the OIDC callback
    question: What happens after my identity provider sends me back to RomM?
  - id: request_password_reset_api_forgot_password_post
    intent: Request a password reset link
    question: How do I get a link to reset my forgotten password?
  - id: reset_password_api_reset_password_post
    intent: Reset a password with a token
    question: How do I set a new password after receiving a reset token?
  phrasing_ops: 7
  slug: romm-auth-api
- baseURL: https://demo.romm.app
  baseurl_source: declared
  description: The client-tokens API from RomM — 8 operation(s) for client-tokens.
  name: RomM Client Tokens API
  phrasing_intents:
  - id: list_tokens_api_client_tokens_get
    intent: List my client tokens
    question: Which client tokens do I have?
  - id: create_token_api_client_tokens_post
    intent: Create a client token
    question: How do I create a client token with a scope?
  - id: delete_token_api_client_tokens__token_id__delete
    intent: Delete a client token
    question: How do I revoke a client token I issued?
  - id: regenerate_token_api_client_tokens__token_id__regenerate_put
    intent: Regenerate a client token
    question: How do I rotate a client token's secret?
  - id: pair_token_api_client_tokens__token_id__pair_post
    intent: Pair a client token
    question: How do I pair a client token with a device?
  - id: pair_status_api_client_tokens_pair__code__status_get
    intent: Check a client token pairing status
    question: Has my client token been paired yet?
  - id: exchange_pair_code_api_client_tokens_exchange_post
    intent: Exchange a client token pairing code
    question: How do I redeem a client token pairing code?
  - id: list_all_tokens_api_client_tokens_all_get
    intent: List every client token
    question: Which client tokens exist across all users?
  phrasing_ops: 9
  slug: romm-client-tokens-api
- baseURL: https://demo.romm.app
  baseurl_source: declared
  description: The collections API from RomM — 12 operation(s) for collections.
  name: RomM Collections API
  phrasing_intents:
  - id: add_collection_api_collections_post
    intent: Create a collection
    question: How do I create a new ROM collection?
  - id: get_collections_api_collections_get
    intent: List collections
    question: Which ROM collections do I have?
  - id: add_smart_collection_api_collections_smart_post
    intent: Create a smart collection
    question: How do I create a smart collection that auto-fills from a filter?
  - id: get_smart_collections_api_collections_smart_get
    intent: List smart collections
    question: What smart collections have been updated recently?
  - id: get_collection_identifiers_api_collections_identifiers_get
    intent: List collection IDs
    question: What IDs do my collections have?
  - id: get_virtual_collections_api_collections_virtual_get
    intent: List virtual collections
    question: What virtual collections exist for a given type?
  - id: get_virtual_collection_identifiers_api_collections_virtual_identifiers_get
    intent: List virtual collection identifiers
    question: Which virtual collection identifiers exist?
  - id: get_smart_collection_identifiers_api_collections_smart_identifiers_get
    intent: List smart collection identifiers
    question: What smart collection IDs do I have?
  phrasing_ops: 19
  slug: romm-collections-api
- baseURL: https://demo.romm.app
  baseurl_source: declared
  description: The config API from RomM — 9 operation(s) for config.
  name: RomM Config API
  phrasing_intents:
  - id: get_config_api_config_get
    intent: Get the RomM configuration
    question: What RomM configuration is currently loaded?
  - id: add_platform_binding_api_config_system_platforms_post
    intent: Add a platform binding
    question: How do I bind a filesystem slug to a platform slug in RomM?
  - id: delete_platform_binding_api_config_system_platforms__fs_slug__delete
    intent: Remove a platform binding
    question: How do I unbind a filesystem slug from its platform binding?
  - id: add_platform_version_api_config_system_versions_post
    intent: Add a platform version
    question: How do I add a new platform version to RomM?
  - id: delete_platform_version_api_config_system_versions__fs_slug__delete
    intent: Delete a ROM platform version
    question: How do I remove a ROM platform version I no longer support?
  - id: add_exclusion_api_config_exclude_post
    intent: Add an exclusion
    question: How do I exclude a filesystem slug from scanning?
  - id: delete_exclusion_api_config_exclude__exclusion_type___exclusion_value__delete
    intent: Remove an exclusion
    question: How do I remove an exclusion from the configuration?
  - id: update_scan_settings_api_config_scan_put
    intent: Update ROM scan settings
    question: How do I change which ROM metadata and artwork priority ROM Master reads?
  phrasing_ops: 9
  slug: romm-config-api
- baseURL: https://demo.romm.app
  baseurl_source: declared
  description: The device-auth API from RomM — 5 operation(s) for device-auth.
  name: RomM Device Auth API
  phrasing_intents:
  - id: device_auth_init_api_auth_device_init_post
    intent: Start a device pairing flow
    question: How does a new device start pairing with the user's account?
  - id: get_pending_api_auth_device_pending__user_code__get
    intent: Check a pending device pairing
    question: Has the user approved the device pairing I started?
  - id: approve_api_auth_device_approve_post
    intent: Approve a device pairing
    question: How do I approve a device that asked to pair?
  - id: deny_api_auth_device_deny_post
    intent: Deny a device pairing
    question: How do I reject a device pairing request?
  - id: token_api_auth_device_token_post
    intent: Poll for a device access token
    question: How does a device get an access token after pairing?
  phrasing_ops: 5
  slug: romm-device-auth-api
- baseURL: https://demo.romm.app
  baseurl_source: declared
  description: The devices API from RomM — 6 operation(s) for devices.
  name: RomM Devices API
  phrasing_intents:
  - id: get_online_devices_api_devices_online_get
    intent: List devices with open sockets
    question: Which of my devices have an open device socket or claimed recently?
  - id: create_install_request_api_devices__device_id__installs_post
    intent: Queue a ROM install on a device
    question: How do I queue a ROM for installation on a device?
  - id: list_install_requests_api_devices__device_id__installs_get
    intent: List a device's install requests
    question: What ROM install requests does a device have pending or taken?
  - id: claim_install_requests_api_devices__device_id__installs_claim_post
    intent: Take a device's pending install requests
    question: How do I take all pending ROM install requests on a device?
  - id: update_install_request_api_devices__device_id__installs__request_id__put
    intent: Report an install request outcome
    question: How do I tell the server whether a ROM install request succeeded?
  - id: cancel_install_request_api_devices__device_id__installs__request_id__delete
    intent: Cancel an install request
    question: How do I cancel a ROM install request that hasn't finished?
  - id: get_devices_api_devices_get
    intent: List my devices
    question: What devices have I registered?
  - id: register_device_api_devices_post
    intent: Register a new device
    question: How do I register a new device with RomM?
  phrasing_ops: 11
  slug: romm-devices-api
- baseURL: https://demo.romm.app
  baseurl_source: declared
  description: The export API from RomM — 2 operation(s) for export.
  name: RomM Export API
  phrasing_intents:
  - id: export_gamelist_xml_api_export_gamelist_xml_post
    intent: Export ROMs as gamelist.xml
    question: How do I export a platform's ROMs as gamelist.xml for RetroArch?
  - id: export_pegasus_api_export_pegasus_post
    intent: Export Pegasus metadata
    question: How do I export Pegasus metadata.pegasus.txt for my ROMs?
  phrasing_ops: 2
  slug: romm-export-api
- baseURL: https://demo.romm.app
  baseurl_source: declared
  description: The feeds API from RomM — 12 operation(s) for feeds.
  name: RomM Feeds API
  phrasing_intents:
  - id: platforms_webrcade_feed_api_feeds_webrcade_get
    intent: Get the WebRcade feed
    question: Where can I get the WebRcade feed for my emulator?
  - id: tinfoil_index_feed_api_feeds_tinfoil_get
    intent: Get the Tinfoil custom index feed
    question: How do I get a custom Tinfoil index for a specific platform?
  - id: pkgi_ps3_feed_api_feeds_pkgi_ps3__content_type__get
    intent: Get the PKGi PS3 feed
    question: Where is the PKGi PS3 feed for PS3 games?
  - id: pkgi_psvita_feed_api_feeds_pkgi_psvita__content_type__get
    intent: Get the PKGi PS Vita feed
    question: Where is the PKGi PS Vita feed for Vita games?
  - id: pkgi_psp_feed_api_feeds_pkgi_psp__content_type__get
    intent: Get the PKGi PSP feed
    question: Where is the PKGi PSP feed for PSP games?
  - id: fpkgi_feed_api_feeds_fpkgi__platform_slug__get
    intent: Get the FPKGi feed for a platform
    question: Where is the FPKGi feed for PS4 or PS5 games?
  - id: kekatsu_ds_feed_api_feeds_kekatsu__platform_slug__get
    intent: Get the Kekatsu DS feed
    question: Where is the Kekatsu DS feed for Nintendo DS ROMs?
  - id: pkgj_psp_games_feed_api_feeds_pkgj_psp_games_get
    intent: Get the Pkgj PSP games feed
    question: Where is the Pkgj PSP games feed?
  phrasing_ops: 12
  slug: romm-feeds-api
- baseURL: https://demo.romm.app
  baseurl_source: declared
  description: The firmware API from RomM — 5 operation(s) for firmware.
  name: RomM Firmware API
  phrasing_intents:
  - id: add_firmware_api_firmware_post
    intent: Upload firmware for a platform
    question: How do I upload new firmware files for a platform?
  - id: get_platform_firmware_api_firmware_get
    intent: List firmware for a platform
    question: Which firmware versions are stored for a given platform?
  - id: get_firmware_identifiers_api_firmware_identifiers_get
    intent: List firmware IDs
    question: What firmware IDs are stored in the database?
  - id: get_firmware_api_firmware__id__get
    intent: Get a firmware version
    question: What details are stored for a specific firmware version?
  - id: head_firmware_content_api_firmware__id__content__file_name__head
    intent: Check a firmware file's headers
    question: Can I check a firmware file exists without downloading it?
  - id: get_firmware_content_api_firmware__id__content__file_name__get
    intent: Download a firmware file
    question: How do I download a specific file from a firmware version?
  - id: delete_firmware_api_firmware_delete_post
    intent: Delete firmware
    question: How do I remove firmware from the database?
  phrasing_ops: 7
  slug: romm-firmware-api
- baseURL: https://demo.romm.app
  baseurl_source: declared
  description: The logs API from RomM — 1 operation(s) for logs.
  name: RomM Logs API
  phrasing_intents:
  - id: get_logs_api_logs_get
    intent: Get recent backend log lines
    question: How do I see the most recent backend log lines for backfill?
  phrasing_ops: 1
  slug: romm-logs-api
- baseURL: https://demo.romm.app
  baseurl_source: declared
  description: The memory-cards API from RomM — 8 operation(s) for memory-cards.
  name: RomM Memory Cards API
  phrasing_intents:
  - id: add_memory_card_api_memory_cards_post
    intent: Create a new memory card
    question: How do I create a blank memory card for an emulator?
  - id: get_memory_cards_api_memory_cards_get
    intent: List my own memory cards
    question: Which of my own memory cards are synced and newest first?
  - id: get_shared_memory_cards_api_memory_cards_shared_get
    intent: Browse public memory cards for an emulator
    question: What public memory cards exist for an emulator I'm interested in?
  - id: download_memory_card_version_api_memory_cards_versions__id__content_get
    intent: Download a memory card version
    question: How do I download an older version of a memory card?
  - id: download_memory_card_api_memory_cards__id__content_get
    intent: Download a memory card's current content
    question: How do I download the newest version of a memory card?
  - id: upload_memory_card_version_api_memory_cards__id__versions_post
    intent: Upload a new memory card version
    question: How do I save a new version of a memory card?
  - id: get_memory_card_versions_api_memory_cards__id__versions_get
    intent: List a memory card's version history
    question: What snapshots exist for a memory card?
  - id: get_memory_card_api_memory_cards__id__get
    intent: Get a memory card
    question: What are the details of one memory card?
  phrasing_ops: 11
  slug: romm-memory-cards-api
- baseURL: https://demo.romm.app
  baseurl_source: declared
  description: The music API from RomM — 14 operation(s) for music.
  name: RomM Music API
  phrasing_intents:
  - id: get_music_tracks_api_music_tracks_get
    intent: List soundtrack tracks
    question: What soundtrack music is available for a particular ROM?
  - id: get_music_favorites_api_music_favorites_get
    intent: List my favorite tracks
    question: Which soundtrack tracks have I marked as favorites?
  - id: add_music_favorites_api_music_favorites_post
    intent: Favorite soundtrack tracks
    question: How do I mark a soundtrack track as a favorite?
  - id: remove_music_favorites_api_music_favorites_delete
    intent: Unfavorite soundtrack tracks
    question: How do I stop favoriting a soundtrack track?
  - id: get_music_artists_api_music_artists_get
    intent: Browse soundtrack artists
    question: Which soundtrack artists are in the library?
  - id: get_music_albums_api_music_albums_get
    intent: Browse soundtrack albums
    question: Which soundtrack albums are available?
  - id: get_music_genres_api_music_genres_get
    intent: Browse soundtrack genres
    question: What genres are soundtrack tracks tagged with?
  - id: get_music_years_api_music_years_get
    intent: Browse soundtrack release years
    question: Which years were soundtrack tracks released?
  phrasing_ops: 21
  slug: romm-music-api
- baseURL: https://demo.romm.app
  baseurl_source: declared
  description: The netplay API from RomM — 1 operation(s) for netplay.
  name: RomM Netplay API
  phrasing_intents:
  - id: get_rooms_api_netplay_list_get
    intent: List netplay rooms for a game
    question: Which netplay rooms are available for a given game?
  phrasing_ops: 1
  slug: romm-netplay-api
- baseURL: https://demo.romm.app
  baseurl_source: declared
  description: The notification-channels API from RomM — 7 operation(s) for notification-channels.
  name: RomM Notification Channels API
  phrasing_intents:
  - id: get_notification_channels_api_notification_channels_get
    intent: List my notification channels
    question: Which notification channels have I added?
  - id: create_notification_channel_api_notification_channels_post
    intent: Add a notification channel
    question: How do I add an email address as a notification channel?
  - id: get_apprise_services_api_notification_channels_apprise_services_get
    intent: List Apprise notification services
    question: What services can my Apprise notification channel send to?
  - id: parse_apprise_url_api_notification_channels_apprise_services_parse_post
    intent: Parse an Apprise URL
    question: Can I turn a Discord webhook URL into its fields?
  - id: update_notification_channel_api_notification_channels__channel_id__patch
    intent: Update a notification channel
    question: Can I change the minimum level a channel receives?
  - id: delete_notification_channel_api_notification_channels__channel_id__delete
    intent: Delete a notification channel
    question: How do I remove a notification channel?
  - id: test_notification_channel_api_notification_channels__channel_id__test_post
    intent: Send a test notification to a channel
    question: Can I send a test notification to a channel right away?
  - id: confirm_notification_channel_api_notification_channels__channel_id__confirm_post
    intent: Confirm a notification channel
    question: How do I confirm an email notification channel with the code I received?
  phrasing_ops: 9
  slug: romm-notification-channels-api
- baseURL: https://demo.romm.app
  baseurl_source: declared
  description: The notifications API from RomM — 3 operation(s) for notifications.
  name: RomM Notifications API
  phrasing_intents:
  - id: get_notifications_api_notifications_get
    intent: List my notifications
    question: What notifications have I received in RomM?
  - id: create_notification_api_notifications_post
    intent: Send a notification
    question: How do I send a notification to a user?
  - id: dismiss_all_notifications_api_notifications_delete
    intent: Dismiss all my notifications
    question: How do I clear every notification from my feed?
  - id: mark_notifications_read_api_notifications_read_post
    intent: Mark notifications read
    question: How do I mark some notifications as read?
  - id: dismiss_notification_api_notifications__notification_id__delete
    intent: Dismiss one notification
    question: How do I dismiss a single notification?
  phrasing_ops: 5
  slug: romm-notifications-api
- baseURL: https://demo.romm.app
  baseurl_source: declared
  description: The permissions API from RomM — 6 operation(s) for permissions.
  name: RomM Permissions API
  phrasing_intents:
  - id: get_my_permissions_api_permissions_me_get
    intent: See my effective permissions
    question: Which actions am I allowed to perform in the UI right now?
  - id: get_permission_catalog_api_permissions_catalog_get
    intent: List the permission catalog
    question: What entity and action vocabulary does the admin UI use for its permission matrix?
  - id: list_permission_groups_api_permissions_groups_get
    intent: List permission groups
    question: Which permission groups exist and what do they grant?
  - id: create_permission_group_api_permissions_groups_post
    intent: Create a permission group
    question: How do I create a new permission group?
  - id: update_permission_group_api_permissions_groups__id__put
    intent: Update a permission group
    question: Can I change the grants on an existing permission group?
  - id: delete_permission_group_api_permissions_groups__id__delete
    intent: Delete a permission group
    question: How do I delete a permission group?
  - id: get_user_permissions_api_permissions_users__user_id__get
    intent: See a user's permissions
    question: What group and overrides does a particular user have?
  - id: update_user_permissions_api_permissions_users__user_id__put
    intent: Assign a user to a group or override
    question: How do I put a user into a permission group?
  phrasing_ops: 10
  slug: romm-permissions-api
- baseURL: https://demo.romm.app
  baseurl_source: declared
  description: The platforms API from RomM — 5 operation(s) for platforms.
  name: RomM Platforms API
  phrasing_intents:
  - id: add_platform_api_platforms_post
    intent: Create a platform
    question: How do I add a new platform by its slug?
  - id: get_platforms_api_platforms_get
    intent: List platforms
    question: Which platforms are configured in RomM?
  - id: get_platform_identifiers_api_platforms_identifiers_get
    intent: List platform identifiers
    question: What identifiers are used for platforms?
  - id: get_supported_platforms_endpoint_api_platforms_supported_get
    intent: List supported platforms
    question: Which platforms does the platform API support?
  - id: get_filesystem_platforms_endpoint_api_platforms_filesystem_get
    intent: List filesystem platforms
    question: Which filesystem folders have no database row yet?
  - id: get_platform_api_platforms__id__get
    intent: Get a platform
    question: How do I look up one platform by ID?
  - id: update_platform_api_platforms__id__put
    intent: Rename or redescribe a platform
    question: Can I change the custom name of a platform?
  - id: delete_platform_api_platforms__id__delete
    intent: Delete a platform
    question: How do I delete a platform by ID?
  phrasing_ops: 8
  slug: romm-platforms-api
- baseURL: https://demo.romm.app
  baseurl_source: declared
  description: The play-sessions API from RomM — 2 operation(s) for play-sessions.
  name: RomM Play Sessions API
  phrasing_intents:
  - id: ingest_play_sessions_api_play_sessions_post
    intent: Ingest play sessions
    question: How do I send a device's play sessions to RomM?
  - id: get_play_sessions_api_play_sessions_get
    intent: List play sessions
    question: Which play sessions did a device record?
  - id: delete_play_session_api_play_sessions__session_id__delete
    intent: Delete a play session
    question: Can I delete one play session?
  phrasing_ops: 3
  slug: romm-play-sessions-api
- baseURL: https://demo.romm.app
  baseurl_source: declared
  description: The recommendations API from RomM — 1 operation(s) for recommendations.
  name: RomM Recommendations API
  phrasing_intents:
  - id: get_recommendations_api_recommendations_get
    intent: Get personalised game recommendations
    question: What games are recommended for me right now?
  phrasing_ops: 1
  slug: romm-recommendations-api
- baseURL: https://demo.romm.app
  baseurl_source: declared
  description: The roms API from RomM — 42 operation(s) for roms.
  name: RomM Roms API
  phrasing_intents:
  - id: start_chunked_upload_api_roms_upload_start_post
    intent: Start a chunked ROM upload
    question: How do I upload a large ROM file in chunks?
  - id: upload_chunk_api_roms_upload__upload_id__put
    intent: Upload one chunk of a ROM
    question: How do I send a single chunk of a ROM file?
  - id: complete_chunked_upload_api_roms_upload__upload_id__complete_post
    intent: Finish a chunked ROM upload
    question: How do I assemble all chunks into a ROM file?
  - id: cancel_chunked_upload_api_roms_upload__upload_id__cancel_post
    intent: Cancel a chunked ROM upload
    question: How do I cancel a ROM upload that's in progress?
  - id: get_romfile_api_roms__id__files_get
    intent: List files of a ROM
    question: Which files are in a ROM?
  - id: get_romfile_content_api_roms__id__files_content__file_name__get
    intent: Download a ROM file
    question: How do I download a ROM file by name?
  - id: delete_rom_file_api_roms__rom_id__files__file_id__delete
    intent: Delete a file from a ROM
    question: How do I remove a file from a ROM?
  - id: get_rom_file_progress_api_roms__rom_id__files__file_id__progress_get
    intent: Get a user's ROM reading progress
    question: Where am I in a ROM file?
  phrasing_ops: 48
  slug: romm-roms-api
- baseURL: https://demo.romm.app
  baseurl_source: declared
  description: The saves API from RomM — 13 operation(s) for saves.
  name: RomM Saves API
  phrasing_intents:
  - id: add_save_api_saves_post
    intent: Upload a ROM save
    question: How do I upload a save file for a ROM?
  - id: get_saves_api_saves_get
    intent: List my saved game states
    question: Which ROM saves do I have uploaded?
  - id: get_save_identifiers_api_saves_identifiers_get
    intent: List save identifiers
    question: What save identifiers exist for my ROMs?
  - id: get_saves_summary_api_saves_summary_get
    intent: Summarize my saves by slot
    question: Which of my ROMs have saves in each slot?
  - id: get_save_api_saves__id__get
    intent: Get a save by ID
    question: How do I fetch one saved game state?
  - id: update_save_api_saves__id__put
    intent: Replace a save's file
    question: How do I replace the file of an existing save?
  - id: download_save_api_saves__id__content_get
    intent: Download a save file
    question: How do I download a saved game state?
  - id: confirm_download_api_saves__id__downloaded_post
    intent: Confirm a save was downloaded
    question: How do I mark a save as successfully downloaded?
  phrasing_ops: 15
  slug: romm-saves-api
- baseURL: https://demo.romm.app
  baseurl_source: declared
  description: The screenshots API from RomM — 3 operation(s) for screenshots.
  name: RomM Screenshots API
  phrasing_intents:
  - id: add_screenshot_api_screenshots_post
    intent: Upload a per-user ROM screenshot
    question: How do I add a screenshot of a ROM to my gallery?
  - id: download_screenshot_api_screenshots__id__content_get
    intent: Download a screenshot
    question: Can I download a ROM screenshot I uploaded?
  - id: update_screenshot_api_screenshots__id__put
    intent: Make a gallery screenshot public or private
    question: How do I share a ROM screenshot with others?
  - id: delete_screenshot_api_screenshots__id__delete
    intent: Delete a gallery screenshot
    question: How do I remove a ROM screenshot from my gallery?
  phrasing_ops: 4
  slug: romm-screenshots-api
- baseURL: https://demo.romm.app
  baseurl_source: declared
  description: The search API from RomM — 2 operation(s) for search.
  name: RomM Search API
  phrasing_intents:
  - id: search_rom_api_search_roms_get
    intent: Search ROM metadata
    question: Can I look up a ROM by its ID in the metadata search?
  - id: search_cover_api_search_cover_get
    intent: Search cover art
    question: Where do I find cover art for a game?
  phrasing_ops: 2
  slug: romm-search-api
- baseURL: https://demo.romm.app
  baseurl_source: declared
  description: The states API from RomM — 9 operation(s) for states.
  name: RomM States API
  phrasing_intents:
  - id: add_state_api_states_post
    intent: Save a new state
    question: How do I save a new state file for a ROM?
  - id: get_states_api_states_get
    intent: List saved states
    question: Which saved states do I have on RomM?
  - id: get_state_identifiers_api_states_identifiers_get
    intent: List all state IDs
    question: What IDs do all my saved states have?
  - id: get_state_api_states__id__get
    intent: Get one saved state
    question: How do I view a single saved state?
  - id: update_state_api_states__id__put
    intent: Replace a saved state
    question: How do I overwrite an existing state file?
  - id: download_state_api_states__id__content_get
    intent: Download a saved state file
    question: How do I download a saved state file?
  - id: update_state_visibility_api_states__id__visibility_put
    intent: Make a state public or private
    question: How do I make a saved state public so others can see it?
  - id: update_state_favorite_api_states__id__favorite_put
    intent: Favorite a saved state
    question: How do I mark a saved state as a favorite?
  phrasing_ops: 11
  slug: romm-states-api
- baseURL: https://demo.romm.app
  baseurl_source: declared
  description: The stats API from RomM — 1 operation(s) for stats.
  name: RomM Stats API
  phrasing_intents:
  - id: stats_api_stats_get
    intent: Get RomM stats
    question: What are the current RomM stats?
  phrasing_ops: 1
  slug: romm-stats-api
- baseURL: https://demo.romm.app
  baseurl_source: declared
  description: The streaming API from RomM — 16 operation(s) for streaming.
  name: RomM Streaming API
  phrasing_intents:
  - id: get_config_api_streaming_config_get
    intent: Get the streaming configuration
    question: What streaming configuration does the frontend need to load?
  - id: get_state_picks_api_streaming_states__rom_id__get
    intent: List states a ROM can resume from
    question: Which saved states can a player pick when resuming a ROM?
  - id: claim_session_api_streaming_sessions_post
    intent: Claim a container for a ROM
    question: How do I reserve a container to stream a ROM?
  - id: list_sessions_api_streaming_sessions_get
    intent: List active streaming sessions
    question: Which ROM sessions are active across all containers?
  - id: force_release_all_api_streaming_sessions_delete
    intent: Force-release all streaming sessions
    question: How do I kick every player off streaming sessions at once?
  - id: save_and_exit_session_api_streaming_sessions__platform__save_and_exit_post
    intent: Save and exit a streaming session
    question: How do I save a game and exit a streaming session?
  - id: heartbeat_session_api_streaming_sessions__platform__heartbeat_post
    intent: Beat the heartbeat on a streaming session
    question: How do I keep a streaming session alive?
  - id: session_status_api_streaming_sessions__platform__status_get
    intent: Check whether the current streaming session is still held
    question: Do I still hold the session on a streamed platform?
  phrasing_ops: 18
  slug: romm-streaming-api
- baseURL: https://demo.romm.app
  baseurl_source: declared
  description: The sync API from RomM — 5 operation(s) for sync.
  name: RomM Sync API
  phrasing_intents:
  - id: negotiate_sync_api_sync_negotiate_post
    intent: Sync saves between device and server
    question: How do I sync my RetroArch saves with the server?
  - id: complete_sync_session_api_sync_sessions__session_id__complete_post
    intent: Complete a sync session
    question: How do I mark a sync session as finished?
  - id: get_sync_sessions_api_sync_sessions_get
    intent: List sync sessions
    question: What sync sessions have happened on my account?
  - id: get_sync_session_api_sync_sessions__session_id__get
    intent: Get a sync session
    question: What operations did a particular sync session perform?
  - id: trigger_push_pull_api_sync_devices__device_id__push_pull_post
    intent: Manually sync a device
    question: How do I force a sync on a device that's out of sync?
  phrasing_ops: 5
  slug: romm-sync-api
- baseURL: https://demo.romm.app
  baseurl_source: declared
  description: The system API from RomM — 4 operation(s) for system.
  name: RomM System API
  phrasing_intents:
  - id: heartbeat_api_heartbeat_get
    intent: Check the system heartbeat
    question: Is the RomM system up and running?
  - id: metadata_heartbeat_api_heartbeat_metadata__source__get
    intent: Check a metadata source's heartbeat
    question: Is a particular metadata source up?
  - id: get_setup_library_info_api_setup_library_get
    intent: Get setup library structure
    question: What library structure does the setup wizard need?
  - id: create_setup_platforms_api_setup_platforms_post
    intent: Create platform folders in setup
    question: How do I create platform folders during setup?
  phrasing_ops: 4
  slug: romm-system-api
- baseURL: https://demo.romm.app
  baseurl_source: declared
  description: The tasks API from RomM — 5 operation(s) for tasks.
  name: RomM Tasks API
  phrasing_intents:
  - id: list_tasks_api_tasks_get
    intent: List all tasks by type
    question: What scheduled, manual and watcher tasks are available?
  - id: get_tasks_status_api_tasks_status_get
    intent: Get the status of all tasks
    question: Which tasks are active, queued, completed or failed right now?
  - id: get_task_by_id_api_tasks__task_id__get
    intent: Get a task's status by job ID
    question: What is the status of a specific task by its job ID?
  - id: run_single_task_api_tasks_run__task_name__post
    intent: Run a named task on demand
    question: How do I kick off a specific RomM task by its name?
  - id: start_scan_api_tasks_scan_post
    intent: Queue a scan for the library
    question: How do I queue a scan of my ROM library without a session cookie?
  phrasing_ops: 5
  slug: romm-tasks-api
- baseURL: https://demo.romm.app
  baseurl_source: declared
  description: The upload API from RomM — 4 operation(s) for upload.
  name: RomM Upload API
  phrasing_intents:
  - id: start_chunked_upload_api_roms_upload_start_post
    intent: Start a chunked ROM upload
    question: How do I begin uploading a large ROM file in chunks?
  - id: upload_chunk_api_roms_upload__upload_id__put
    intent: Upload one chunk of a ROM
    question: How do I upload a single chunk of a ROM file?
  - id: complete_chunked_upload_api_roms_upload__upload_id__complete_post
    intent: Finish a chunked ROM upload
    question: How do I assemble the chunks into a ROM file?
  - id: cancel_chunked_upload_api_roms_upload__upload_id__cancel_post
    intent: Cancel a chunked ROM upload
    question: Can I cancel a ROM upload and clean up the temp files?
  phrasing_ops: 4
  slug: romm-upload-api
- baseURL: https://demo.romm.app
  baseurl_source: declared
  description: The users API from RomM — 8 operation(s) for users.
  name: RomM Users API
  phrasing_intents:
  - id: get_users_api_users_get
    intent: List all users
    question: Which users exist in the RomM database?
  - id: add_user_api_users_post
    intent: Create a user
    question: How do I add a new user with a role and password?
  - id: create_invite_link_api_users_invite_link_post
    intent: Create an invite link
    question: How do I generate an invite link for a new user?
  - id: create_user_from_invite_api_users_register_post
    intent: Register a user from an invite
    question: How does a user sign up using an invite link?
  - id: get_user_identifiers_api_users_identifiers_get
    intent: List all user IDs
    question: What user IDs are in the database?
  - id: get_current_user_api_users_me_get
    intent: Get the current user
    question: Who am I logged in as?
  - id: get_user_api_users__id__get
    intent: Get a user
    question: How do I look up one user by ID?
  - id: update_user_api_users__id__put
    intent: Update a user
    question: How do I change a user's role or email?
  phrasing_ops: 11
  slug: romm-users-api
artifact_total: 110
asyncapis:
- description: ''
  name: Romm Webhooks
  slug: romm-webhooks
common:
- group: other
  href: https://artifacts.apis.io/romm/capabilities/romm-capability-edges.yml
  title: RomM Business Capability Map
  type: CapabilityMap
  url: capabilities/romm-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/romm/agentic-access/romm-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/romm-agentic-access.yml
- group: design
  href: https://artifacts.apis.io/romm/rules/romm-rules.yml
  title: ''
  type: Spectral
  url: rules/romm-rules.yml
- group: design
  href: https://artifacts.apis.io/romm/json-ld/romm-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/romm-context.jsonld
- group: design
  href: https://artifacts.apis.io/romm/vocabulary/romm-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/romm-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/romm/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/romm/asyncapi/romm-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/romm-webhooks.yml
- group: design
  href: https://artifacts.apis.io/romm/data-model/romm-data-model.yml
  title: ''
  type: DataModel
  url: data-model/romm-data-model.yml
- group: auth
  href: https://artifacts.apis.io/romm/authentication/romm-authentication.yml
  title: ''
  type: Authentication
  url: authentication/romm-authentication.yml
- group: design
  href: https://artifacts.apis.io/romm/errors/romm-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/romm-problem-types.yml
- group: design
  href: https://artifacts.apis.io/romm/conformance/romm-conformance.yml
  title: ''
  type: Conformance
  url: conformance/romm-conformance.yml
- group: other
  href: https://artifacts.apis.io/romm/hosts/romm-hosts.yml
  title: ''
  type: Hosts
  url: hosts/romm-hosts.yml
- group: other
  href: https://artifacts.apis.io/romm/vendors/romm-vendors.yml
  title: ''
  type: Vendors
  url: vendors/romm-vendors.yml
- group: build
  href: https://artifacts.apis.io/romm/packages/romm-packages.yml
  title: ''
  type: SDKs
  url: packages/romm-packages.yml
- group: build
  href: https://artifacts.apis.io/romm/packages/romm-packages.yml
  title: ''
  type: Packages
  url: packages/romm-packages.yml
- group: operate
  title: ''
  type: ChangeLog
  url: https://github.com/rommapp/romm/releases/latest
- group: auth
  href: https://artifacts.apis.io/romm/scopes/romm-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/romm-scopes.yml
- group: auth
  href: https://artifacts.apis.io/romm/security/romm-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/romm-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://romm.app/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.romm.app/latest/
- group: docs
  title: ''
  type: APIReference
  url: https://docs.romm.app/latest/developers/api-reference/
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.romm.app/latest/getting-started/quick-start/
- group: operate
  title: ''
  type: Support
  url: https://discord.gg/RGPJHNMMwJ
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/rommapp
- group: company
  title: ''
  type: Blog
  url: https://romm.app/
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/rommapp/agent-skills
created: '2026-10-28'
description: RomM is a free, self‑hosted application for scanning, organizing, and playing your retro video‑game collection. It aggregates metadata from over ten providers, synchronizes saves across devices, and supports more than 400 platforms. RomM offers a web‑based interface with built‑in emulators, OIDC single‑sign‑on, and a REST API for integration. The project is open‑source, AGPL‑3.0 licensed, and can be deployed via Docker, Kubernetes, or various NAS solutions.
json_schemas:
- name: ActivityEntrySchema
  property_count: 12
  slug: romm-activity-entry-schema
- name: AddFirmwareResponse
  property_count: 2
  slug: romm-add-firmware-response
- name: AppriseChannelCreatePayload
  property_count: 6
  slug: romm-apprise-channel-create-payload
- name: AppriseUrlFieldsSchema
  property_count: 2
  slug: romm-apprise-url-fields-schema
- name: AuditPage[AuditEventSchema]
  property_count: 5
  slug: romm-audit-page-audit-event-schema
- name: Body_add_collection_api_collections_post
  property_count: 4
  slug: romm-body-add-collection-api-collections-post
- name: Body_add_firmware_api_firmware_post
  property_count: 1
  slug: romm-body-add-firmware-api-firmware-post
- name: Body_delete_firmware_api_firmware_delete_post
  property_count: 2
  slug: romm-body-delete-firmware-api-firmware-delete-post
- name: Body_delete_memory_cards_api_memory_cards_delete_post
  property_count: 1
  slug: romm-body-delete-memory-cards-api-memory-cards-delete-post
- name: Body_request_password_reset_api_forgot_password_post
  property_count: 1
  slug: romm-body-request-password-reset-api-forgot-password-post
- name: Body_reset_password_api_reset_password_post
  property_count: 2
  slug: romm-body-reset-password-api-reset-password-post
- name: Body_token_api_token_post
  property_count: 7
  slug: romm-body-token-api-token-post
- name: Body_update_collection_api_collections__id__put
  property_count: 5
  slug: romm-body-update-collection-api-collections-id-put
- name: Body_update_rom_api_roms__id__put
  property_count: 34
  slug: romm-body-update-rom-api-roms-id-put
- name: Body_update_smart_collection_api_collections_smart__id__put
  property_count: 3
  slug: romm-body-update-smart-collection-api-collections-smart-id-put
- name: Body_upload_memory_card_version_api_memory_cards__id__versions_post
  property_count: 1
  slug: romm-body-upload-memory-card-version-api-memory-cards-id-versions-post
- name: BulkOperationResponse
  property_count: 3
  slug: romm-bulk-operation-response
- name: ClientTokenAdminSchema
  property_count: 11
  slug: romm-client-token-admin-schema
- name: ClientTokenCreatePayload
  property_count: 3
  slug: romm-client-token-create-payload
- name: ClientTokenCreateSchema
  property_count: 9
  slug: romm-client-token-create-schema
- name: ClientTokenExchangePayload
  property_count: 1
  slug: romm-client-token-exchange-payload
- name: ClientTokenPairSchema
  property_count: 2
  slug: romm-client-token-pair-schema
- name: ClientTokenSchema
  property_count: 8
  slug: romm-client-token-schema
- name: CollectionSchema
  property_count: 18
  slug: romm-collection-schema
- name: ConfigResponse
  property_count: 38
  slug: romm-config-response
- name: DetailedRomSchema
  property_count: 96
  slug: romm-detailed-rom-schema
- name: DeviceAuthApprovePayload
  property_count: 4
  slug: romm-device-auth-approve-payload
- name: DeviceAuthApproveResponse
  property_count: 2
  slug: romm-device-auth-approve-response
- name: DeviceAuthInitPayload
  property_count: 6
  slug: romm-device-auth-init-payload
- name: DeviceAuthInitResponse
  property_count: 6
  slug: romm-device-auth-init-response
- name: DeviceAuthPendingSchema
  property_count: 8
  slug: romm-device-auth-pending-schema
- name: DeviceAuthTokenResponse
  property_count: 4
  slug: romm-device-auth-token-response
- name: DeviceCreatePayload
  property_count: 13
  slug: romm-device-create-payload
- name: DeviceCreateResponse
  property_count: 3
  slug: romm-device-create-response
- name: DeviceHeartbeatPayload
  property_count: 2
  slug: romm-device-heartbeat-payload
- name: DeviceSchema
  property_count: 17
  slug: romm-device-schema
- name: DeviceUpdatePayload
  property_count: 11
  slug: romm-device-update-payload
- name: EmailChannelCreatePayload
  property_count: 5
  slug: romm-email-channel-create-payload
- name: FirmwareSchema
  property_count: 16
  slug: romm-firmware-schema
- name: InstallRequestSchema
  property_count: 9
  slug: romm-install-request-schema
- name: InstallRequestUpdatePayload
  property_count: 2
  slug: romm-install-request-update-payload
- name: LogEntrySchema
  property_count: 4
  slug: romm-log-entry-schema
- name: MemoryCardCreatePayload
  property_count: 4
  slug: romm-memory-card-create-payload
- name: MemoryCardSchema
  property_count: 9
  slug: romm-memory-card-schema
- name: MemoryCardVersionSchema
  property_count: 9
  slug: romm-memory-card-version-schema
- name: MusicPage[FacetValueSchema]
  property_count: 4
  slug: romm-music-page-facet-value-schema
- name: MusicPage[MusicGameFacetSchema]
  property_count: 4
  slug: romm-music-page-music-game-facet-schema
- name: MusicPage[MusicPlatformFacetSchema]
  property_count: 4
  slug: romm-music-page-music-platform-facet-schema
- name: MusicPage[MusicTrackSchema]
  property_count: 4
  slug: romm-music-page-music-track-schema
- name: MusicPlaylistSchema
  property_count: 9
  slug: romm-music-playlist-schema
- name: MusicPlaylistUpdateRequest
  property_count: 3
  slug: romm-music-playlist-update-request
- name: NotificationChannelSchema
  property_count: 17
  slug: romm-notification-channel-schema
- name: NotificationChannelUpdatePayload
  property_count: 8
  slug: romm-notification-channel-update-payload
- name: NotificationCreatePayload
  property_count: 8
  slug: romm-notification-create-payload
- name: OIDCLogoutResponse
  property_count: 1
  slug: romm-oidclogout-response
- name: PlatformSchema
  property_count: 37
  slug: romm-platform-schema
- name: RoomsResponse
  property_count: 5
  slug: romm-rooms-response
- name: SearchRomSchema
  property_count: 25
  slug: romm-search-rom-schema
- name: SimpleRomSchema
  property_count: 88
  slug: romm-simple-rom-schema
- name: SmartCollectionSchema
  property_count: 19
  slug: romm-smart-collection-schema
- name: TinfoilFeedSchema
  property_count: 5
  slug: romm-tinfoil-feed-schema
- name: TokenResponse
  property_count: 5
  slug: romm-token-response
- name: UserMemoryCardSchema
  property_count: 12
  slug: romm-user-memory-card-schema
- name: VirtualCollectionSchema
  property_count: 16
  slug: romm-virtual-collection-schema
- name: WebhookChannelCreatePayload
  property_count: 6
  slug: romm-webhook-channel-create-payload
- name: WebrcadeFeedSchema
  property_count: 6
  slug: romm-webrcade-feed-schema
jsonld:
- class_count: 120
  name: Romm Context
  property_count: 355
  slug: romm-context
layout: provider
modified: '2026-10-28'
name: RomM
nav: Providers
network: true
overview: 'RomM publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 33 APIs, including Activity API, Audit API, Auth API, and 30 more. Tagged areas include Company, Open Source, Retro Gaming, Media Management, and Docker.


  The RomM catalog on APIs.io includes 1 event-driven AsyncAPI specification, 1 JSON-LD context, and 1 Spectral governance ruleset.


  RomM''s developer surface includes authentication, changelog, documentation, API reference, getting-started guide, support, engineering blog, and 19 more developer resources.'
random_paper: 3
rules:
- authorship: generated
  effective_rule_count: 54
  extends:
  - spectral:oas
  name: RomM API Rules
  rule_count: 13
  severity_counts:
    error: 8
    hint: 0
    info: 3
    warn: 2
  slug: romm-rules
scopes:
- name: RomM Scopes
  scope_count: 22
  slug: romm-scopes
  summary_line: 22 scopes · password
score:
  band: developing
  composite: 41.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.99
      facet: regulatory
      mean: 15.1
      score: 21.7
      weight: 0.15
    - against: peer mean
      contribution: 0.4
      facet: upsert
      mean: 7.06
      score: 11.1
      weight: 0.1
    base: 39.94
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 41.33
  coverage:
    artifact_dirs: 26
    catalog_earned: 60.8
    catalog_earned_first_party: 0.0
    catalog_gap: 54.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 0.0
    contract_governance: 22.0
    contract_quality: 66.4
    developer_ergonomics: 55.2
    discoverability: 62.5
    operational_transparency: 26.2
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 41.3
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 0.0
      derived: 0
      marker_coverage: 0.0
      total: 33
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 21.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 11.1
screenshot: https://apis.io/screenshots/romm/romm-2026-11-03T142402.png
security:
- kind: authentication
  name: RomM Authentication
  slug: romm-authentication
  summary_line: 4 schemes
- kind: domain-security
  name: RomM Domain Security
  slug: romm-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 4
skills:
- name: romm-add-and-get-user
  slug: romm-add-and-get-user
  url: https://artifacts.apis.io/romm/skills/romm-add-and-get-user.md
- name: romm-add-collection-with-roms
  slug: romm-add-collection-with-roms
  url: https://artifacts.apis.io/romm/skills/romm-add-collection-with-roms.md
- name: romm-create-and-dismiss-notification
  slug: romm-create-and-dismiss-notification
  url: https://artifacts.apis.io/romm/skills/romm-create-and-dismiss-notification.md
- name: romm-register-device
  slug: romm-register-device
  url: https://artifacts.apis.io/romm/skills/romm-register-device.md
slug: romm
tags:
- Company
- Open Source
- Retro Gaming
- Media Management
- Docker
website: https://romm.app/
---
