---
access_model:
  confidence: high
  label: Paid
  onboarding: unknown
  pricing: paid
  public: false
  source:
  - plans
  - authentication
  - rate-limits
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-native
  dimensions:
    agent_card: conformant
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: signal
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: true
    dynamic_client_registration: true
    error_semantics: verified
    event_surface_described: verified
    idempotency: verified
    markdown_negotiation: true
    mcp_registry_listing: listed
    mcp_server: verified
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: false
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: verified
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 74.5
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 234
  human_in_the_loop: 6
  name: GetSales Agentic Access
  operation_count: 379
  slug: getsales-io-agentic-access
  summary_line: 379 operations · 234 acting · 6 human-in-the-loop
api_count: 6
apis:
- description: 'Managed remote MCP server for a GetSales workspace over streamable HTTP with OAuth (or a gs_live_ API key): four meta-tools (search_tools, describe_tool, call_tool, list_toolsets) over every tool of t'
  name: GetSales MCP Server
  slug: getsales-io-mcp-server
- description: Public MCP server that searches and reads the GetSales documentation; it cannot call the API and needs no key.
  name: GetSales Documentation MCP Server
  slug: getsales-io-docs-mcp-server
- baseURL: https://api2.getsales.io/playtables/v1
  baseurl_source: declared
  description: Registry package `mcp.playtables/activities`, served on MCP mount `playtables.rows`.
  name: GetSales Activities API
  slug: getsales-io-activities-api
- baseURL: https://api2.getsales.io/playtables/v1
  baseurl_source: declared
  description: Registry package `mcp.playtables/activity_objects`, served on MCP mount `playtables.rows`.
  name: GetSales Activity Objects API
  slug: getsales-io-activity-objects-api
- baseURL: https://api2.getsales.io/unibox/v1
  baseurl_source: declared
  description: Registry package `mcp.unibox/agent_answers`, served on MCP mount `ai-sdr.training`.
  name: GetSales Agent Answers API
  slug: getsales-io-agent-answers-api
- baseURL: https://api2.getsales.io/unibox/v1
  baseurl_source: declared
  description: Registry package `mcp.unibox/agent_conversation_uploads`, served on MCP mount `ai-sdr.training`.
  name: GetSales Agent Conversation Uploads API
  slug: getsales-io-agent-conversation-uploads-api
- baseURL: https://api2.getsales.io/unibox/v1
  baseurl_source: declared
  description: Registry package `mcp.unibox/agent_examples`, served on MCP mount `ai-sdr.training`.
  name: GetSales Agent Examples API
  slug: getsales-io-agent-examples-api
- baseURL: https://api2.getsales.io/unibox/v1
  baseurl_source: declared
  description: Registry package `mcp.unibox/agent_hints`, served on MCP mount `ai-sdr.training`.
  name: GetSales Agent Hints API
  slug: getsales-io-agent-hints-api
- baseURL: https://api2.getsales.io/unibox/v1
  baseurl_source: declared
  description: Registry package `mcp.unibox/agent_plans`, served on MCP mount `ai-sdr.agents`.
  name: GetSales Agent Plans API
  slug: getsales-io-agent-plans-api
- baseURL: https://api2.getsales.io/unibox/v1
  baseurl_source: declared
  description: Registry package `mcp.unibox/agent_runs`, served on MCP mount `ai-sdr.agents`.
  name: GetSales Agent Runs API
  slug: getsales-io-agent-runs-api
- baseURL: https://api2.getsales.io/unibox/v1
  baseurl_source: declared
  description: Registry package `mcp.unibox/agent_scenarios`, served on MCP mount `ai-sdr.agents`.
  name: GetSales Agent Scenarios API
  slug: getsales-io-agent-scenarios-api
- baseURL: https://api2.getsales.io/unibox/v1
  baseurl_source: declared
  description: Registry package `mcp.unibox/agent_source_parses`, served on MCP mount `ai-sdr.training`.
  name: GetSales Agent Source Parses API
  slug: getsales-io-agent-source-parses-api
- baseURL: https://api2.getsales.io/unibox/v1
  baseurl_source: declared
  description: Registry package `mcp.unibox/agent_sources`, served on MCP mount `ai-sdr.training`.
  name: GetSales Agent Sources API
  slug: getsales-io-agent-sources-api
- baseURL: https://api2.getsales.io/unibox/v1
  baseurl_source: declared
  description: Registry package `mcp.unibox/agent_tests`, served on MCP mount `ai-sdr.training`.
  name: GetSales Agent Tests API
  slug: getsales-io-agent-tests-api
- baseURL: https://api2.getsales.io/unibox/v1
  baseurl_source: declared
  description: Registry package `mcp.unibox/agents`, served on MCP mount `workspace.team`.
  name: GetSales Agents API
  slug: getsales-io-agents-api
- baseURL: https://api2.getsales.io/id/v1
  baseurl_source: declared
  description: Registry package `mcp.id/api_keys`, served on MCP mount `workspace.access`.
  name: GetSales API Keys API
  slug: getsales-io-api-keys-api
- baseURL: https://api2.getsales.io/id/v1
  baseurl_source: declared
  description: Registry package `mcp.id/billing_accounts`, served on MCP mount `workspace.billing`.
  name: GetSales Billing Accounts API
  slug: getsales-io-billing-accounts-api
- baseURL: https://api2.getsales.io/id/v1
  baseurl_source: declared
  description: Registry package `mcp.id/billing_payment_methods`, served on MCP mount `workspace.billing`.
  name: GetSales Billing Payment Methods API
  slug: getsales-io-billing-payment-methods-api
- baseURL: https://api2.getsales.io/id/v1
  baseurl_source: declared
  description: Registry package `mcp.id/billing_products`, served on MCP mount `workspace.billing`.
  name: GetSales Billing Products API
  slug: getsales-io-billing-products-api
- baseURL: https://api2.getsales.io/id/v1
  baseurl_source: declared
  description: Registry package `mcp.id/billing_subscriptions`, served on MCP mount `workspace.billing`.
  name: GetSales Billing Subscriptions API
  slug: getsales-io-billing-subscriptions-api
- baseURL: https://api2.getsales.io/id/v1
  baseurl_source: declared
  description: Registry package `mcp.id/billing_transactions`, served on MCP mount `workspace.billing`.
  name: GetSales Billing Transactions API
  slug: getsales-io-billing-transactions-api
- baseURL: https://api2.getsales.io/playtables/v1
  baseurl_source: declared
  description: Registry package `mcp.playtables/companies`, served on MCP mount `playtables.rows`.
  name: GetSales Companies API
  slug: getsales-io-companies-api
- baseURL: https://api2.getsales.io/unibox/v1
  baseurl_source: declared
  description: Registry package `mcp.unibox/conversations`, served on MCP mount `inbox`.
  name: GetSales Conversations API
  slug: getsales-io-conversations-api
- baseURL: https://api2.getsales.io/playtables/v1
  baseurl_source: declared
  description: Registry package `mcp.playtables/credit_ledger_entries`, served on MCP mount `workspace.billing`.
  name: GetSales Credit Ledger Entries API
  slug: getsales-io-credit-ledger-entries-api
- baseURL: https://api2.getsales.io/id/v1
  baseurl_source: declared
  description: Registry package `mcp.id/credit_lots`, served on MCP mount `workspace.billing`.
  name: GetSales Credit Lots API
  slug: getsales-io-credit-lots-api
- baseURL: https://api2.getsales.io/id/v1
  baseurl_source: declared
  description: Registry package `mcp.id/credit_transactions`, served on MCP mount `workspace.billing`.
  name: GetSales Credit Transactions API
  slug: getsales-io-credit-transactions-api
- baseURL: https://api2.getsales.io/integrations/v1
  baseurl_source: declared
  description: Registry package `mcp.integrations/custom_tools`, served on MCP mount `workspace.integrations`.
  name: GetSales Custom Tools API
  slug: getsales-io-custom-tools-api
- baseURL: https://api2.getsales.io/data/v1
  baseurl_source: declared
  description: Registry package `mcp.data/data_companies`, served on MCP mount `data`.
  name: GetSales Data Companies API
  slug: getsales-io-data-companies-api
- baseURL: https://api2.getsales.io/data/v1
  baseurl_source: declared
  description: Registry package `mcp.data/data_people`, served on MCP mount `data`.
  name: GetSales Data People API
  slug: getsales-io-data-people-api
- baseURL: https://api2.getsales.io/data/v1
  baseurl_source: declared
  description: Registry package `mcp.data/data_searches`, served on MCP mount `data`.
  name: GetSales Data Searches API
  slug: getsales-io-data-searches-api
- baseURL: https://api2.getsales.io/playtables/v1
  baseurl_source: declared
  description: Registry package `mcp.playtables/data_source_items`, served on MCP mount `playtables.sources`.
  name: GetSales Data Source Items API
  slug: getsales-io-data-source-items-api
- baseURL: https://api2.getsales.io/playtables/v1
  baseurl_source: declared
  description: Registry package `mcp.playtables/data_sources`, served on MCP mount `playtables.sources`.
  name: GetSales Data Sources API
  slug: getsales-io-data-sources-api
- baseURL: https://api2.getsales.io/data/v1
  baseurl_source: declared
  description: Registry package `mcp.data/data_usage_days`, served on MCP mount `data`.
  name: GetSales Data Usage Days API
  slug: getsales-io-data-usage-days-api
- baseURL: https://api2.getsales.io/id/v1
  baseurl_source: declared
  description: Registry package `mcp.id/deletions`, served on MCP mount `workspace.team`.
  name: GetSales Deletions API
  slug: getsales-io-deletions-api
- baseURL: https://api2.getsales.io/unibox/v1
  baseurl_source: declared
  description: Registry package `mcp.unibox/gtm_api`, served on MCP mount `gtm-api`.
  name: GetSales Gtm API
  slug: getsales-io-gtm-api-api
- baseURL: https://api2.getsales.io/id/v1
  baseurl_source: declared
  description: Registry package `mcp.id/gtm_connections`, served on MCP mount `sender-accounts`.
  name: GetSales Gtm Connections API
  slug: getsales-io-gtm-connections-api
- baseURL: https://api2.getsales.io/unibox/v1
  baseurl_source: declared
  description: Registry package `mcp.unibox/messages`, served on MCP mount `inbox`.
  name: GetSales Messages API
  slug: getsales-io-messages-api
- baseURL: https://api2.getsales.io/playtables/v1
  baseurl_source: declared
  description: Registry package `mcp.playtables/notes`, served on MCP mount `playtables.crm`.
  name: GetSales Notes API
  slug: getsales-io-notes-api
- baseURL: https://api2.getsales.io/id/v1
  baseurl_source: declared
  description: Registry package `mcp.id/notification_preferences`, served on MCP mount `workspace.team`.
  name: GetSales Notification Preferences API
  slug: getsales-io-notification-preferences-api
- baseURL: https://api2.getsales.io/id/v1
  baseurl_source: declared
  description: Registry package `mcp.id/notifications`, served on MCP mount `workspace.team`.
  name: GetSales Notifications API
  slug: getsales-io-notifications-api
- baseURL: https://api2.getsales.io/id/v1
  baseurl_source: declared
  description: Registry package `mcp.id/oauth_authorizations`, served on MCP mount `workspace.access`.
  name: GetSales OAUTH Authorizations API
  slug: getsales-io-oauth-authorizations-api
- baseURL: https://api2.getsales.io/id/v1
  baseurl_source: declared
  description: Registry package `mcp.id/oauth_clients`, served on MCP mount `workspace.access`.
  name: GetSales OAUTH Clients API
  slug: getsales-io-oauth-clients-api
- baseURL: https://api2.getsales.io/playtables/v1
  baseurl_source: declared
  description: Registry package `mcp.playtables/people`, served on MCP mount `playtables.rows`.
  name: GetSales People API
  slug: getsales-io-people-api
- baseURL: https://api2.getsales.io/playtables/v1
  baseurl_source: declared
  description: Registry package `mcp.playtables/pipeline_stages`, served on MCP mount `playtables.crm`.
  name: GetSales Pipeline Stages API
  slug: getsales-io-pipeline-stages-api
- baseURL: https://api2.getsales.io/playtables/v1
  baseurl_source: declared
  description: Registry package `mcp.playtables/plays`, served on MCP mount `signals`.
  name: GetSales Plays API
  slug: getsales-io-plays-api
- baseURL: https://api2.getsales.io/playtables/v1
  baseurl_source: declared
  description: Registry package `mcp.playtables/playtable_field_values`, served on MCP mount `playtables.columns`.
  name: GetSales Playtable Field Values API
  slug: getsales-io-playtable-field-values-api
- baseURL: https://api2.getsales.io/playtables/v1
  baseurl_source: declared
  description: Registry package `mcp.playtables/playtable_fields`, served on MCP mount `playtables.columns`.
  name: GetSales Playtable Fields API
  slug: getsales-io-playtable-fields-api
- baseURL: https://api2.getsales.io/playtables/v1
  baseurl_source: declared
  description: Registry package `mcp.playtables/playtable_runs`, served on MCP mount `playtables.columns`.
  name: GetSales Playtable Runs API
  slug: getsales-io-playtable-runs-api
- baseURL: https://api2.getsales.io/playtables/v1
  baseurl_source: declared
  description: Registry package `mcp.playtables/playtable_views`, served on MCP mount `playtables.tables`.
  name: GetSales Playtable Views API
  slug: getsales-io-playtable-views-api
- baseURL: https://api2.getsales.io/playtables/v1
  baseurl_source: declared
  description: Registry package `mcp.playtables/playtables`, served on MCP mount `playtables.tables`.
  name: GetSales Playtables API
  slug: getsales-io-playtables-api
- baseURL: https://api2.getsales.io/signals/v1
  baseurl_source: declared
  description: Registry package `mcp.signals/profile_view_sightings`, served on MCP mount `signals`.
  name: GetSales Profile View Sightings API
  slug: getsales-io-profile-view-sightings-api
- baseURL: https://api2.getsales.io/integrations/v1
  baseurl_source: declared
  description: Registry package `mcp.integrations/provider_calls`, served on MCP mount `workspace.integrations`.
  name: GetSales Provider Calls API
  slug: getsales-io-provider-calls-api
- baseURL: https://api2.getsales.io/integrations/v1
  baseurl_source: declared
  description: Registry package `mcp.integrations/provider_connections`, served on MCP mount `workspace.integrations`.
  name: GetSales Provider Connections API
  slug: getsales-io-provider-connections-api
- baseURL: https://api2.getsales.io/id/v1
  baseurl_source: declared
  description: Registry package `mcp.id/resource_transfers`, served on MCP mount `workspace.billing`.
  name: GetSales Resource Transfers API
  slug: getsales-io-resource-transfers-api
- baseURL: https://api2.getsales.io/id/v1
  baseurl_source: declared
  description: Registry package `mcp.id/sender_profile_moves`, served on MCP mount `sender-profiles`.
  name: GetSales Sender Profile Moves API
  slug: getsales-io-sender-profile-moves-api
- baseURL: https://api2.getsales.io/unibox/v1
  baseurl_source: declared
  description: Registry package `mcp.unibox/sender_profile_variables`, served on MCP mount `sender-profiles`.
  name: GetSales Sender Profile Variables API
  slug: getsales-io-sender-profile-variables-api
- baseURL: https://api2.getsales.io/signals/v1
  baseurl_source: declared
  description: Registry package `mcp.signals/signal_settings`, served on MCP mount `workspace.website-tracking`.
  name: GetSales Signal Settings API
  slug: getsales-io-signal-settings-api
- baseURL: https://api2.getsales.io/integrations/v1
  baseurl_source: declared
  description: Registry package `mcp.integrations/slack_channels`, served on MCP mount `workspace.integrations`.
  name: GetSales Slack Channels API
  slug: getsales-io-slack-channels-api
- baseURL: https://api2.getsales.io/id/v1
  baseurl_source: declared
  description: Registry package `mcp.id/ssl_certificates`, served on MCP mount `workspace.whitelabel`.
  name: GetSales Ssl Certificates API
  slug: getsales-io-ssl-certificates-api
- baseURL: https://api2.getsales.io/playtables/v1
  baseurl_source: declared
  description: Registry package `mcp.playtables/stoplist_entries`, served on MCP mount `playtables.crm`.
  name: GetSales Stoplist Entries API
  slug: getsales-io-stoplist-entries-api
- baseURL: https://api2.getsales.io/id/v1
  baseurl_source: declared
  description: Registry package `mcp.id/subscription_allocations`, served on MCP mount `workspace.billing`.
  name: GetSales Subscription Allocations API
  slug: getsales-io-subscription-allocations-api
- baseURL: https://api2.getsales.io/playtables/v1
  baseurl_source: declared
  description: Registry package `mcp.playtables/tags`, served on MCP mount `playtables.crm`.
  name: GetSales Tags API
  slug: getsales-io-tags-api
- baseURL: https://api2.getsales.io/unibox/v1
  baseurl_source: declared
  description: Registry package `mcp.unibox/tasks`, served on MCP mount `inbox`.
  name: GetSales Tasks API
  slug: getsales-io-tasks-api
- baseURL: https://api2.getsales.io/id/v1
  baseurl_source: declared
  description: Registry package `mcp.id/team_members`, served on MCP mount `workspace.team`.
  name: GetSales Team Members API
  slug: getsales-io-team-members-api
- baseURL: https://api2.getsales.io/id/v1
  baseurl_source: declared
  description: Registry package `mcp.id/teams`, served on MCP mount `workspace.team`.
  name: GetSales Teams API
  slug: getsales-io-teams-api
- baseURL: https://api2.getsales.io/unibox/v1
  baseurl_source: declared
  description: Registry package `mcp.unibox/timeline`, served on MCP mount `inbox`.
  name: GetSales Timeline API
  slug: getsales-io-timeline-api
- baseURL: https://api2.getsales.io/id/v1
  baseurl_source: declared
  description: Registry package `mcp.id/user_profiles`, served on MCP mount `workspace.team`.
  name: GetSales User Profiles API
  slug: getsales-io-user-profiles-api
- baseURL: https://api2.getsales.io/id/v1
  baseurl_source: declared
  description: Registry package `mcp.id/users`, served on MCP mount `workspace.team`.
  name: GetSales Users API
  slug: getsales-io-users-api
- baseURL: https://api2.getsales.io/integrations/v1
  baseurl_source: declared
  description: Registry package `mcp.integrations/webhook_logs`, served on MCP mount `workspace.webhooks`.
  name: GetSales Webhook Logs API
  slug: getsales-io-webhook-logs-api
- baseURL: https://api2.getsales.io/integrations/v1
  baseurl_source: declared
  description: Registry package `mcp.integrations/webhooks`, served on MCP mount `workspace.webhooks`.
  name: GetSales Webhooks API
  slug: getsales-io-webhooks-api
- baseURL: https://api2.getsales.io/signals/v1
  baseurl_source: declared
  description: Registry package `mcp.signals/website_session_owners`, served on MCP mount `signals`.
  name: GetSales Website Session Owners API
  slug: getsales-io-website-session-owners-api
- baseURL: https://api2.getsales.io/signals/v1
  baseurl_source: declared
  description: Registry package `mcp.signals/website_sessions`, served on MCP mount `signals`.
  name: GetSales Website Sessions API
  slug: getsales-io-website-sessions-api
- baseURL: https://api2.getsales.io/signals/v1
  baseurl_source: declared
  description: Registry package `mcp.signals/website_sites`, served on MCP mount `workspace.website-tracking`.
  name: GetSales Website Sites API
  slug: getsales-io-website-sites-api
- baseURL: https://api2.getsales.io/signals/v1
  baseurl_source: declared
  description: Registry package `mcp.signals/website_visitors`, served on MCP mount `signals`.
  name: GetSales Website Visitors API
  slug: getsales-io-website-visitors-api
- baseURL: https://api2.getsales.io/id/v1
  baseurl_source: declared
  description: Registry package `mcp.id/whitelabel_clients`, served on MCP mount `workspace.whitelabel`.
  name: GetSales Whitelabel Clients API
  slug: getsales-io-whitelabel-clients-api
- baseURL: https://api2.getsales.io/id/v1
  baseurl_source: declared
  description: Registry package `mcp.id/whitelabels`, served on MCP mount `workspace.whitelabel`.
  name: GetSales Whitelabels API
  slug: getsales-io-whitelabels-api
- baseURL: https://api2.getsales.io/playtables/v1
  baseurl_source: declared
  description: Registry package `mcp.playtables/workflow_attachments`, served on MCP mount `playtables.workflows`.
  name: GetSales Workflow Attachments API
  slug: getsales-io-workflow-attachments-api
- baseURL: https://api2.getsales.io/playtables/v1
  baseurl_source: declared
  description: Registry package `mcp.playtables/workflow_records`, served on MCP mount `playtables.workflow-records`.
  name: GetSales Workflow Records API
  slug: getsales-io-workflow-records-api
- baseURL: https://api2.getsales.io/playtables/v1
  baseurl_source: declared
  description: Registry package `mcp.playtables/workflow_sources`, served on MCP mount `playtables.workflows`.
  name: GetSales Workflow Sources API
  slug: getsales-io-workflow-sources-api
- baseURL: https://api2.getsales.io/playtables/v1
  baseurl_source: declared
  description: Registry package `mcp.playtables/workflow_tasks`, served on MCP mount `playtables.workflow-records`.
  name: GetSales Workflow Tasks API
  slug: getsales-io-workflow-tasks-api
- baseURL: https://api2.getsales.io/playtables/v1
  baseurl_source: declared
  description: Registry package `mcp.playtables/workflow_tests`, served on MCP mount `playtables.workflows`.
  name: GetSales Workflow Tests API
  slug: getsales-io-workflow-tests-api
- baseURL: https://api2.getsales.io/playtables/v1
  baseurl_source: declared
  description: Registry package `mcp.playtables/workflow_versions`, served on MCP mount `playtables.workflows`.
  name: GetSales Workflow Versions API
  slug: getsales-io-workflow-versions-api
- baseURL: https://api2.getsales.io/playtables/v1
  baseurl_source: declared
  description: Registry package `mcp.playtables/workflows`, served on MCP mount `playtables.workflows`.
  name: GetSales Workflows API
  slug: getsales-io-workflows-api
- baseURL: https://api2.getsales.io/id/v1
  baseurl_source: declared
  description: Registry package `mcp.id/workspace_profiles`, served on MCP mount `workspace.team`.
  name: GetSales Workspace Profiles API
  slug: getsales-io-workspace-profiles-api
- baseURL: https://api2.getsales.io/playtables/v1
  baseurl_source: declared
  description: Registry package `mcp.playtables/sender_profiles`, served on MCP mount `sender-profiles`.
  name: GetSales Sender Profiles API
  slug: getsales-io-sender-profiles-api
artifact_total: 135
asyncapis:
- description: ''
  name: Getsales Io Webhook Catalog
  slug: getsales-io-webhook-catalog
common:
- group: other
  href: https://artifacts.apis.io/getsales-io/capabilities/getsales-io-capability-edges.yml
  title: GetSales Business Capability Map
  type: CapabilityMap
  url: capabilities/getsales-io-capability-edges.yml
- group: auth
  href: https://artifacts.apis.io/getsales-io/well-known/getsales-io-help-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/getsales-io-help-security.txt
- group: agent
  href: https://artifacts.apis.io/getsales-io/agentic-access/getsales-io-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/getsales-io-agentic-access.yml
- group: operate
  href: https://artifacts.apis.io/getsales-io/rate-limits/getsales-io-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/getsales-io-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/getsales-io/plans/getsales-io-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/getsales-io-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/getsales-io/rules/getsales-io-rules.yml
  title: ''
  type: Spectral
  url: rules/getsales-io-rules.yml
- group: design
  href: https://artifacts.apis.io/getsales-io/json-ld/getsales-io-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/getsales-io-context.jsonld
- group: design
  href: https://artifacts.apis.io/getsales-io/vocabulary/getsales-io-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/getsales-io-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/getsales-io/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/getsales-io/asyncapi/getsales-io-webhook-catalog.yml
  title: ''
  type: Webhooks
  url: asyncapi/getsales-io-webhook-catalog.yml
- group: design
  href: https://artifacts.apis.io/getsales-io/data-model/getsales-io-data-model.yml
  title: ''
  type: DataModel
  url: data-model/getsales-io-data-model.yml
- group: operate
  href: https://artifacts.apis.io/getsales-io/changelog/getsales-io-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/getsales-io-changelog.yml
- group: design
  href: https://artifacts.apis.io/getsales-io/conventions/getsales-io-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/getsales-io-conventions.yml
- group: design
  href: https://artifacts.apis.io/getsales-io/conventions/getsales-io-conventions.yml
  title: ''
  type: Conventions
  url: conventions/getsales-io-conventions.yml
- group: auth
  title: ''
  type: Security
  url: https://github.com/getsales-io/outreach-mcp/blob/HEAD/SECURITY.md
- group: auth
  href: https://artifacts.apis.io/getsales-io/security/getsales-io-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/getsales-io-vulnerability-disclosure.yml
- group: design
  href: https://artifacts.apis.io/getsales-io/lifecycle/getsales-io-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/getsales-io-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/getsales-io/errors/getsales-io-error-codes.yml
  title: ''
  type: ErrorCatalog
  url: errors/getsales-io-error-codes.yml
- group: design
  href: https://artifacts.apis.io/getsales-io/errors/getsales-io-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/getsales-io-problem-types.yml
- group: design
  href: https://artifacts.apis.io/getsales-io/conformance/getsales-io-conformance.yml
  title: ''
  type: Conformance
  url: conformance/getsales-io-conformance.yml
- group: agent
  href: https://artifacts.apis.io/getsales-io/llms/getsales-io-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/getsales-io-llms.txt
- group: other
  href: https://artifacts.apis.io/getsales-io/a2a/getsales-io-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/getsales-io-a2a.yml
- group: build
  href: https://artifacts.apis.io/getsales-io/mcp/getsales-io-tool-crosswalk.yml
  title: ''
  type: X-ToolCrosswalk
  url: mcp/getsales-io-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/getsales-io/mcp/getsales-io-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/getsales-io-mcp.yml
- group: agent
  href: https://artifacts.apis.io/getsales-io/well-known/getsales-io-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/getsales-io-well-known.yml
- group: other
  href: https://artifacts.apis.io/getsales-io/hosts/getsales-io-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/getsales-io-hosts.yml
- group: build
  href: https://artifacts.apis.io/getsales-io/integrations/getsales-io-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/getsales-io-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/getsales-io/vendors/getsales-io-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/getsales-io-vendors.yml
- group: build
  href: https://artifacts.apis.io/getsales-io/packages/getsales-io-packages.yml
  title: ''
  type: SDKs
  url: packages/getsales-io-packages.yml
- group: build
  href: https://artifacts.apis.io/getsales-io/packages/getsales-io-packages.yml
  title: ''
  type: Packages
  url: packages/getsales-io-packages.yml
- group: auth
  href: https://artifacts.apis.io/getsales-io/authentication/getsales-io-authentication.yml
  title: ''
  type: Authentication
  url: authentication/getsales-io-authentication.yml
- group: auth
  href: https://artifacts.apis.io/getsales-io/security/getsales-io-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/getsales-io-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://getsales.io/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.getsales.io/
- group: docs
  title: ''
  type: APIReference
  url: https://docs.getsales.io/api-reference/overview
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.getsales.io/quickstart
- group: auth
  title: ''
  type: Authentication
  url: https://docs.getsales.io/authentication
- group: operate
  title: ''
  type: Support
  url: https://help.getsales.io/en/
- group: company
  title: ''
  type: Blog
  url: https://getsales.io/blog
- group: operate
  title: ''
  type: ChangeLog
  url: https://docs.getsales.io/changelog
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/getsales-io
- group: commercial
  title: ''
  type: Pricing
  url: https://getsales.io/pricing
- group: start
  title: ''
  type: SignUp
  url: https://app.getsales.io/signup
- group: start
  title: ''
  type: Login
  url: https://app.getsales.io/login
- group: commercial
  title: ''
  type: TermsOfService
  url: https://getsales.io/terms-conditions/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://getsales.io/privacy/
- group: other
  title: ''
  type: DataSubjectRequest
  url: https://getsales.io/privacy/
- group: commercial
  title: ''
  type: GlobalPrivacyControl
  url: https://getsales.io/privacy/
- group: other
  title: ''
  type: DataResidency
  url: https://getsales.io/privacy/
created: '2026-12-25'
description: GetSales is an outbound sales platform that combines B2B people and company data, enrichment tables (Playtables), multichannel LinkedIn and email workflows, a unified team inbox (Unibox) with an AI SDR, and website and social buying signals in one workspace. It publishes a typed REST API split into six services at api2.getsales.io (Playtables, Unibox, Data, Signals, Integrations, ID and Teams), each with a public OpenAPI 3.0.3 contract generated from the same Zod registry as its remotely hosted, OAuth-protected MCP server at mcp2.getsales.io, plus signed webhooks, an llms.txt documentation index and a separate documentation MCP server.
image: https://getsales.io/wp-content/uploads/2026/12/og-image-094d05c6.jpg
json_schemas:
- name: CountDataMarketRequest
  property_count: 1
  slug: getsales-io-count-data-market-request
- name: CreateProviderConnectionResponse
  property_count: 6
  slug: getsales-io-create-provider-connection-response
- name: GetAgentResponse
  property_count: 6
  slug: getsales-io-get-agent-response
- name: GetConversationResponse
  property_count: 6
  slug: getsales-io-get-conversation-response
- name: GetDataSearchResponse
  property_count: 6
  slug: getsales-io-get-data-search-response
- name: GetResourceTransferResponse
  property_count: 6
  slug: getsales-io-get-resource-transfer-response
- name: GetSenderProfileMoveResponse
  property_count: 6
  slug: getsales-io-get-sender-profile-move-response
- name: GetWebsiteSiteResponse
  property_count: 6
  slug: getsales-io-get-website-site-response
- name: GetWorkflowResponse
  property_count: 6
  slug: getsales-io-get-workflow-response
- name: GetWorkflowVersionResponse
  property_count: 6
  slug: getsales-io-get-workflow-version-response
- name: HandOverConversationResponse
  property_count: 6
  slug: getsales-io-hand-over-conversation-response
- name: LinkConversationPersonResponse
  property_count: 6
  slug: getsales-io-link-conversation-person-response
- name: MoveSenderProfileMailboxResponse
  property_count: 6
  slug: getsales-io-move-sender-profile-mailbox-response
- name: MoveSenderProfileToWorkspaceResponse
  property_count: 6
  slug: getsales-io-move-sender-profile-to-workspace-response
- name: PublishWorkflowResponse
  property_count: 6
  slug: getsales-io-publish-workflow-response
- name: ReadProviderConnectionCrmMetadataResponse
  property_count: 6
  slug: getsales-io-read-provider-connection-crm-metadata-response
- name: RotateWebsiteSiteKeyResponse
  property_count: 6
  slug: getsales-io-rotate-website-site-key-response
- name: SearchActivityObjectsResponse
  property_count: 8
  slug: getsales-io-search-activity-objects-response
- name: SearchConversationsResponse
  property_count: 8
  slug: getsales-io-search-conversations-response
- name: SearchDataCompaniesRequest
  property_count: 5
  slug: getsales-io-search-data-companies-request
- name: SearchDataPeopleRequest
  property_count: 6
  slug: getsales-io-search-data-people-request
- name: SearchDataSearchesResponse
  property_count: 8
  slug: getsales-io-search-data-searches-response
- name: SearchProviderConnectionsResponse
  property_count: 8
  slug: getsales-io-search-provider-connections-response
- name: SearchResourceTransfersResponse
  property_count: 8
  slug: getsales-io-search-resource-transfers-response
- name: SearchSenderProfileMovesResponse
  property_count: 8
  slug: getsales-io-search-sender-profile-moves-response
- name: SearchWebsiteSessionOwnersRequest
  property_count: 6
  slug: getsales-io-search-website-session-owners-request
- name: SearchWebsiteSessionOwnersResponse
  property_count: 8
  slug: getsales-io-search-website-session-owners-response
- name: SearchWebsiteSitesResponse
  property_count: 8
  slug: getsales-io-search-website-sites-response
- name: SearchWhitelabelsResponse
  property_count: 8
  slug: getsales-io-search-whitelabels-response
- name: SearchWorkflowVersionsResponse
  property_count: 8
  slug: getsales-io-search-workflow-versions-response
- name: SearchWorkflowsResponse
  property_count: 8
  slug: getsales-io-search-workflows-response
- name: TestProviderConnectionResponse
  property_count: 6
  slug: getsales-io-test-provider-connection-response
- name: UpdateDataSearchResponse
  property_count: 7
  slug: getsales-io-update-data-search-response
- name: UpdateProviderConnectionRequest
  property_count: 5
  slug: getsales-io-update-provider-connection-request
- name: UpdateProviderConnectionResponse
  property_count: 7
  slug: getsales-io-update-provider-connection-response
- name: VerifyWebsiteSiteResponse
  property_count: 6
  slug: getsales-io-verify-website-site-response
jsonld:
- class_count: 120
  name: Getsales Io Context
  property_count: 84
  slug: getsales-io-context
layout: provider
mcp_servers:
- description: Remote MCP server at mcp2.getsales.io requiring OAuth; 4 tools listed.
  name: GetSales MCP server
  slug: io-getsales-outreach-mcp
modified: '2026-12-25'
name: GetSales
nav: Providers
network: true
overview: 'GetSales publishes 6 API contracts, indexed on the [APIs.io](https://apis.io/) network as 85 APIs, including Activities API, Activity Objects API, Agent Answers API, and 82 more. Tagged areas include Sales Engagement, Outreach, LinkedIn Automation, Cold Email, and Lead Generation.


  The GetSales catalog on APIs.io includes 1 event-driven AsyncAPI specification, 1 JSON-LD context, and 1 Spectral governance ruleset.


  GetSales'' developer surface includes changelog, authentication, documentation, API reference, getting-started guide, support, engineering blog, and 42 more developer resources.'
plans:
- name: GetSales Plans Pricing
  plan_count: 3
  slug: getsales-io-plans-pricing
random_paper: 37
rate_limits:
- limit_count: 3
  name: GetSales Rate Limits
  slug: getsales-io-rate-limits
rules:
- authorship: generated
  effective_rule_count: 114
  extends:
  - spectral:oas
  name: GetSales API Rules
  rule_count: 73
  severity_counts:
    error: 64
    hint: 0
    info: 2
    warn: 7
  slug: getsales-io-rules
score:
  band: exemplar
  composite: 69.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 4.03
      facet: regulatory
      mean: 15.1
      score: 42.0
      weight: 0.15
    - against: peer mean
      contribution: 3.18
      facet: upsert
      mean: 7.06
      score: 38.9
      weight: 0.1
    base: 62.65
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 69.87
  coverage:
    artifact_dirs: 29
    catalog_earned: 89.8
    catalog_earned_first_party: 24.0
    catalog_gap: 25.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 61.7
    contract_governance: 22.0
    contract_quality: 77.1
    developer_ergonomics: 55.2
    discoverability: 90.0
    operational_transparency: 64.3
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 69.9
      total: 83
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 42.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: true
    score: 38.9
security:
- kind: authentication
  name: GetSales Authentication
  slug: getsales-io-authentication
  summary_line: apiKey/http · 2 schemes
- kind: domain-security
  name: GetSales Domain Security
  slug: getsales-io-domain-security
  summary_line: TLSv1.3 · DNSSEC · DMARC
- kind: vulnerability-disclosure
  name: GetSales Vulnerability Disclosure
  slug: getsales-io-vulnerability-disclosure
  summary_line: contact published
skill_count: 4
skills:
- name: getsales-io-build-and-enrich-table
  slug: getsales-io-build-and-enrich-table
  url: https://artifacts.apis.io/getsales-io/skills/getsales-io-build-and-enrich-table.md
- name: getsales-io-launch-outreach-workflow
  slug: getsales-io-launch-outreach-workflow
  url: https://artifacts.apis.io/getsales-io/skills/getsales-io-launch-outreach-workflow.md
- name: getsales-io-receive-webhooks
  slug: getsales-io-receive-webhooks
  url: https://artifacts.apis.io/getsales-io/skills/getsales-io-receive-webhooks.md
- name: getsales-io-work-the-inbox
  slug: getsales-io-work-the-inbox
  url: https://artifacts.apis.io/getsales-io/skills/getsales-io-work-the-inbox.md
slug: getsales-io
tags:
- Sales Engagement
- Outreach
- LinkedIn Automation
- Cold Email
- Lead Generation
- B2B Data
- Data Enrichment
- AI SDR
- MCP
- Webhook
website: https://getsales.io/
---
