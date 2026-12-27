---
access_model:
  confidence: medium
  gated: none
  gated_source:
  - onboarding
  label: Freemium · Self-serve signup
  onboarding: self-serve
  pricing: freemium
  public: false
  source:
  - plans
  - authentication
  - security
  trial: false
  try_now: true
agent_readiness:
  band: agent-ready
  band_gated_from: agent-native
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: false
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: verified
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: partial
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 46.6
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 48
  human_in_the_loop: 0
  name: Luma Agentic Access
  operation_count: 74
  slug: luma-agentic-access
  summary_line: 74 operations · 48 acting
api_count: 1
apis:
- baseURL: https://public-api.luma.com
  baseurl_source: declared
  description: The Calendars API from Luma — 25 operation(s) for calendars.
  name: Luma Calendars API
  slug: luma-calendars-api
- baseURL: https://public-api.luma.com
  baseurl_source: declared
  description: The Events API from Luma — 21 operation(s) for events.
  name: Luma Events API
  slug: luma-events-api
- baseURL: https://public-api.luma.com
  baseurl_source: declared
  description: The Memberships API from Luma — 3 operation(s) for memberships.
  name: Luma Memberships API
  slug: luma-memberships-api
- baseURL: https://public-api.luma.com
  baseurl_source: declared
  description: The Miscellaneous API from Luma — 3 operation(s) for miscellaneous.
  name: Luma Miscellaneous API
  slug: luma-miscellaneous-api
- baseURL: https://public-api.luma.com
  baseurl_source: declared
  description: The Organizations API from Luma — 5 operation(s) for organizations.
  name: Luma Organizations API
  slug: luma-organizations-api
- baseURL: https://public-api.luma.com
  baseurl_source: declared
  description: The Webhooks API from Luma — 5 operation(s) for webhooks.
  name: Luma Webhooks API
  slug: luma-webhooks-api
- baseURL: https://public-api.luma.com
  baseurl_source: declared
  description: The Webhook Types API from Luma — 0 operation(s) for webhook types.
  name: Luma Webhook Types API
  slug: luma-webhook-types-api
artifact_total: 223
collections:
- collection_type: open
  name: Luma Calendars API
  slug: open-luma-calendars-api
- collection_type: open
  name: Luma Calendars Events API
  slug: open-luma-events-api
- collection_type: open
  name: Luma Calendars Memberships API
  slug: open-luma-memberships-api
- collection_type: open
  name: Luma Calendars Miscellaneous API
  slug: open-luma-miscellaneous-api
- collection_type: open
  name: Luma Calendars Organizations API
  slug: open-luma-organizations-api
- collection_type: open
  name: Luma Calendars Webhooks API
  slug: open-luma-webhooks-api
common:
- group: commercial
  href: https://artifacts.apis.io/luma/plans/plans.yml
  title: ''
  type: Plans
  url: plans/plans.yml
- group: operate
  href: https://artifacts.apis.io/luma/rate-limits/rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/luma/finops/finops.yml
  title: ''
  type: FinOps
  url: finops/finops.yml
- group: other
  href: https://artifacts.apis.io/luma/capabilities/luma-capability-edges.yml
  title: Luma Business Capability Map
  type: CapabilityMap
  url: capabilities/luma-capability-edges.yml
- group: company
  title: ''
  type: Website
  url: https://www.luma.com/
- group: agent
  href: https://artifacts.apis.io/luma/agentic-access/luma-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/luma-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/luma/security/luma-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/luma-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/luma/security/luma-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/luma-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/luma/authentication/luma-authentication.yml
  title: ''
  type: Authentication
  url: authentication/luma-authentication.yml
- group: start
  title: ''
  type: Portal
  url: https://docs.luma.com
- group: docs
  title: ''
  type: Documentation
  url: https://docs.luma.com/reference
- group: commercial
  title: ''
  type: Pricing
  url: https://luma.com/pricing
- group: operate
  title: ''
  type: HelpCenter
  url: https://help.luma.com/
- group: other
  title: ''
  type: APIOverview
  url: https://help.luma.com/p/luma-api
- group: build
  title: ''
  type: SDKEmbedExamples
  url: https://github.com/luma-team/examples
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/luma-team
- group: other
  title: ''
  type: X
  url: https://x.com/LumaHQ
- group: operate
  title: ''
  type: StatusPage
  url: https://status.lu.ma
created: '2026-06-13'
description: Modern event hosting platform with REST APIs for creating events, managing ticketing, tracking attendance, and building community around live and virtual events.
examples:
- key_count: 3
  name: V1_Calendar_Add Event_Post_200_Response
  slug: v1_calendar_add-event_post_200_response
- key_count: 12
  name: V1_Calendar_Add Event_Post_Request
  slug: v1_calendar_add-event_post_request
- key_count: 1
  name: V1_Calendar_Admins_List_Get_200_Response
  slug: v1_calendar_admins_list_get_200_response
- key_count: 1
  name: V1_Calendar_Approve Event_Post_Request
  slug: v1_calendar_approve-event_post_request
- key_count: 1
  name: V1_Calendar_Lookup Event_Get_200_Response
  slug: v1_calendar_lookup-event_get_200_response
- key_count: 2
  name: V1_Calendar_Reject Event_Post_Request
  slug: v1_calendar_reject-event_post_request
- key_count: 2
  name: V1_Calendars_Contact Tags_Apply_Post_200_Response
  slug: v1_calendars_contact-tags_apply_post_200_response
- key_count: 3
  name: V1_Calendars_Contact Tags_Apply_Post_Request
  slug: v1_calendars_contact-tags_apply_post_request
- key_count: 1
  name: V1_Calendars_Contact Tags_Create_Post_200_Response
  slug: v1_calendars_contact-tags_create_post_200_response
- key_count: 2
  name: V1_Calendars_Contact Tags_Create_Post_Request
  slug: v1_calendars_contact-tags_create_post_request
- key_count: 1
  name: V1_Calendars_Contact Tags_Delete_Post_Request
  slug: v1_calendars_contact-tags_delete_post_request
- key_count: 2
  name: V1_Calendars_Contact Tags_List_Get_200_Response
  slug: v1_calendars_contact-tags_list_get_200_response
- key_count: 2
  name: V1_Calendars_Contact Tags_Unapply_Post_200_Response
  slug: v1_calendars_contact-tags_unapply_post_200_response
- key_count: 3
  name: V1_Calendars_Contact Tags_Unapply_Post_Request
  slug: v1_calendars_contact-tags_unapply_post_request
- key_count: 3
  name: V1_Calendars_Contact Tags_Update_Post_Request
  slug: v1_calendars_contact-tags_update_post_request
- key_count: 2
  name: V1_Calendars_Contacts_Import_Post_Request
  slug: v1_calendars_contacts_import_post_request
- key_count: 3
  name: V1_Calendars_Contacts_List_Get_200_Response
  slug: v1_calendars_contacts_list_get_200_response
- key_count: 9
  name: V1_Calendars_Coupons_Create_Post_200_Response
  slug: v1_calendars_coupons_create_post_200_response
- key_count: 5
  name: V1_Calendars_Coupons_Create_Post_Request
  slug: v1_calendars_coupons_create_post_request
- key_count: 3
  name: V1_Calendars_Coupons_List_Get_200_Response
  slug: v1_calendars_coupons_list_get_200_response
- key_count: 4
  name: V1_Calendars_Coupons_Update_Post_Request
  slug: v1_calendars_coupons_update_post_request
- key_count: 2
  name: V1_Calendars_Event Tags_Apply_Post_200_Response
  slug: v1_calendars_event-tags_apply_post_200_response
- key_count: 2
  name: V1_Calendars_Event Tags_Apply_Post_Request
  slug: v1_calendars_event-tags_apply_post_request
- key_count: 1
  name: V1_Calendars_Event Tags_Create_Post_200_Response
  slug: v1_calendars_event-tags_create_post_200_response
- key_count: 2
  name: V1_Calendars_Event Tags_Create_Post_Request
  slug: v1_calendars_event-tags_create_post_request
- key_count: 1
  name: V1_Calendars_Event Tags_Delete_Post_Request
  slug: v1_calendars_event-tags_delete_post_request
- key_count: 2
  name: V1_Calendars_Event Tags_List_Get_200_Response
  slug: v1_calendars_event-tags_list_get_200_response
- key_count: 2
  name: V1_Calendars_Event Tags_Unapply_Post_200_Response
  slug: v1_calendars_event-tags_unapply_post_200_response
- key_count: 2
  name: V1_Calendars_Event Tags_Unapply_Post_Request
  slug: v1_calendars_event-tags_unapply_post_request
- key_count: 3
  name: V1_Calendars_Event Tags_Update_Post_Request
  slug: v1_calendars_event-tags_update_post_request
- key_count: 3
  name: V1_Calendars_Events_List_Get_200_Response
  slug: v1_calendars_events_list_get_200_response
- key_count: 15
  name: V1_Calendars_Get_Get_200_Response
  slug: v1_calendars_get_get_200_response
- key_count: 15
  name: V1_Calendars_Update_Post_200_Response
  slug: v1_calendars_update_post_200_response
- key_count: 6
  name: V1_Calendars_Update_Post_Request
  slug: v1_calendars_update_post_request
- key_count: 1
  name: V1_Entity_Lookup_Get_200_Response
  slug: v1_entity_lookup_get_200_response
- key_count: 3
  name: V1_Events_Cancel_Post_Request
  slug: v1_events_cancel_post_request
- key_count: 3
  name: V1_Events_Cancel_Request_Post_200_Response
  slug: v1_events_cancel_request_post_200_response
- key_count: 1
  name: V1_Events_Cancel_Request_Post_Request
  slug: v1_events_cancel_request_post_request
- key_count: 9
  name: V1_Events_Coupons_Create_Post_200_Response
  slug: v1_events_coupons_create_post_200_response
- key_count: 7
  name: V1_Events_Coupons_Create_Post_Request
  slug: v1_events_coupons_create_post_request
- key_count: 3
  name: V1_Events_Coupons_List_Get_200_Response
  slug: v1_events_coupons_list_get_200_response
- key_count: 5
  name: V1_Events_Coupons_Update_Post_Request
  slug: v1_events_coupons_update_post_request
- key_count: 1
  name: V1_Events_Create_Post_200_Response
  slug: v1_events_create_post_200_response
- key_count: 20
  name: V1_Events_Create_Post_Request
  slug: v1_events_create_post_request
- key_count: 24
  name: V1_Events_Get_Get_200_Response
  slug: v1_events_get_get_200_response
- key_count: 6
  name: V1_Events_Guests_Add_Post_Request
  slug: v1_events_guests_add_post_request
- key_count: 18
  name: V1_Events_Guests_Get_Get_200_Response
  slug: v1_events_guests_get_get_200_response
- key_count: 3
  name: V1_Events_Guests_List_Get_200_Response
  slug: v1_events_guests_list_get_200_response
- key_count: 3
  name: V1_Events_Guests_Send Invites_Post_Request
  slug: v1_events_guests_send-invites_post_request
- key_count: 6
  name: V1_Events_Guests_Update Status_Post_Request
  slug: v1_events_guests_update-status_post_request
- key_count: 5
  name: V1_Events_Hosts_Add_Post_Request
  slug: v1_events_hosts_add_post_request
- key_count: 2
  name: V1_Events_Hosts_Remove_Post_Request
  slug: v1_events_hosts_remove_post_request
- key_count: 4
  name: V1_Events_Hosts_Update_Post_Request
  slug: v1_events_hosts_update_post_request
- key_count: 13
  name: V1_Events_Ticket Types_Create_Post_200_Response
  slug: v1_events_ticket-types_create_post_200_response
- key_count: 13
  name: V1_Events_Ticket Types_Create_Post_Request
  slug: v1_events_ticket-types_create_post_request
- key_count: 1
  name: V1_Events_Ticket Types_Delete_Post_Request
  slug: v1_events_ticket-types_delete_post_request
- key_count: 13
  name: V1_Events_Ticket Types_Get_Get_200_Response
  slug: v1_events_ticket-types_get_get_200_response
- key_count: 1
  name: V1_Events_Ticket Types_List_Get_200_Response
  slug: v1_events_ticket-types_list_get_200_response
- key_count: 13
  name: V1_Events_Ticket Types_Update_Post_200_Response
  slug: v1_events_ticket-types_update_post_200_response
- key_count: 13
  name: V1_Events_Ticket Types_Update_Post_Request
  slug: v1_events_ticket-types_update_post_request
- key_count: 22
  name: V1_Events_Update_Post_Request
  slug: v1_events_update_post_request
- key_count: 2
  name: V1_Images_Create Upload Url_Post_200_Response
  slug: v1_images_create-upload-url_post_200_response
- key_count: 1
  name: V1_Images_Create Upload Url_Post_Request
  slug: v1_images_create-upload-url_post_request
- key_count: 2
  name: V1_Memberships_Members_Add_Post_200_Response
  slug: v1_memberships_members_add_post_200_response
- key_count: 4
  name: V1_Memberships_Members_Add_Post_Request
  slug: v1_memberships_members_add_post_request
- key_count: 2
  name: V1_Memberships_Members_Update Status_Post_Request
  slug: v1_memberships_members_update-status_post_request
- key_count: 3
  name: V1_Memberships_Tiers_List_Get_200_Response
  slug: v1_memberships_tiers_list_get_200_response
- key_count: 1
  name: V1_Organizations_Admins_List_Get_200_Response
  slug: v1_organizations_admins_list_get_200_response
- key_count: 3
  name: V1_Organizations_Calendars_List_Get_200_Response
  slug: v1_organizations_calendars_list_get_200_response
- key_count: 3
  name: V1_Organizations_Events_List_Get_200_Response
  slug: v1_organizations_events_list_get_200_response
- key_count: 2
  name: V1_Organizations_Events_Transfer Calendar_Post_Request
  slug: v1_organizations_events_transfer-calendar_post_request
- key_count: 6
  name: V1_Users_Get Self_Get_200_Response
  slug: v1_users_get-self_get_200_response
- key_count: 1
  name: V1_Webhooks_Delete_Post_Request
  slug: v1_webhooks_delete_post_request
- key_count: 3
  name: V1_Webhooks_List_Get_200_Response
  slug: v1_webhooks_list_get_200_response
- key_count: 15
  name: V2_Organizations_Calendars_Create_Post_200_Response
  slug: v2_organizations_calendars_create_post_200_response
- key_count: 5
  name: V2_Organizations_Calendars_Create_Post_Request
  slug: v2_organizations_calendars_create_post_request
- key_count: 6
  name: V2_Webhooks_Create_Post_200_Response
  slug: v2_webhooks_create_post_200_response
- key_count: 2
  name: V2_Webhooks_Create_Post_Request
  slug: v2_webhooks_create_post_request
- key_count: 6
  name: V2_Webhooks_Get_Get_200_Response
  slug: v2_webhooks_get_get_200_response
- key_count: 6
  name: V2_Webhooks_Update_Post_200_Response
  slug: v2_webhooks_update_post_200_response
- key_count: 3
  name: V2_Webhooks_Update_Post_Request
  slug: v2_webhooks_update_post_request
- key_count: 2
  name: Webhook_Calendar_Event_Added_Post_Request
  slug: webhook_calendar_event_added_post_request
- key_count: 2
  name: Webhook_Calendar_Person_Subscribed_Post_Request
  slug: webhook_calendar_person_subscribed_post_request
- key_count: 2
  name: Webhook_Event_Canceled_Post_Request
  slug: webhook_event_canceled_post_request
- key_count: 2
  name: Webhook_Event_Created_Post_Request
  slug: webhook_event_created_post_request
- key_count: 2
  name: Webhook_Event_Updated_Post_Request
  slug: webhook_event_updated_post_request
- key_count: 2
  name: Webhook_Guest_Registered_Post_Request
  slug: webhook_guest_registered_post_request
- key_count: 2
  name: Webhook_Guest_Updated_Post_Request
  slug: webhook_guest_updated_post_request
- key_count: 2
  name: Webhook_Ticket_Registered_Post_Request
  slug: webhook_ticket_registered_post_request
finops:
- has_sources: false
  method: generated
  name: Finops
  primary_unit: ''
  service_category: ''
  slug: finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/luma.png
json_schemas:
- name: V1 Calendar Add Event Post 200 Response
  property_count: 3
  slug: v1_calendar_add_event_post_200_response
- name: V1 Calendar Add Event Post Request
  property_count: 0
  slug: v1_calendar_add_event_post_request
- name: V1 Calendar Admins List Get 200 Response
  property_count: 1
  slug: v1_calendar_admins_list_get_200_response
- name: V1 Calendar Approve Event Post 200 Response
  property_count: 0
  slug: v1_calendar_approve_event_post_200_response
- name: V1 Calendar Approve Event Post Request
  property_count: 1
  slug: v1_calendar_approve_event_post_request
- name: V1 Calendar Lookup Event Get 200 Response
  property_count: 1
  slug: v1_calendar_lookup_event_get_200_response
- name: V1 Calendar Reject Event Post 200 Response
  property_count: 0
  slug: v1_calendar_reject_event_post_200_response
- name: V1 Calendar Reject Event Post Request
  property_count: 2
  slug: v1_calendar_reject_event_post_request
- name: V1 Calendars Contact Tags Apply Post 200 Response
  property_count: 2
  slug: v1_calendars_contact_tags_apply_post_200_response
- name: V1 Calendars Contact Tags Apply Post Request
  property_count: 3
  slug: v1_calendars_contact_tags_apply_post_request
- name: V1 Calendars Contact Tags Create Post 200 Response
  property_count: 1
  slug: v1_calendars_contact_tags_create_post_200_response
- name: V1 Calendars Contact Tags Create Post Request
  property_count: 2
  slug: v1_calendars_contact_tags_create_post_request
- name: V1 Calendars Contact Tags Delete Post 200 Response
  property_count: 0
  slug: v1_calendars_contact_tags_delete_post_200_response
- name: V1 Calendars Contact Tags Delete Post Request
  property_count: 1
  slug: v1_calendars_contact_tags_delete_post_request
- name: V1 Calendars Contact Tags List Get 200 Response
  property_count: 2
  slug: v1_calendars_contact_tags_list_get_200_response
- name: V1 Calendars Contact Tags Unapply Post 200 Response
  property_count: 2
  slug: v1_calendars_contact_tags_unapply_post_200_response
- name: V1 Calendars Contact Tags Unapply Post Request
  property_count: 3
  slug: v1_calendars_contact_tags_unapply_post_request
- name: V1 Calendars Contact Tags Update Post 200 Response
  property_count: 0
  slug: v1_calendars_contact_tags_update_post_200_response
- name: V1 Calendars Contact Tags Update Post Request
  property_count: 3
  slug: v1_calendars_contact_tags_update_post_request
- name: V1 Calendars Contacts Import Post 200 Response
  property_count: 0
  slug: v1_calendars_contacts_import_post_200_response
- name: V1 Calendars Contacts Import Post Request
  property_count: 2
  slug: v1_calendars_contacts_import_post_request
- name: V1 Calendars Contacts List Get 200 Response
  property_count: 3
  slug: v1_calendars_contacts_list_get_200_response
- name: V1 Calendars Coupons Create Post 200 Response
  property_count: 9
  slug: v1_calendars_coupons_create_post_200_response
- name: V1 Calendars Coupons Create Post Request
  property_count: 5
  slug: v1_calendars_coupons_create_post_request
- name: V1 Calendars Coupons List Get 200 Response
  property_count: 3
  slug: v1_calendars_coupons_list_get_200_response
- name: V1 Calendars Coupons Update Post 200 Response
  property_count: 0
  slug: v1_calendars_coupons_update_post_200_response
- name: V1 Calendars Coupons Update Post Request
  property_count: 4
  slug: v1_calendars_coupons_update_post_request
- name: V1 Calendars Event Tags Apply Post 200 Response
  property_count: 2
  slug: v1_calendars_event_tags_apply_post_200_response
- name: V1 Calendars Event Tags Apply Post Request
  property_count: 2
  slug: v1_calendars_event_tags_apply_post_request
- name: V1 Calendars Event Tags Create Post 200 Response
  property_count: 1
  slug: v1_calendars_event_tags_create_post_200_response
- name: V1 Calendars Event Tags Create Post Request
  property_count: 2
  slug: v1_calendars_event_tags_create_post_request
- name: V1 Calendars Event Tags Delete Post 200 Response
  property_count: 0
  slug: v1_calendars_event_tags_delete_post_200_response
- name: V1 Calendars Event Tags Delete Post Request
  property_count: 1
  slug: v1_calendars_event_tags_delete_post_request
- name: V1 Calendars Event Tags List Get 200 Response
  property_count: 2
  slug: v1_calendars_event_tags_list_get_200_response
- name: V1 Calendars Event Tags Unapply Post 200 Response
  property_count: 2
  slug: v1_calendars_event_tags_unapply_post_200_response
- name: V1 Calendars Event Tags Unapply Post Request
  property_count: 2
  slug: v1_calendars_event_tags_unapply_post_request
- name: V1 Calendars Event Tags Update Post 200 Response
  property_count: 0
  slug: v1_calendars_event_tags_update_post_200_response
- name: V1 Calendars Event Tags Update Post Request
  property_count: 3
  slug: v1_calendars_event_tags_update_post_request
- name: V1 Calendars Events List Get 200 Response
  property_count: 3
  slug: v1_calendars_events_list_get_200_response
- name: V1 Calendars Get Get 200 Response
  property_count: 15
  slug: v1_calendars_get_get_200_response
- name: V1 Calendars Update Post 200 Response
  property_count: 15
  slug: v1_calendars_update_post_200_response
- name: V1 Calendars Update Post Request
  property_count: 6
  slug: v1_calendars_update_post_request
- name: V1 Entity Lookup Get 200 Response
  property_count: 1
  slug: v1_entity_lookup_get_200_response
- name: V1 Events Cancel Post 200 Response
  property_count: 0
  slug: v1_events_cancel_post_200_response
- name: V1 Events Cancel Post Request
  property_count: 3
  slug: v1_events_cancel_post_request
- name: V1 Events Cancel Request Post 200 Response
  property_count: 3
  slug: v1_events_cancel_request_post_200_response
- name: V1 Events Cancel Request Post Request
  property_count: 1
  slug: v1_events_cancel_request_post_request
- name: V1 Events Coupons Create Post 200 Response
  property_count: 9
  slug: v1_events_coupons_create_post_200_response
- name: V1 Events Coupons Create Post Request
  property_count: 7
  slug: v1_events_coupons_create_post_request
- name: V1 Events Coupons List Get 200 Response
  property_count: 3
  slug: v1_events_coupons_list_get_200_response
- name: V1 Events Coupons Update Post 200 Response
  property_count: 0
  slug: v1_events_coupons_update_post_200_response
- name: V1 Events Coupons Update Post Request
  property_count: 5
  slug: v1_events_coupons_update_post_request
- name: V1 Events Create Post 200 Response
  property_count: 1
  slug: v1_events_create_post_200_response
- name: V1 Events Create Post Request
  property_count: 20
  slug: v1_events_create_post_request
- name: V1 Events Get Get 200 Response
  property_count: 24
  slug: v1_events_get_get_200_response
- name: V1 Events Guests Add Post 200 Response
  property_count: 0
  slug: v1_events_guests_add_post_200_response
- name: V1 Events Guests Add Post Request
  property_count: 6
  slug: v1_events_guests_add_post_request
- name: V1 Events Guests Get Get 200 Response
  property_count: 18
  slug: v1_events_guests_get_get_200_response
- name: V1 Events Guests List Get 200 Response
  property_count: 3
  slug: v1_events_guests_list_get_200_response
- name: V1 Events Guests Send Invites Post 200 Response
  property_count: 0
  slug: v1_events_guests_send_invites_post_200_response
- name: V1 Events Guests Send Invites Post Request
  property_count: 3
  slug: v1_events_guests_send_invites_post_request
- name: V1 Events Guests Update Status Post 200 Response
  property_count: 0
  slug: v1_events_guests_update_status_post_200_response
- name: V1 Events Guests Update Status Post Request
  property_count: 6
  slug: v1_events_guests_update_status_post_request
- name: V1 Events Hosts Add Post 200 Response
  property_count: 0
  slug: v1_events_hosts_add_post_200_response
- name: V1 Events Hosts Add Post Request
  property_count: 5
  slug: v1_events_hosts_add_post_request
- name: V1 Events Hosts Remove Post 200 Response
  property_count: 0
  slug: v1_events_hosts_remove_post_200_response
- name: V1 Events Hosts Remove Post Request
  property_count: 2
  slug: v1_events_hosts_remove_post_request
- name: V1 Events Hosts Update Post 200 Response
  property_count: 0
  slug: v1_events_hosts_update_post_200_response
- name: V1 Events Hosts Update Post Request
  property_count: 4
  slug: v1_events_hosts_update_post_request
- name: V1 Events Ticket Types Create Post 200 Response
  property_count: 13
  slug: v1_events_ticket_types_create_post_200_response
- name: V1 Events Ticket Types Create Post Request
  property_count: 13
  slug: v1_events_ticket_types_create_post_request
- name: V1 Events Ticket Types Delete Post 200 Response
  property_count: 0
  slug: v1_events_ticket_types_delete_post_200_response
- name: V1 Events Ticket Types Delete Post Request
  property_count: 1
  slug: v1_events_ticket_types_delete_post_request
- name: V1 Events Ticket Types Get Get 200 Response
  property_count: 13
  slug: v1_events_ticket_types_get_get_200_response
- name: V1 Events Ticket Types List Get 200 Response
  property_count: 1
  slug: v1_events_ticket_types_list_get_200_response
- name: V1 Events Ticket Types Update Post 200 Response
  property_count: 13
  slug: v1_events_ticket_types_update_post_200_response
- name: V1 Events Ticket Types Update Post Request
  property_count: 13
  slug: v1_events_ticket_types_update_post_request
- name: V1 Events Update Post 200 Response
  property_count: 0
  slug: v1_events_update_post_200_response
- name: V1 Events Update Post Request
  property_count: 22
  slug: v1_events_update_post_request
- name: V1 Images Create Upload Url Post 200 Response
  property_count: 2
  slug: v1_images_create_upload_url_post_200_response
- name: V1 Images Create Upload Url Post Request
  property_count: 1
  slug: v1_images_create_upload_url_post_request
- name: V1 Memberships Members Add Post 200 Response
  property_count: 2
  slug: v1_memberships_members_add_post_200_response
- name: V1 Memberships Members Add Post Request
  property_count: 4
  slug: v1_memberships_members_add_post_request
- name: V1 Memberships Members Update Status Post 200 Response
  property_count: 0
  slug: v1_memberships_members_update_status_post_200_response
- name: V1 Memberships Members Update Status Post Request
  property_count: 2
  slug: v1_memberships_members_update_status_post_request
- name: V1 Memberships Tiers List Get 200 Response
  property_count: 3
  slug: v1_memberships_tiers_list_get_200_response
- name: V1 Organizations Admins List Get 200 Response
  property_count: 1
  slug: v1_organizations_admins_list_get_200_response
- name: V1 Organizations Calendars List Get 200 Response
  property_count: 3
  slug: v1_organizations_calendars_list_get_200_response
- name: V1 Organizations Events List Get 200 Response
  property_count: 3
  slug: v1_organizations_events_list_get_200_response
- name: V1 Organizations Events Transfer Calendar Post 200 Response
  property_count: 0
  slug: v1_organizations_events_transfer_calendar_post_200_response
- name: V1 Organizations Events Transfer Calendar Post Request
  property_count: 2
  slug: v1_organizations_events_transfer_calendar_post_request
- name: V1 Users Get Self Get 200 Response
  property_count: 6
  slug: v1_users_get_self_get_200_response
- name: V1 Webhooks Delete Post 200 Response
  property_count: 0
  slug: v1_webhooks_delete_post_200_response
- name: V1 Webhooks Delete Post Request
  property_count: 1
  slug: v1_webhooks_delete_post_request
- name: V1 Webhooks List Get 200 Response
  property_count: 3
  slug: v1_webhooks_list_get_200_response
- name: V2 Organizations Calendars Create Post 200 Response
  property_count: 15
  slug: v2_organizations_calendars_create_post_200_response
- name: V2 Organizations Calendars Create Post Request
  property_count: 5
  slug: v2_organizations_calendars_create_post_request
- name: V2 Webhooks Create Post 200 Response
  property_count: 6
  slug: v2_webhooks_create_post_200_response
- name: V2 Webhooks Create Post Request
  property_count: 2
  slug: v2_webhooks_create_post_request
- name: V2 Webhooks Get Get 200 Response
  property_count: 6
  slug: v2_webhooks_get_get_200_response
- name: V2 Webhooks Update Post 200 Response
  property_count: 6
  slug: v2_webhooks_update_post_200_response
- name: V2 Webhooks Update Post Request
  property_count: 3
  slug: v2_webhooks_update_post_request
- name: Webhook Calendar.Event.Added Post Request
  property_count: 2
  slug: webhook_calendar.event.added_post_request
- name: Webhook Calendar.Person.Subscribed Post Request
  property_count: 2
  slug: webhook_calendar.person.subscribed_post_request
- name: Webhook Event.Canceled Post Request
  property_count: 2
  slug: webhook_event.canceled_post_request
- name: Webhook Event.Created Post Request
  property_count: 2
  slug: webhook_event.created_post_request
- name: Webhook Event.Updated Post Request
  property_count: 2
  slug: webhook_event.updated_post_request
- name: Webhook Guest.Registered Post Request
  property_count: 2
  slug: webhook_guest.registered_post_request
- name: Webhook Guest.Updated Post Request
  property_count: 2
  slug: webhook_guest.updated_post_request
- name: Webhook Ticket.Registered Post Request
  property_count: 2
  slug: webhook_ticket.registered_post_request
jsonld:
- class_count: 0
  name: Api Context
  property_count: 0
  slug: api
- class_count: 0
  name: context Context
  property_count: 121
  slug: context
layout: provider
mcp_servers:
- description: Remote MCP server at mcp.luma.com over HTTP.
  name: Luma MCP Server
  slug: luma
modified: '2026-06-13'
name: Luma
nav: Providers
network: true
overview: 'Luma publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 7 APIs, including Calendars API, Events API, Memberships API, and 4 more. Tagged areas include Event, Event Management, Ticketing, Community, and Calendar.


  The Luma catalog on APIs.io includes 2 JSON-LD contexts and 1 Spectral governance ruleset.


  Luma''s developer surface includes authentication, developer portal, documentation, pricing, and 14 more developer resources.'
plans:
- name: Plans
  plan_count: 3
  slug: plans
random_paper: 31
rate_limits:
- limit_count: 0
  name: Rate Limits
  slug: rate-limits
rules:
- authorship: generated
  effective_rule_count: 5
  extends: []
  name: Luma — jsonschema rules
  rule_count: 5
  severity_counts:
    error: 0
    hint: 0
    info: 1
    warn: 4
  slug: luma-jsonschema-spectral-rules
score:
  band: thin
  composite: 36.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.43
      facet: regulatory
      mean: 15.1
      score: 24.6
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 35.6
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 36.32
  coverage:
    artifact_dirs: 21
    catalog_earned: 46.3
    catalog_earned_first_party: 0.0
    catalog_gap: 68.8
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 14.9
    contract_governance: 9.8
    contract_quality: 66.5
    developer_ergonomics: 30.2
    discoverability: 60.0
    operational_transparency: 21.4
  previous_composite: 36.3
  provenance:
    agentic_access: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 85.7
      total: 7
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 24.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/luma/luma-2026-06-20T184751.png
security:
- kind: authentication
  name: Luma Authentication
  slug: luma-authentication
  summary_line: apiKey · 1 scheme
- kind: domain-security
  name: Luma Domain Security
  slug: luma-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Luma Vulnerability Disclosure
  slug: luma-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: luma
tags:
- Event
- Event Management
- Ticketing
- Community
- Calendar
- Guests
- Attendance
website: https://www.luma.com/
---
