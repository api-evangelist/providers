---
access_model:
  confidence: high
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
  - rate-limits
  - security
  trial: false
  try_now: true
agent_readiness:
  band: agent-ready
  band_gated_from: agent-native
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: served
    cli: full
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: true
    dynamic_client_registration: true
    error_semantics: derived
    event_surface_described: verified
    idempotency: verified
    markdown_negotiation: na
    mcp_registry_listing: hosted
    mcp_server: verified
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: partial
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: partial
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: verified
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 68.1
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 661
  human_in_the_loop: 23
  name: ChatbotX Agentic Access
  operation_count: 1172
  slug: chatbotx-io-agentic-access
  summary_line: 1172 operations · 661 acting · 23 human-in-the-loop
api_count: 2
apis:
- description: Hosted Model Context Protocol server (Streamable HTTP, with legacy SSE) that exposes ChatbotX workspace operations to AI agents through a curated default tool set plus search_tools and call_tool meta-
  name: ChatbotX MCP Server
  slug: chatbotx-mcp-server
- baseURL: https://app.chatbotx.io/api
  baseurl_source: declared
  description: The Ads API from ChatbotX, for ads.
  name: ChatbotX Ads API
  slug: chatbotx-io-ads-api
- baseURL: https://app.chatbotx.io/api
  baseurl_source: declared
  description: The AI Agents API from ChatbotX, for ai agents.
  name: ChatbotX AI Agents API
  slug: chatbotx-io-ai-agents-api
- baseURL: https://app.chatbotx.io/api
  baseurl_source: declared
  description: The AI Files API from ChatbotX, for ai files.
  name: ChatbotX AI Files API
  slug: chatbotx-io-ai-files-api
- baseURL: https://app.chatbotx.io/api
  baseurl_source: declared
  description: The AI Functions API from ChatbotX, for ai functions.
  name: ChatbotX AI Functions API
  slug: chatbotx-io-ai-functions-api
- baseURL: https://app.chatbotx.io/api
  baseurl_source: declared
  description: The AI MCP Servers API from ChatbotX, for ai mcp servers.
  name: ChatbotX AI MCP Servers API
  slug: chatbotx-io-ai-mcp-servers-api
- baseURL: https://app.chatbotx.io/api
  baseurl_source: declared
  description: The AI Router API from ChatbotX, for ai router.
  name: ChatbotX AI Router API
  slug: chatbotx-io-ai-router-api
- baseURL: https://app.chatbotx.io/api
  baseurl_source: declared
  description: The Analytics API from ChatbotX, for analytics.
  name: ChatbotX Analytics API
  slug: chatbotx-io-analytics-api
- baseURL: https://app.chatbotx.io/api
  baseurl_source: declared
  description: The API Channel API from ChatbotX, for api channel.
  name: ChatbotX API Channel API
  slug: chatbotx-io-api-channel-api
- baseURL: https://app.chatbotx.io/api
  baseurl_source: declared
  description: The Appointment Calendars API from ChatbotX, for appointment calendars.
  name: ChatbotX Appointment Calendars API
  slug: chatbotx-io-appointment-calendars-api
- baseURL: https://app.chatbotx.io/api
  baseurl_source: declared
  description: The Appointment External Calendars API from ChatbotX, for appointment external calendars.
  name: ChatbotX Appointment External Calendars API
  slug: chatbotx-io-appointment-external-calendars-api
- baseURL: https://app.chatbotx.io/api
  baseurl_source: declared
  description: The Appointment Reminders API from ChatbotX, for appointment reminders.
  name: ChatbotX Appointment Reminders API
  slug: chatbotx-io-appointment-reminders-api
- baseURL: https://app.chatbotx.io/api
  baseurl_source: declared
  description: The Appointments API from ChatbotX, for appointments.
  name: ChatbotX Appointments API
  slug: chatbotx-io-appointments-api
- baseURL: https://app.chatbotx.io/api
  baseurl_source: declared
  description: The Bot Fields API from ChatbotX, for bot fields.
  name: ChatbotX Bot Fields API
  slug: chatbotx-io-bot-fields-api
- baseURL: https://app.chatbotx.io/api
  baseurl_source: declared
  description: The Bot Simulator API from ChatbotX, for bot simulator.
  name: ChatbotX Bot Simulator API
  slug: chatbotx-io-bot-simulator-api
- baseURL: https://app.chatbotx.io/api
  baseurl_source: declared
  description: The Broadcasts API from ChatbotX, for broadcasts.
  name: ChatbotX Broadcasts API
  slug: chatbotx-io-broadcasts-api
- baseURL: https://app.chatbotx.io/api
  baseurl_source: declared
  description: The Capabilities API from ChatbotX, for capabilities.
  name: ChatbotX Capabilities API
  slug: chatbotx-io-capabilities-api
- baseURL: https://app.chatbotx.io/api
  baseurl_source: declared
  description: The Channels API from ChatbotX, for channels.
  name: ChatbotX Channels API
  slug: chatbotx-io-channels-api
- baseURL: https://app.chatbotx.io/api
  baseurl_source: declared
  description: The Comment Automations API from ChatbotX, for comment automations.
  name: ChatbotX Comment Automations API
  slug: chatbotx-io-comment-automations-api
- baseURL: https://app.chatbotx.io/api
  baseurl_source: declared
  description: The Connections API from ChatbotX, for connections.
  name: ChatbotX Connections API
  slug: chatbotx-io-connections-api
- baseURL: https://app.chatbotx.io/api
  baseurl_source: declared
  description: The Contacts API from ChatbotX, for contacts.
  name: ChatbotX Contacts API
  slug: chatbotx-io-contacts-api
- baseURL: https://app.chatbotx.io/api
  baseurl_source: declared
  description: The Conversations API from ChatbotX, for conversations.
  name: ChatbotX Conversations API
  slug: chatbotx-io-conversations-api
- baseURL: https://app.chatbotx.io/api
  baseurl_source: declared
  description: The Conversions API from ChatbotX, for conversions.
  name: ChatbotX Conversions API
  slug: chatbotx-io-conversions-api
- baseURL: https://app.chatbotx.io/api
  baseurl_source: declared
  description: The Coupons API from ChatbotX, for coupons.
  name: ChatbotX Coupons API
  slug: chatbotx-io-coupons-api
- baseURL: https://app.chatbotx.io/api
  baseurl_source: declared
  description: The Custom Fields API from ChatbotX, for custom fields.
  name: ChatbotX Custom Fields API
  slug: chatbotx-io-custom-fields-api
- baseURL: https://app.chatbotx.io/api
  baseurl_source: declared
  description: The Discount Codes API from ChatbotX, for discount codes.
  name: ChatbotX Discount Codes API
  slug: chatbotx-io-discount-codes-api
- baseURL: https://app.chatbotx.io/api
  baseurl_source: declared
  description: The Dynamic Images API from ChatbotX, for dynamic images.
  name: ChatbotX Dynamic Images API
  slug: chatbotx-io-dynamic-images-api
- baseURL: https://app.chatbotx.io/api
  baseurl_source: declared
  description: The Ecommerce API from ChatbotX, for ecommerce.
  name: ChatbotX Ecommerce API
  slug: chatbotx-io-ecommerce-api
- baseURL: https://app.chatbotx.io/api
  baseurl_source: declared
  description: The Ecommerce Settings API from ChatbotX, for ecommerce settings.
  name: ChatbotX Ecommerce Settings API
  slug: chatbotx-io-ecommerce-settings-api
- baseURL: https://app.chatbotx.io/api
  baseurl_source: declared
  description: The EmailTopics API from ChatbotX, for emailtopics.
  name: ChatbotX Email Topics API
  slug: chatbotx-io-emailtopics-api
- baseURL: https://app.chatbotx.io/api
  baseurl_source: declared
  description: The Error Logs API from ChatbotX, for error logs.
  name: ChatbotX Error Logs API
  slug: chatbotx-io-error-logs-api
- baseURL: https://app.chatbotx.io/api
  baseurl_source: declared
  description: The External Webhooks API from ChatbotX, for external webhooks.
  name: ChatbotX External Webhooks API
  slug: chatbotx-io-external-webhooks-api
- baseURL: https://app.chatbotx.io/api
  baseurl_source: declared
  description: The Facebook Lead Ads API from ChatbotX, for facebook lead ads.
  name: ChatbotX Facebook Lead Ads API
  slug: chatbotx-io-facebook-lead-ads-api
- baseURL: https://app.chatbotx.io/api
  baseurl_source: declared
  description: The FB Comments API from ChatbotX, for fb comments.
  name: ChatbotX FB Comments API
  slug: chatbotx-io-fb-comments-api
- baseURL: https://app.chatbotx.io/api
  baseurl_source: declared
  description: The Flows API from ChatbotX, for flows.
  name: ChatbotX Flows API
  slug: chatbotx-io-flows-api
- baseURL: https://app.chatbotx.io/api
  baseurl_source: declared
  description: The Folders API from ChatbotX, for folders.
  name: ChatbotX Folders API
  slug: chatbotx-io-folders-api
- baseURL: https://app.chatbotx.io/api
  baseurl_source: declared
  description: The Google Ads API from ChatbotX, for google ads.
  name: ChatbotX Google Ads API
  slug: chatbotx-io-google-ads-api
- baseURL: https://app.chatbotx.io/api
  baseurl_source: declared
  description: The IG Comments API from ChatbotX, for ig comments.
  name: ChatbotX IG Comments API
  slug: chatbotx-io-ig-comments-api
- baseURL: https://app.chatbotx.io/api
  baseurl_source: declared
  description: The IG Stories API from ChatbotX, for ig stories.
  name: ChatbotX IG Stories API
  slug: chatbotx-io-ig-stories-api
- baseURL: https://app.chatbotx.io/api
  baseurl_source: declared
  description: The Inbound Webhooks API from ChatbotX, for inbound webhooks.
  name: ChatbotX Inbound Webhooks API
  slug: chatbotx-io-inbound-webhooks-api
- baseURL: https://app.chatbotx.io/api
  baseurl_source: declared
  description: The Integrations API from ChatbotX, for integrations.
  name: ChatbotX Integrations API
  slug: chatbotx-io-integrations-api
- baseURL: https://app.chatbotx.io/api
  baseurl_source: declared
  description: The Keywords API from ChatbotX, for keywords.
  name: ChatbotX Keywords API
  slug: chatbotx-io-keywords-api
- baseURL: https://app.chatbotx.io/api
  baseurl_source: declared
  description: The Leaderboards API from ChatbotX, for leaderboards.
  name: ChatbotX Leaderboards API
  slug: chatbotx-io-leaderboards-api
- baseURL: https://app.chatbotx.io/api
  baseurl_source: declared
  description: The Magic Links API from ChatbotX, for magic links.
  name: ChatbotX Magic Links API
  slug: chatbotx-io-magic-links-api
- baseURL: https://app.chatbotx.io/api
  baseurl_source: declared
  description: The Marketing Messages API from ChatbotX, for marketing messages.
  name: ChatbotX Marketing Messages API
  slug: chatbotx-io-marketing-messages-api
- baseURL: https://app.chatbotx.io/api
  baseurl_source: declared
  description: The Me API from ChatbotX, for me.
  name: ChatbotX Me API
  slug: chatbotx-io-me-api
- baseURL: https://app.chatbotx.io/api
  baseurl_source: declared
  description: The Media Library API from ChatbotX, for media library.
  name: ChatbotX Media Library API
  slug: chatbotx-io-media-library-api
- baseURL: https://app.chatbotx.io/api
  baseurl_source: declared
  description: The Members API from ChatbotX, for members.
  name: ChatbotX Members API
  slug: chatbotx-io-members-api
- baseURL: https://app.chatbotx.io/api
  baseurl_source: declared
  description: The Messages API from ChatbotX, for messages.
  name: ChatbotX Messages API
  slug: chatbotx-io-messages-api
- baseURL: https://app.chatbotx.io/api
  baseurl_source: declared
  description: The Messenger Templates API from ChatbotX, for messenger templates.
  name: ChatbotX Messenger Templates API
  slug: chatbotx-io-messenger-templates-api
- baseURL: https://app.chatbotx.io/api
  baseurl_source: declared
  description: The Meta Conversions API API from ChatbotX, for meta conversions api.
  name: ChatbotX Meta Conversions API
  slug: chatbotx-io-meta-conversions-api-api
- baseURL: https://app.chatbotx.io/api
  baseurl_source: declared
  description: The Mini Apps API from ChatbotX, for mini apps.
  name: ChatbotX Mini Apps API
  slug: chatbotx-io-mini-apps-api
- baseURL: https://app.chatbotx.io/api
  baseurl_source: declared
  description: The Minigames API from ChatbotX, for minigames.
  name: ChatbotX Minigames API
  slug: chatbotx-io-minigames-api
- baseURL: https://app.chatbotx.io/api
  baseurl_source: declared
  description: The Open Hours API from ChatbotX, for open hours.
  name: ChatbotX Open Hours API
  slug: chatbotx-io-open-hours-api
- baseURL: https://app.chatbotx.io/api
  baseurl_source: declared
  description: The Orders API from ChatbotX, for orders.
  name: ChatbotX Orders API
  slug: chatbotx-io-orders-api
- baseURL: https://app.chatbotx.io/api
  baseurl_source: declared
  description: The Payment Providers API from ChatbotX, for payment providers.
  name: ChatbotX Payment Providers API
  slug: chatbotx-io-payment-providers-api
- baseURL: https://app.chatbotx.io/api
  baseurl_source: declared
  description: The Pipelines API from ChatbotX, for pipelines.
  name: ChatbotX Pipelines API
  slug: chatbotx-io-pipelines-api
- baseURL: https://app.chatbotx.io/api
  baseurl_source: declared
  description: The Place Categories API from ChatbotX, for place categories.
  name: ChatbotX Place Categories API
  slug: chatbotx-io-place-categories-api
- baseURL: https://app.chatbotx.io/api
  baseurl_source: declared
  description: The Place Locations API from ChatbotX, for place locations.
  name: ChatbotX Place Locations API
  slug: chatbotx-io-place-locations-api
- baseURL: https://app.chatbotx.io/api
  baseurl_source: declared
  description: The Polls API from ChatbotX, for polls.
  name: ChatbotX Polls API
  slug: chatbotx-io-polls-api
- baseURL: https://app.chatbotx.io/api
  baseurl_source: declared
  description: The Post destinations API from ChatbotX, for post destinations.
  name: ChatbotX Post destinations API
  slug: chatbotx-io-post-destinations-api
- baseURL: https://app.chatbotx.io/api
  baseurl_source: declared
  description: The Posts API from ChatbotX, for posts.
  name: ChatbotX Posts API
  slug: chatbotx-io-posts-api
- baseURL: https://app.chatbotx.io/api
  baseurl_source: declared
  description: The Product Categories API from ChatbotX, for product categories.
  name: ChatbotX Product Categories API
  slug: chatbotx-io-product-categories-api
- baseURL: https://app.chatbotx.io/api
  baseurl_source: declared
  description: The Product Vendors API from ChatbotX, for product vendors.
  name: ChatbotX Product Vendors API
  slug: chatbotx-io-product-vendors-api
- baseURL: https://app.chatbotx.io/api
  baseurl_source: declared
  description: The Products API from ChatbotX, for products.
  name: ChatbotX Products API
  slug: chatbotx-io-products-api
- baseURL: https://app.chatbotx.io/api
  baseurl_source: declared
  description: The QR Codes API from ChatbotX, for qr codes.
  name: ChatbotX QR Codes API
  slug: chatbotx-io-qr-codes-api
- baseURL: https://app.chatbotx.io/api
  baseurl_source: declared
  description: The Questionnaire submissions API from ChatbotX, for questionnaire submissions.
  name: ChatbotX Questionnaire submissions API
  slug: chatbotx-io-questionnaire-submissions-api
- baseURL: https://app.chatbotx.io/api
  baseurl_source: declared
  description: The Questionnaires API from ChatbotX, for questionnaires.
  name: ChatbotX Questionnaires API
  slug: chatbotx-io-questionnaires-api
- baseURL: https://app.chatbotx.io/api
  baseurl_source: declared
  description: The Realtime API from ChatbotX, for realtime.
  name: ChatbotX Realtime API
  slug: chatbotx-io-realtime-api
- baseURL: https://app.chatbotx.io/api
  baseurl_source: declared
  description: The Ref Links API from ChatbotX, for ref links.
  name: ChatbotX Ref Links API
  slug: chatbotx-io-ref-links-api
- baseURL: https://app.chatbotx.io/api
  baseurl_source: declared
  description: The Response SLA API from ChatbotX, for response sla.
  name: ChatbotX Response SLA API
  slug: chatbotx-io-response-sla-api
- baseURL: https://app.chatbotx.io/api
  baseurl_source: declared
  description: The Reviews API from ChatbotX, for reviews.
  name: ChatbotX Reviews API
  slug: chatbotx-io-reviews-api
- baseURL: https://app.chatbotx.io/api
  baseurl_source: declared
  description: The Saved Replies API from ChatbotX, for saved replies.
  name: ChatbotX Saved Replies API
  slug: chatbotx-io-saved-replies-api
- baseURL: https://app.chatbotx.io/api
  baseurl_source: declared
  description: The Sequences API from ChatbotX, for sequences.
  name: ChatbotX Sequences API
  slug: chatbotx-io-sequences-api
- baseURL: https://app.chatbotx.io/api
  baseurl_source: declared
  description: The Shopify API from ChatbotX, for shopify.
  name: ChatbotX Shopify API
  slug: chatbotx-io-shopify-api
- baseURL: https://app.chatbotx.io/api
  baseurl_source: declared
  description: The Social accounts API from ChatbotX, for social accounts.
  name: ChatbotX Social accounts API
  slug: chatbotx-io-social-accounts-api
- baseURL: https://app.chatbotx.io/api
  baseurl_source: declared
  description: The Spreadsheets API from ChatbotX, for spreadsheets.
  name: ChatbotX Spreadsheets API
  slug: chatbotx-io-spreadsheets-api
- baseURL: https://app.chatbotx.io/api
  baseurl_source: declared
  description: The Tags API from ChatbotX, for tags.
  name: ChatbotX Tags API
  slug: chatbotx-io-tags-api
- baseURL: https://app.chatbotx.io/api
  baseurl_source: declared
  description: The Teams API from ChatbotX, for teams.
  name: ChatbotX Teams API
  slug: chatbotx-io-teams-api
- baseURL: https://app.chatbotx.io/api
  baseurl_source: declared
  description: The Template installations API from ChatbotX, for template installations.
  name: ChatbotX Template installations API
  slug: chatbotx-io-template-installations-api
- baseURL: https://app.chatbotx.io/api
  baseurl_source: declared
  description: The Template Messages API from ChatbotX, for template messages.
  name: ChatbotX Template Messages API
  slug: chatbotx-io-template-messages-api
- baseURL: https://app.chatbotx.io/api
  baseurl_source: declared
  description: The Template store API from ChatbotX, for template store.
  name: ChatbotX Template store API
  slug: chatbotx-io-template-store-api
- baseURL: https://app.chatbotx.io/api
  baseurl_source: declared
  description: The Templates API from ChatbotX, for templates.
  name: ChatbotX Templates API
  slug: chatbotx-io-templates-api
- baseURL: https://app.chatbotx.io/api
  baseurl_source: declared
  description: The Threads Comments API from ChatbotX, for threads comments.
  name: ChatbotX Threads Comments API
  slug: chatbotx-io-threads-comments-api
- baseURL: https://app.chatbotx.io/api
  baseurl_source: declared
  description: The TikTok Comments API from ChatbotX, for tiktok comments.
  name: ChatbotX TikTok Comments API
  slug: chatbotx-io-tiktok-comments-api
- baseURL: https://app.chatbotx.io/api
  baseurl_source: declared
  description: The TikTok Events API from ChatbotX, for tiktok events.
  name: ChatbotX TikTok Events API
  slug: chatbotx-io-tiktok-events-api
- baseURL: https://app.chatbotx.io/api
  baseurl_source: declared
  description: The Translation API from ChatbotX, for translation.
  name: ChatbotX Translation API
  slug: chatbotx-io-translation-api
- baseURL: https://app.chatbotx.io/api
  baseurl_source: declared
  description: The Triggers API from ChatbotX, for triggers.
  name: ChatbotX Triggers API
  slug: chatbotx-io-triggers-api
- baseURL: https://app.chatbotx.io/api
  baseurl_source: declared
  description: The User Persistent Menus API from ChatbotX, for user persistent menus.
  name: ChatbotX User Persistent Menus API
  slug: chatbotx-io-user-persistent-menus-api
- baseURL: https://app.chatbotx.io/api
  baseurl_source: declared
  description: The Web shop API from ChatbotX, for web shop.
  name: ChatbotX Web shop API
  slug: chatbotx-io-web-shop-api
- baseURL: https://app.chatbotx.io/api
  baseurl_source: declared
  description: The Webhooks API from ChatbotX, for webhooks.
  name: ChatbotX Webhooks API
  slug: chatbotx-io-webhooks-api
- baseURL: https://app.chatbotx.io/api
  baseurl_source: declared
  description: The WhatsApp Calls API from ChatbotX, for whatsapp calls.
  name: ChatbotX WhatsApp Calls API
  slug: chatbotx-io-whatsapp-calls-api
- baseURL: https://app.chatbotx.io/api
  baseurl_source: declared
  description: The WhatsApp Flows API from ChatbotX, for whatsapp flows.
  name: ChatbotX WhatsApp Flows API
  slug: chatbotx-io-whatsapp-flows-api
- baseURL: https://app.chatbotx.io/api
  baseurl_source: declared
  description: The WhatsApp Templates API from ChatbotX, for whatsapp templates.
  name: ChatbotX WhatsApp Templates API
  slug: chatbotx-io-whatsapp-templates-api
- baseURL: https://app.chatbotx.io/api
  baseurl_source: declared
  description: The WooCommerce API from ChatbotX, for woocommerce.
  name: ChatbotX Woo Commerce API
  slug: chatbotx-io-woocommerce-api
- baseURL: https://app.chatbotx.io/api
  baseurl_source: declared
  description: The Working Hours API from ChatbotX, for working hours.
  name: ChatbotX Working Hours API
  slug: chatbotx-io-working-hours-api
- baseURL: https://app.chatbotx.io/api
  baseurl_source: declared
  description: The Workspace API from ChatbotX, for workspace.
  name: ChatbotX Workspace API
  slug: chatbotx-io-workspace-api
- baseURL: https://app.chatbotx.io/api
  baseurl_source: declared
  description: The Workspaces API from ChatbotX, for workspaces.
  name: ChatbotX Workspaces API
  slug: chatbotx-io-workspaces-api
artifact_total: 112
asyncapis:
- description: ''
  name: Chatbotx Io Webhooks
  slug: chatbotx-io-webhooks
common:
- group: other
  href: https://artifacts.apis.io/chatbotx-io/capabilities/chatbotx-io-capability-edges.yml
  title: ChatbotX Business Capability Map
  type: CapabilityMap
  url: capabilities/chatbotx-io-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/chatbotx-io/agentic-access/chatbotx-io-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/chatbotx-io-agentic-access.yml
- group: operate
  href: https://artifacts.apis.io/chatbotx-io/rate-limits/chatbotx-io-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/chatbotx-io-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/chatbotx-io/plans/chatbotx-io-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/chatbotx-io-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/chatbotx-io/rules/chatbotx-io-rules.yml
  title: ''
  type: Spectral
  url: rules/chatbotx-io-rules.yml
- group: design
  href: https://artifacts.apis.io/chatbotx-io/json-ld/chatbotx-io-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/chatbotx-io-context.jsonld
- group: design
  href: https://artifacts.apis.io/chatbotx-io/vocabulary/chatbotx-io-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/chatbotx-io-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/chatbotx-io/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/chatbotx-io/asyncapi/chatbotx-io-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/chatbotx-io-webhooks.yml
- group: design
  href: https://artifacts.apis.io/chatbotx-io/data-model/chatbotx-io-data-model.yml
  title: ''
  type: DataModel
  url: data-model/chatbotx-io-data-model.yml
- group: build
  href: https://artifacts.apis.io/chatbotx-io/cli/chatbotx-io-cli.yml
  title: ''
  type: CLI
  url: cli/chatbotx-io-cli.yml
- group: operate
  href: https://artifacts.apis.io/chatbotx-io/changelog/chatbotx-io-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/chatbotx-io-changelog.yml
- group: design
  href: https://artifacts.apis.io/chatbotx-io/conventions/chatbotx-io-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/chatbotx-io-conventions.yml
- group: design
  href: https://artifacts.apis.io/chatbotx-io/conventions/chatbotx-io-conventions.yml
  title: ''
  type: Conventions
  url: conventions/chatbotx-io-conventions.yml
- group: design
  href: https://artifacts.apis.io/chatbotx-io/lifecycle/chatbotx-io-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/chatbotx-io-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/chatbotx-io/errors/chatbotx-io-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/chatbotx-io-problem-types.yml
- group: design
  href: https://artifacts.apis.io/chatbotx-io/conformance/chatbotx-io-conformance.yml
  title: ''
  type: Conformance
  url: conformance/chatbotx-io-conformance.yml
- group: other
  href: https://artifacts.apis.io/chatbotx-io/overlays/chatbotx-io-public-api-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/chatbotx-io-public-api-overlay.yaml
- group: agent
  href: https://artifacts.apis.io/chatbotx-io/llms/chatbotx-io-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/chatbotx-io-llms.txt
- group: build
  href: https://artifacts.apis.io/chatbotx-io/mcp/chatbotx-io-tool-crosswalk.yml
  title: ''
  type: X-ToolCrosswalk
  url: mcp/chatbotx-io-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/chatbotx-io/mcp/chatbotx-io-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/chatbotx-io-mcp.yml
- group: agent
  href: https://artifacts.apis.io/chatbotx-io/well-known/chatbotx-io-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/chatbotx-io-well-known.yml
- group: other
  href: https://artifacts.apis.io/chatbotx-io/hosts/chatbotx-io-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/chatbotx-io-hosts.yml
- group: build
  href: https://artifacts.apis.io/chatbotx-io/integrations/chatbotx-io-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/chatbotx-io-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/chatbotx-io/vendors/chatbotx-io-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/chatbotx-io-vendors.yml
- group: build
  href: https://artifacts.apis.io/chatbotx-io/packages/chatbotx-io-packages.yml
  title: ''
  type: SDKs
  url: packages/chatbotx-io-packages.yml
- group: build
  href: https://artifacts.apis.io/chatbotx-io/packages/chatbotx-io-packages.yml
  title: ''
  type: Packages
  url: packages/chatbotx-io-packages.yml
- group: auth
  href: https://artifacts.apis.io/chatbotx-io/authentication/chatbotx-io-authentication.yml
  title: ''
  type: Authentication
  url: authentication/chatbotx-io-authentication.yml
- group: company
  title: ''
  type: Website
  url: https://chatbotx.io/
- group: docs
  title: ''
  type: Documentation
  url: https://chatbotx.io/docs
- group: docs
  title: ''
  type: APIReference
  url: https://chatbotx.io/docs/api-reference/api-overview
- group: start
  title: ''
  type: GettingStarted
  url: https://chatbotx.io/docs/quickstart
- group: company
  title: ''
  type: Blog
  url: https://chatbotx.io/blog
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/ChatbotXIO
- group: build
  title: ''
  type: SourceCode
  url: https://github.com/ChatbotXIO/ChatbotX
- group: operate
  title: ''
  type: Roadmap
  url: https://chatbotx.canny.io
- group: commercial
  title: ''
  type: Pricing
  url: https://chatbotx.io/pricing
- group: start
  title: ''
  type: SignUp
  url: https://app.chatbotx.io/auth/sign-up
- group: commercial
  title: ''
  type: TermsOfService
  url: https://chatbotx.io/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://chatbotx.io/privacy
- group: operate
  title: ''
  type: Support
  url: https://chatbotx.io/contact
- group: operate
  title: ''
  type: ChangeLog
  url: https://chatbotx.io/docs/changelog
- group: company
  title: ''
  type: About
  url: https://chatbotx.io/about
- group: auth
  href: https://artifacts.apis.io/chatbotx-io/security/chatbotx-io-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/chatbotx-io-domain-security.yml
- group: other
  title: ''
  type: DataSubjectRequest
  url: https://chatbotx.io/privacy
- group: operate
  title: ''
  type: IncidentNotification
  url: https://chatbotx.io/dpa/
- group: other
  title: ''
  type: ExitAssistance
  url: https://chatbotx.io/dpa/
created: '2026-12-24'
description: ChatbotX is an open-source, AI-first omnichannel chatbot and marketing automation platform (positioned as a ManyChat alternative) developed and operated by AhaChat LLC of Denver, Colorado. It runs automated flows, AI agents, a shared live-chat inbox, CRM contacts, broadcasts, sequences, comment automation, commerce catalogs and ad-conversion tracking across WhatsApp, Messenger, Instagram, TikTok, Telegram, Zalo, email, SMS and webchat, offered as a managed cloud with a free tier or self-hosted via Docker. Developers reach it through a public REST API, the chatbotx CLI and a hosted MCP server with OAuth 2.1.
image: https://chatbotx.io/wp-content/themes/chatbotx-theme/assets/images/brand/favicon.jpeg
jsonld:
- class_count: 1
  name: Chatbotx Io Context
  property_count: 5
  slug: chatbotx-io-context
layout: provider
mcp_servers:
- description: Remote MCP server at app.chatbotx.io requiring OAuth; 43 tools listed.
  name: ChatbotX MCP Server
  slug: chatbotx-mcp-server
modified: '2026-12-24'
name: ChatbotX
nav: Providers
network: true
overview: 'ChatbotX publishes 2 API contracts, indexed on the [APIs.io](https://apis.io/) network as 98 APIs, including Ads API, AI Agents API, AI Files API, and 95 more. Tagged areas include Chatbots, Conversational AI, AI Agents, Marketing Automation, and Messaging.


  The ChatbotX catalog on APIs.io includes 1 event-driven AsyncAPI specification, 1 JSON-LD context, and 1 Spectral governance ruleset.


  ChatbotX''s developer surface includes CLI, changelog, authentication, documentation, API reference, getting-started guide, engineering blog, and 40 more developer resources.'
plans:
- name: ChatbotX Plans Pricing
  plan_count: 5
  slug: chatbotx-io-plans-pricing
random_paper: 2
rate_limits:
- limit_count: 1
  name: ChatbotX Rate Limits
  slug: chatbotx-io-rate-limits
rules:
- authorship: generated
  effective_rule_count: 92
  extends:
  - spectral:oas
  name: ChatbotX API Rules
  rule_count: 51
  severity_counts:
    error: 48
    hint: 0
    info: 1
    warn: 2
  slug: chatbotx-io-rules
score:
  band: strong
  composite: 54.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.79
      facet: regulatory
      mean: 17.9
      score: 29.8
      weight: 0.15
    - against: peer mean
      contribution: 2.62
      facet: upsert
      mean: 7.06
      score: 33.3
      weight: 0.1
    base: 49.99
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 54.4
  coverage:
    artifact_dirs: 29
    catalog_earned: 67.8
    catalog_earned_first_party: 20.0
    catalog_gap: 47.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 61.7
    contract_governance: 22.0
    contract_quality: 28.2
    developer_ergonomics: 69.8
    discoverability: 75.0
    operational_transparency: 50.0
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 97
      marker_coverage: 100.0
      total: 97
    mcp: first-party
    skills: first-party
  regulatory:
    applies: true
    matched_via: residual_tags
    regime: AI & Biometrics
    regime_id: ai_biometrics
    score: 29.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: true
    score: 33.3
security:
- kind: authentication
  name: ChatbotX Authentication
  slug: chatbotx-io-authentication
  summary_line: apiKey/http · 2 schemes
- kind: domain-security
  name: ChatbotX Domain Security
  slug: chatbotx-io-domain-security
  summary_line: TLSv1.3 · DMARC
skill_count: 5
skills:
- name: chatbotx-io-broadcast-control
  slug: chatbotx-io-broadcast-control
  url: https://artifacts.apis.io/chatbotx-io/skills/chatbotx-io-broadcast-control.md
- name: chatbotx-io-build-and-publish-flow
  slug: chatbotx-io-build-and-publish-flow
  url: https://artifacts.apis.io/chatbotx-io/skills/chatbotx-io-build-and-publish-flow.md
- name: chatbotx-io-contact-messaging
  slug: chatbotx-io-contact-messaging
  url: https://artifacts.apis.io/chatbotx-io/skills/chatbotx-io-contact-messaging.md
- name: chatbotx-mcp
  slug: chatbotx-io-provider-chatbotx-mcp
  url: https://artifacts.apis.io/chatbotx-io/skills/chatbotx-io-provider-chatbotx-mcp.md
- name: chatbotx
  slug: chatbotx-io-provider-chatbotx
  url: https://artifacts.apis.io/chatbotx-io/skills/chatbotx-io-provider-chatbotx.md
slug: chatbotx-io
tags:
- Chatbots
- Conversational AI
- AI Agents
- Marketing Automation
- Messaging
- WhatsApp
- Omnichannel
- CRM
- MCP
- Open Source
website: https://chatbotx.io/
---
