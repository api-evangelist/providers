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
  - scopes
  - rate-limits
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-native
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: served
    cli: half
    consent_identity: signal
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: true
    dynamic_client_registration: true
    error_semantics: verified
    event_surface_described: verified
    idempotency: verified
    markdown_negotiation: true
    mcp_registry_listing: hosted
    mcp_server: documented
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: paginated
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: verified
    ratelimit_headers_declared: na
    reversibility_documented: verified
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 71.6
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 950
  human_in_the_loop: 48
  name: Bondren Agentic Access
  operation_count: 1619
  slug: bondren-ai-agentic-access
  summary_line: 1619 operations · 950 acting · 48 human-in-the-loop
api_count: 1
apis:
- description: Hosted Streamable HTTP Model Context Protocol server that lets an AI client such as Claude, ChatGPT or Codex read and take scoped actions on customer-success data for the signed-in member, using OAuth
  name: Bondren Product MCP Server
  slug: bondren-product-mcp-server
- description: Public, read-only, unauthenticated MCP server over Streamable HTTP that gives agents search_docs and get_doc access to published Bondren guides and API references, with a source link for each answer.
  name: Bondren Documentation MCP
  slug: bondren-documentation-mcp
- baseURL: https://app.bondren.ai/api/v1
  baseurl_source: declared
  description: The Account Plan publication API from Bondren, for account plan publication.
  name: Bondren Account Plan publication API
  slug: bondren-ai-account-plan-publication-api
- baseURL: https://app.bondren.ai/api/v1
  baseurl_source: declared
  description: The Account Plans API from Bondren, for account plans.
  name: Bondren Account Plans API
  slug: bondren-ai-account-plans-api
- baseURL: https://app.bondren.ai/api/v1
  baseurl_source: declared
  description: The Account reviews API from Bondren, for account reviews.
  name: Bondren Account reviews API
  slug: bondren-ai-account-reviews-api
- baseURL: https://app.bondren.ai/api/v1
  baseurl_source: declared
  description: The Account roles API from Bondren, for account roles.
  name: Bondren Account roles API
  slug: bondren-ai-account-roles-api
- baseURL: https://app.bondren.ai/api/v1
  baseurl_source: declared
  description: The Account Teams API from Bondren, for account teams.
  name: Bondren Account Teams API
  slug: bondren-ai-account-teams-api
- baseURL: https://app.bondren.ai/api/v1
  baseurl_source: declared
  description: The AI Approvals API from Bondren, for ai approvals.
  name: Bondren AI Approvals API
  slug: bondren-ai-ai-approvals-api
- baseURL: https://app.bondren.ai/api/v1
  baseurl_source: declared
  description: The AI model policies API from Bondren, for ai model policies.
  name: Bondren AI model policies API
  slug: bondren-ai-ai-model-policies-api
- baseURL: https://app.bondren.ai/api/v1
  baseurl_source: declared
  description: The AI provider connections API from Bondren, for ai provider connections.
  name: Bondren AI provider connections API
  slug: bondren-ai-ai-provider-connections-api
- baseURL: https://app.bondren.ai/api/v1
  baseurl_source: declared
  description: The AI usage API from Bondren, for ai usage.
  name: Bondren AI usage API
  slug: bondren-ai-ai-usage-api
- baseURL: https://app.bondren.ai/api/v1
  baseurl_source: declared
  description: The App External Access API from Bondren, for app external access.
  name: Bondren App External Access API
  slug: bondren-ai-app-external-access-api
- baseURL: https://app.bondren.ai/api/v1
  baseurl_source: declared
  description: The Apps API from Bondren, for apps.
  name: Bondren Apps API
  slug: bondren-ai-apps-api
- baseURL: https://app.bondren.ai/api/v1
  baseurl_source: declared
  description: The Artifacts API from Bondren, for artifacts.
  name: Bondren Artifacts API
  slug: bondren-ai-artifacts-api
- baseURL: https://app.bondren.ai/api/v1
  baseurl_source: declared
  description: The Assertions API from Bondren, for assertions.
  name: Bondren Assertions API
  slug: bondren-ai-assertions-api
- baseURL: https://app.bondren.ai/api/v1
  baseurl_source: declared
  description: The Assist API from Bondren, for assist.
  name: Bondren Assist API
  slug: bondren-ai-assist-api
- baseURL: https://app.bondren.ai/api/v1
  baseurl_source: declared
  description: The Attachments API from Bondren, for attachments.
  name: Bondren Attachments API
  slug: bondren-ai-attachments-api
- baseURL: https://app.bondren.ai/api/v1
  baseurl_source: declared
  description: The Audit log API from Bondren, for audit log.
  name: Bondren Audit log API
  slug: bondren-ai-audit-log-api
- baseURL: https://app.bondren.ai/api/v1
  baseurl_source: declared
  description: The Billing API from Bondren, for billing.
  name: Bondren Billing API
  slug: bondren-ai-billing-api
- baseURL: https://app.bondren.ai/api/v1
  baseurl_source: declared
  description: The Calendar API from Bondren, for calendar.
  name: Bondren Calendar API
  slug: bondren-ai-calendar-api
- baseURL: https://app.bondren.ai/api/v1
  baseurl_source: declared
  description: The Catalog API from Bondren, for catalog.
  name: Bondren Catalog API
  slug: bondren-ai-catalog-api
- baseURL: https://app.bondren.ai/api/v1
  baseurl_source: declared
  description: The Companies API from Bondren, for companies.
  name: Bondren Companies API
  slug: bondren-ai-companies-api
- baseURL: https://app.bondren.ai/api/v1
  baseurl_source: declared
  description: The Company health settings API from Bondren, for company health settings.
  name: Bondren Company health settings API
  slug: bondren-ai-company-health-settings-api
- baseURL: https://app.bondren.ai/api/v1
  baseurl_source: declared
  description: The Computed Fields API from Bondren, for computed fields.
  name: Bondren Computed Fields API
  slug: bondren-ai-computed-fields-api
- baseURL: https://app.bondren.ai/api/v1
  baseurl_source: declared
  description: The Conducted Setup API from Bondren, for conducted setup.
  name: Bondren Conducted Setup API
  slug: bondren-ai-conducted-setup-api
- baseURL: https://app.bondren.ai/api/v1
  baseurl_source: declared
  description: The Contacts API from Bondren, for contacts.
  name: Bondren Contacts API
  slug: bondren-ai-contacts-api
- baseURL: https://app.bondren.ai/api/v1
  baseurl_source: declared
  description: The Contracts API from Bondren, for contracts.
  name: Bondren Contracts API
  slug: bondren-ai-contracts-api
- baseURL: https://app.bondren.ai/api/v1
  baseurl_source: declared
  description: The Coverage API from Bondren, for coverage.
  name: Bondren Coverage API
  slug: bondren-ai-coverage-api
- baseURL: https://app.bondren.ai/api/v1
  baseurl_source: declared
  description: The Custom Fields API from Bondren, for custom fields.
  name: Bondren Custom Fields API
  slug: bondren-ai-custom-fields-api
- baseURL: https://app.bondren.ai/api/v1
  baseurl_source: declared
  description: The Custom Records API from Bondren, for custom records.
  name: Bondren Custom Records API
  slug: bondren-ai-custom-records-api
- baseURL: https://app.bondren.ai/api/v1
  baseurl_source: declared
  description: The Customer email API from Bondren, for customer email.
  name: Bondren Customer email API
  slug: bondren-ai-customer-email-api
- baseURL: https://app.bondren.ai/api/v1
  baseurl_source: declared
  description: The Customer Identity API from Bondren, for customer identity.
  name: Bondren Customer Identity API
  slug: bondren-ai-customer-identity-api
- baseURL: https://app.bondren.ai/api/v1
  baseurl_source: declared
  description: The Customer workspaces API from Bondren, for customer workspaces.
  name: Bondren Customer workspaces API
  slug: bondren-ai-customer-workspaces-api
- baseURL: https://app.bondren.ai/api/v1
  baseurl_source: declared
  description: The Dashboards API from Bondren, for dashboards.
  name: Bondren Dashboards API
  slug: bondren-ai-dashboards-api
- baseURL: https://app.bondren.ai/api/v1
  baseurl_source: declared
  description: The Entity Links API from Bondren, for entity links.
  name: Bondren Entity Links API
  slug: bondren-ai-entity-links-api
- baseURL: https://app.bondren.ai/api/v1
  baseurl_source: declared
  description: The Environments API from Bondren, for environments.
  name: Bondren Environments API
  slug: bondren-ai-environments-api
- baseURL: https://app.bondren.ai/api/v1
  baseurl_source: declared
  description: The Escalations API from Bondren, for escalations.
  name: Bondren Escalations API
  slug: bondren-ai-escalations-api
- baseURL: https://app.bondren.ai/api/v1
  baseurl_source: declared
  description: The Evaluations API from Bondren, for evaluations.
  name: Bondren Evaluations API
  slug: bondren-ai-evaluations-api
- baseURL: https://app.bondren.ai/api/v1
  baseurl_source: declared
  description: The Export Jobs API from Bondren, for export jobs.
  name: Bondren Export Jobs API
  slug: bondren-ai-export-jobs-api
- baseURL: https://app.bondren.ai/api/v1
  baseurl_source: declared
  description: The External Agents API from Bondren, for external agents.
  name: Bondren External Agents API
  slug: bondren-ai-external-agents-api
- baseURL: https://app.bondren.ai/api/v1
  baseurl_source: declared
  description: The Fiscal calendar API from Bondren, for fiscal calendar.
  name: Bondren Fiscal calendar API
  slug: bondren-ai-fiscal-calendar-api
- baseURL: https://app.bondren.ai/api/v1
  baseurl_source: declared
  description: The Governance API from Bondren, for governance.
  name: Bondren Governance API
  slug: bondren-ai-governance-api
- baseURL: https://app.bondren.ai/api/v1
  baseurl_source: declared
  description: The Hiring signals API from Bondren, for hiring signals.
  name: Bondren Hiring signals API
  slug: bondren-ai-hiring-signals-api
- baseURL: https://app.bondren.ai/api/v1
  baseurl_source: declared
  description: The Home API from Bondren, for home.
  name: Bondren Home API
  slug: bondren-ai-home-api
- baseURL: https://app.bondren.ai/api/v1
  baseurl_source: declared
  description: The Import/Export API from Bondren, for import/export.
  name: Bondren Import/Export API
  slug: bondren-ai-import-export-api
- baseURL: https://app.bondren.ai/api/v1
  baseurl_source: declared
  description: The Integrations API from Bondren, for integrations.
  name: Bondren Integrations API
  slug: bondren-ai-integrations-api
- baseURL: https://app.bondren.ai/api/v1
  baseurl_source: declared
  description: The Interactions API from Bondren, for interactions.
  name: Bondren Interactions API
  slug: bondren-ai-interactions-api
- baseURL: https://app.bondren.ai/api/v1
  baseurl_source: declared
  description: The Investigation claims API from Bondren, for investigation claims.
  name: Bondren Investigation claims API
  slug: bondren-ai-investigation-claims-api
- baseURL: https://app.bondren.ai/api/v1
  baseurl_source: declared
  description: The Investigation evidence API from Bondren, for investigation evidence.
  name: Bondren Investigation evidence API
  slug: bondren-ai-investigation-evidence-api
- baseURL: https://app.bondren.ai/api/v1
  baseurl_source: declared
  description: The Investigation execution API from Bondren, for investigation execution.
  name: Bondren Investigation execution API
  slug: bondren-ai-investigation-execution-api
- baseURL: https://app.bondren.ai/api/v1
  baseurl_source: declared
  description: The Investigation outcomes API from Bondren, for investigation outcomes.
  name: Bondren Investigation outcomes API
  slug: bondren-ai-investigation-outcomes-api
- baseURL: https://app.bondren.ai/api/v1
  baseurl_source: declared
  description: The Investigation tasks API from Bondren, for investigation tasks.
  name: Bondren Investigation tasks API
  slug: bondren-ai-investigation-tasks-api
- baseURL: https://app.bondren.ai/api/v1
  baseurl_source: declared
  description: The Investigation visibility API from Bondren, for investigation visibility.
  name: Bondren Investigation visibility API
  slug: bondren-ai-investigation-visibility-api
- baseURL: https://app.bondren.ai/api/v1
  baseurl_source: declared
  description: The Investigations API from Bondren, for investigations.
  name: Bondren Investigations API
  slug: bondren-ai-investigations-api
- baseURL: https://app.bondren.ai/api/v1
  baseurl_source: declared
  description: The Issue conversations API from Bondren, for issue conversations.
  name: Bondren Issue conversations API
  slug: bondren-ai-issue-conversations-api
- baseURL: https://app.bondren.ai/api/v1
  baseurl_source: declared
  description: The Issue external links API from Bondren, for issue external links.
  name: Bondren Issue external links API
  slug: bondren-ai-issue-external-links-api
- baseURL: https://app.bondren.ai/api/v1
  baseurl_source: declared
  description: The Issue followers API from Bondren, for issue followers.
  name: Bondren Issue followers API
  slug: bondren-ai-issue-followers-api
- baseURL: https://app.bondren.ai/api/v1
  baseurl_source: declared
  description: The Issues API from Bondren, for issues.
  name: Bondren Issues API
  slug: bondren-ai-issues-api
- baseURL: https://app.bondren.ai/api/v1
  baseurl_source: declared
  description: The Knowledge API from Bondren, for knowledge.
  name: Bondren Knowledge API
  slug: bondren-ai-knowledge-api
- baseURL: https://app.bondren.ai/api/v1
  baseurl_source: declared
  description: The Knowledge distribution API from Bondren, for knowledge distribution.
  name: Bondren Knowledge distribution API
  slug: bondren-ai-knowledge-distribution-api
- baseURL: https://app.bondren.ai/api/v1
  baseurl_source: declared
  description: The Knowledge portal identity API from Bondren, for knowledge portal identity.
  name: Bondren Knowledge portal identity API
  slug: bondren-ai-knowledge-portal-identity-api
- baseURL: https://app.bondren.ai/api/v1
  baseurl_source: declared
  description: The Macros API from Bondren, for macros.
  name: Bondren Macros API
  slug: bondren-ai-macros-api
- baseURL: https://app.bondren.ai/api/v1
  baseurl_source: declared
  description: The MCP service accounts API from Bondren, for mcp service accounts.
  name: Bondren MCP service accounts API
  slug: bondren-ai-mcp-service-accounts-api
- baseURL: https://app.bondren.ai/api/v1
  baseurl_source: declared
  description: The Members API from Bondren, for members.
  name: Bondren Members API
  slug: bondren-ai-members-api
- baseURL: https://app.bondren.ai/api/v1
  baseurl_source: declared
  description: The My Work API from Bondren, for my work.
  name: Bondren My Work API
  slug: bondren-ai-my-work-api
- baseURL: https://app.bondren.ai/api/v1
  baseurl_source: declared
  description: The Notes API from Bondren, for notes.
  name: Bondren Notes API
  slug: bondren-ai-notes-api
- baseURL: https://app.bondren.ai/api/v1
  baseurl_source: declared
  description: The Notifications API from Bondren, for notifications.
  name: Bondren Notifications API
  slug: bondren-ai-notifications-api
- baseURL: https://app.bondren.ai/api/v1
  baseurl_source: declared
  description: The OAuth approval requests API from Bondren, for oauth approval requests.
  name: Bondren OAuth approval requests API
  slug: bondren-ai-oauth-approval-requests-api
- baseURL: https://app.bondren.ai/api/v1
  baseurl_source: declared
  description: The OAuth clients API from Bondren, for oauth clients.
  name: Bondren OAuth clients API
  slug: bondren-ai-oauth-clients-api
- baseURL: https://app.bondren.ai/api/v1
  baseurl_source: declared
  description: The OAuth consent API from Bondren, for oauth consent.
  name: Bondren OAuth consent API
  slug: bondren-ai-oauth-consent-api
- baseURL: https://app.bondren.ai/api/v1
  baseurl_source: declared
  description: The OAuth consent policy API from Bondren, for oauth consent policy.
  name: Bondren OAuth consent policy API
  slug: bondren-ai-oauth-consent-policy-api
- baseURL: https://app.bondren.ai/api/v1
  baseurl_source: declared
  description: The OAuth grants API from Bondren, for oauth grants.
  name: Bondren OAuth grants API
  slug: bondren-ai-oauth-grants-api
- baseURL: https://app.bondren.ai/api/v1
  baseurl_source: declared
  description: The OAuth scope bundles API from Bondren, for oauth scope bundles.
  name: Bondren OAuth scope bundles API
  slug: bondren-ai-oauth-scope-bundles-api
- baseURL: https://app.bondren.ai/api/v1
  baseurl_source: declared
  description: The Operator Loop API from Bondren, for operator loop.
  name: Bondren Operator Loop API
  slug: bondren-ai-operator-loop-api
- baseURL: https://app.bondren.ai/api/v1
  baseurl_source: declared
  description: The Opportunities API from Bondren, for opportunities.
  name: Bondren Opportunities API
  slug: bondren-ai-opportunities-api
- baseURL: https://app.bondren.ai/api/v1
  baseurl_source: declared
  description: The Portal API from Bondren, for portal.
  name: Bondren Portal API
  slug: bondren-ai-portal-api
- baseURL: https://app.bondren.ai/api/v1
  baseurl_source: declared
  description: The Portal identity API from Bondren, for portal identity.
  name: Bondren Portal identity API
  slug: bondren-ai-portal-identity-api
- baseURL: https://app.bondren.ai/api/v1
  baseurl_source: declared
  description: The Portal identity providers API from Bondren, for portal identity providers.
  name: Bondren Portal identity providers API
  slug: bondren-ai-portal-identity-providers-api
- baseURL: https://app.bondren.ai/api/v1
  baseurl_source: declared
  description: The Portal identity recovery API from Bondren, for portal identity recovery.
  name: Bondren Portal identity recovery API
  slug: bondren-ai-portal-identity-recovery-api
- baseURL: https://app.bondren.ai/api/v1
  baseurl_source: declared
  description: The Portal MCP API from Bondren, for portal mcp.
  name: Bondren Portal MCP API
  slug: bondren-ai-portal-mcp-api
- baseURL: https://app.bondren.ai/api/v1
  baseurl_source: declared
  description: The Portal OIDC API from Bondren, for portal oidc.
  name: Bondren Portal OIDC API
  slug: bondren-ai-portal-oidc-api
- baseURL: https://app.bondren.ai/api/v1
  baseurl_source: declared
  description: The Portfolio API from Bondren, for portfolio.
  name: Bondren Portfolio API
  slug: bondren-ai-portfolio-api
- baseURL: https://app.bondren.ai/api/v1
  baseurl_source: declared
  description: The Privacy API from Bondren, for privacy.
  name: Bondren Privacy API
  slug: bondren-ai-privacy-api
- baseURL: https://app.bondren.ai/api/v1
  baseurl_source: declared
  description: The Proactive issues API from Bondren, for proactive issues.
  name: Bondren Proactive issues API
  slug: bondren-ai-proactive-issues-api
- baseURL: https://app.bondren.ai/api/v1
  baseurl_source: declared
  description: The Product Releases API from Bondren, for product releases.
  name: Bondren Product Releases API
  slug: bondren-ai-product-releases-api
- baseURL: https://app.bondren.ai/api/v1
  baseurl_source: declared
  description: The Products API from Bondren, for products.
  name: Bondren Products API
  slug: bondren-ai-products-api
- baseURL: https://app.bondren.ai/api/v1
  baseurl_source: declared
  description: The Proofs of Concept API from Bondren, for proofs of concept.
  name: Bondren Proofs of Concept API
  slug: bondren-ai-proofs-of-concept-api
- baseURL: https://app.bondren.ai/api/v1
  baseurl_source: declared
  description: The Record Links API from Bondren, for record links.
  name: Bondren Record Links API
  slug: bondren-ai-record-links-api
- baseURL: https://app.bondren.ai/api/v1
  baseurl_source: declared
  description: The Reliability API from Bondren, for reliability.
  name: Bondren Reliability API
  slug: bondren-ai-reliability-api
- baseURL: https://app.bondren.ai/api/v1
  baseurl_source: declared
  description: The Renewals API from Bondren, for renewals.
  name: Bondren Renewals API
  slug: bondren-ai-renewals-api
- baseURL: https://app.bondren.ai/api/v1
  baseurl_source: declared
  description: The Reproduction runs API from Bondren, for reproduction runs.
  name: Bondren Reproduction runs API
  slug: bondren-ai-reproduction-runs-api
- baseURL: https://app.bondren.ai/api/v1
  baseurl_source: declared
  description: The Reproduction setup API from Bondren, for reproduction setup.
  name: Bondren Reproduction setup API
  slug: bondren-ai-reproduction-setup-api
- baseURL: https://app.bondren.ai/api/v1
  baseurl_source: declared
  description: The Roles API from Bondren, for roles.
  name: Bondren Roles API
  slug: bondren-ai-roles-api
- baseURL: https://app.bondren.ai/api/v1
  baseurl_source: declared
  description: The Saved Views API from Bondren, for saved views.
  name: Bondren Saved Views API
  slug: bondren-ai-saved-views-api
- baseURL: https://app.bondren.ai/api/v1
  baseurl_source: declared
  description: The Scheduled issue messages API from Bondren, for scheduled issue messages.
  name: Bondren Scheduled issue messages API
  slug: bondren-ai-scheduled-issue-messages-api
- baseURL: https://app.bondren.ai/api/v1
  baseurl_source: declared
  description: The SCIM administration API from Bondren, for scim administration.
  name: Bondren SCIM administration API
  slug: bondren-ai-scim-administration-api
- baseURL: https://app.bondren.ai/api/v1
  baseurl_source: declared
  description: The Search API from Bondren, for search.
  name: Bondren Search API
  slug: bondren-ai-search-api
- baseURL: https://app.bondren.ai/api/v1
  baseurl_source: declared
  description: The Shared Updates API from Bondren, for shared updates.
  name: Bondren Shared Updates API
  slug: bondren-ai-shared-updates-api
- baseURL: https://app.bondren.ai/api/v1
  baseurl_source: declared
  description: The Signal Rules API from Bondren, for signal rules.
  name: Bondren Signal Rules API
  slug: bondren-ai-signal-rules-api
- baseURL: https://app.bondren.ai/api/v1
  baseurl_source: declared
  description: The Slack Broadcasts API from Bondren, for slack broadcasts.
  name: Bondren Slack Broadcasts API
  slug: bondren-ai-slack-broadcasts-api
- baseURL: https://app.bondren.ai/api/v1
  baseurl_source: declared
  description: The Sourcing Policies API from Bondren, for sourcing policies.
  name: Bondren Sourcing Policies API
  slug: bondren-ai-sourcing-policies-api
- baseURL: https://app.bondren.ai/api/v1
  baseurl_source: declared
  description: The Support analytics API from Bondren, for support analytics.
  name: Bondren Support analytics API
  slug: bondren-ai-support-analytics-api
- baseURL: https://app.bondren.ai/api/v1
  baseurl_source: declared
  description: The Support assignment API from Bondren, for support assignment.
  name: Bondren Support assignment API
  slug: bondren-ai-support-assignment-api
- baseURL: https://app.bondren.ai/api/v1
  baseurl_source: declared
  description: The Support channels API from Bondren, for support channels.
  name: Bondren Support channels API
  slug: bondren-ai-support-channels-api
- baseURL: https://app.bondren.ai/api/v1
  baseurl_source: declared
  description: The support-forms API from Bondren, for support-forms.
  name: Bondren Support Forms API
  slug: bondren-ai-support-forms-api
- baseURL: https://app.bondren.ai/api/v1
  baseurl_source: declared
  description: The Support profiles API from Bondren, for support profiles.
  name: Bondren Support profiles API
  slug: bondren-ai-support-profiles-api
- baseURL: https://app.bondren.ai/api/v1
  baseurl_source: declared
  description: The Support queues API from Bondren, for support queues.
  name: Bondren Support queues API
  slug: bondren-ai-support-queues-api
- baseURL: https://app.bondren.ai/api/v1
  baseurl_source: declared
  description: The Support service levels API from Bondren, for support service levels.
  name: Bondren Support service levels API
  slug: bondren-ai-support-service-levels-api
- baseURL: https://app.bondren.ai/api/v1
  baseurl_source: declared
  description: The Support templates API from Bondren, for support templates.
  name: Bondren Support templates API
  slug: bondren-ai-support-templates-api
- baseURL: https://app.bondren.ai/api/v1
  baseurl_source: declared
  description: The Support voice API from Bondren, for support voice.
  name: Bondren Support voice API
  slug: bondren-ai-support-voice-api
- baseURL: https://app.bondren.ai/api/v1
  baseurl_source: declared
  description: The Surveys API from Bondren, for surveys.
  name: Bondren Surveys API
  slug: bondren-ai-surveys-api
- baseURL: https://app.bondren.ai/api/v1
  baseurl_source: declared
  description: The Table Preferences API from Bondren, for table preferences.
  name: Bondren Table Preferences API
  slug: bondren-ai-table-preferences-api
- baseURL: https://app.bondren.ai/api/v1
  baseurl_source: declared
  description: The Tasks API from Bondren, for tasks.
  name: Bondren Tasks API
  slug: bondren-ai-tasks-api
- baseURL: https://app.bondren.ai/api/v1
  baseurl_source: declared
  description: The Teams API from Bondren, for teams.
  name: Bondren Teams API
  slug: bondren-ai-teams-api
- baseURL: https://app.bondren.ai/api/v1
  baseurl_source: declared
  description: The Voice and style API from Bondren, for voice and style.
  name: Bondren Voice and style API
  slug: bondren-ai-voice-and-style-api
- baseURL: https://app.bondren.ai/api/v1
  baseurl_source: declared
  description: The Workflows API from Bondren, for workflows.
  name: Bondren Workflows API
  slug: bondren-ai-workflows-api
- baseURL: https://app.bondren.ai/api/v1
  baseurl_source: declared
  description: The Workforce SSO API from Bondren, for workforce sso.
  name: Bondren Workforce SSO API
  slug: bondren-ai-workforce-sso-api
- baseURL: https://app.bondren.ai/api/v1
  baseurl_source: declared
  description: The Workspace Agents API from Bondren, for workspace agents.
  name: Bondren Workspace Agents API
  slug: bondren-ai-workspace-agents-api
- baseURL: https://app.bondren.ai/api/v1
  baseurl_source: declared
  description: The Workspace API from Bondren, for workspace.
  name: Bondren Workspace API
  slug: bondren-ai-workspace-api
- baseURL: https://mcp.bondren.ai/mcp
  baseurl_source: declared
  description: The Rate Limits API from Bondren, for rate limits.
  name: Bondren Rate Limits API
  slug: bondren-ai-rate-limits-api
artifact_total: 140
asyncapis:
- description: ''
  name: Bondren Ai Webhooks Docs
  slug: bondren-ai-webhooks-docs
common:
- group: other
  href: https://artifacts.apis.io/bondren-ai/capabilities/bondren-ai-capability-edges.yml
  title: Bondren Business Capability Map
  type: CapabilityMap
  url: capabilities/bondren-ai-capability-edges.yml
- group: company
  title: ''
  type: Newsroom
  url: https://bondren.ai/media/bondren-overview.mp4
- group: start
  title: ''
  type: DeveloperPortal
  url: https://docs.bondren.ai`
- group: agent
  href: https://artifacts.apis.io/bondren-ai/agentic-access/bondren-ai-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/bondren-ai-agentic-access.yml
- group: operate
  href: https://artifacts.apis.io/bondren-ai/rate-limits/bondren-ai-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/bondren-ai-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/bondren-ai/plans/bondren-ai-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/bondren-ai-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/bondren-ai/rules/bondren-ai-rules.yml
  title: ''
  type: Spectral
  url: rules/bondren-ai-rules.yml
- group: design
  href: https://artifacts.apis.io/bondren-ai/json-ld/bondren-ai-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/bondren-ai-context.jsonld
- group: design
  href: https://artifacts.apis.io/bondren-ai/vocabulary/bondren-ai-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/bondren-ai-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/bondren-ai/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/bondren-ai/asyncapi/bondren-ai-webhooks-docs.yml
  title: ''
  type: Webhooks
  url: asyncapi/bondren-ai-webhooks-docs.yml
- group: design
  href: https://artifacts.apis.io/bondren-ai/data-model/bondren-ai-data-model.yml
  title: ''
  type: DataModel
  url: data-model/bondren-ai-data-model.yml
- group: build
  href: https://artifacts.apis.io/bondren-ai/cli/bondren-ai-cli.yml
  title: ''
  type: CLI
  url: cli/bondren-ai-cli.yml
- group: operate
  href: https://artifacts.apis.io/bondren-ai/changelog/bondren-ai-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/bondren-ai-changelog.yml
- group: design
  href: https://artifacts.apis.io/bondren-ai/conventions/bondren-ai-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/bondren-ai-conventions.yml
- group: design
  href: https://artifacts.apis.io/bondren-ai/conventions/bondren-ai-conventions.yml
  title: ''
  type: Conventions
  url: conventions/bondren-ai-conventions.yml
- group: auth
  title: ''
  type: Security
  url: https://docs.bondren.ai/trust/support-security-and-service-notices/
- group: auth
  href: https://artifacts.apis.io/bondren-ai/security/bondren-ai-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/bondren-ai-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/bondren-ai/scopes/bondren-ai-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/bondren-ai-scopes.yml
- group: operate
  title: ''
  type: Deprecation
  url: https://docs.bondren.ai/reference/deprecations/
- group: design
  href: https://artifacts.apis.io/bondren-ai/lifecycle/bondren-ai-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/bondren-ai-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/bondren-ai/errors/bondren-ai-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/bondren-ai-problem-types.yml
- group: design
  href: https://artifacts.apis.io/bondren-ai/conformance/bondren-ai-conformance.yml
  title: ''
  type: Conformance
  url: conformance/bondren-ai-conformance.yml
- group: agent
  href: https://artifacts.apis.io/bondren-ai/llms/bondren-ai-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/bondren-ai-llms.txt
- group: build
  href: https://artifacts.apis.io/bondren-ai/mcp/bondren-ai-tool-crosswalk.yml
  title: ''
  type: X-ToolCrosswalk
  url: mcp/bondren-ai-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/bondren-ai/mcp/bondren-ai-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/bondren-ai-mcp.yml
- group: agent
  href: https://artifacts.apis.io/bondren-ai/well-known/bondren-ai-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/bondren-ai-well-known.yml
- group: other
  href: https://artifacts.apis.io/bondren-ai/hosts/bondren-ai-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/bondren-ai-hosts.yml
- group: build
  href: https://artifacts.apis.io/bondren-ai/integrations/bondren-ai-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/bondren-ai-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/bondren-ai/vendors/bondren-ai-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/bondren-ai-vendors.yml
- group: build
  href: https://artifacts.apis.io/bondren-ai/packages/bondren-ai-packages.yml
  title: ''
  type: SDKs
  url: packages/bondren-ai-packages.yml
- group: build
  href: https://artifacts.apis.io/bondren-ai/packages/bondren-ai-packages.yml
  title: ''
  type: Packages
  url: packages/bondren-ai-packages.yml
- group: auth
  title: ''
  type: TrustCenter
  url: https://bondren.ai/trust
- group: operate
  title: ''
  type: StatusPage
  url: https://bondren.ai/status
- group: auth
  href: https://artifacts.apis.io/bondren-ai/authentication/bondren-ai-authentication.yml
  title: ''
  type: Authentication
  url: authentication/bondren-ai-authentication.yml
- group: auth
  href: https://artifacts.apis.io/bondren-ai/security/bondren-ai-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/bondren-ai-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://bondren.ai/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.bondren.ai/
- group: docs
  title: ''
  type: APIReference
  url: https://docs.bondren.ai/build/api/reference/
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.bondren.ai/start/quickstart/
- group: company
  title: ''
  type: Blog
  url: https://bondren.ai/blog
- group: commercial
  title: ''
  type: Pricing
  url: https://bondren.ai/pricing
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://bondren.ai/legal/privacy-policy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://bondren.ai/legal/subscription-terms
- group: operate
  title: ''
  type: Support
  url: https://support.bondren.ai/en-US/
- group: start
  title: ''
  type: SignUp
  url: https://app.bondren.ai/signup
- group: operate
  title: ''
  type: Contact
  url: https://bondren.ai/contact
- group: other
  title: ''
  type: X
  url: https://x.com/bondren_ai
- group: other
  title: ''
  type: Subprocessors
  url: https://bondren.ai/legal/subprocessors
- group: other
  title: ''
  type: DataSubjectRequest
  url: https://bondren.ai/legal/privacy-policy
- group: commercial
  title: ''
  type: GlobalPrivacyControl
  url: https://bondren.ai/legal/privacy-policy
- group: other
  title: ''
  type: ExitAssistance
  url: https://bondren.ai/legal/subscription-terms
created: '2026-12-24'
description: Bondren is a support and customer success platform for technical B2B field teams, operated by Bellcat LLC doing business as Bondren. It brings support cases, customer environments, contracts and account plans into one workspace that teams and their customers can work in from Claude or Codex. Developers get a generally available REST API under /api/v1 described by a published OpenAPI document, an API-key ingest surface, a connector API, outbound HMAC-signed webhooks, an Apps SDK and CLI for tenant-private React pages, a hosted OAuth-protected product MCP server, and a public read-only documentation MCP server. Bondren is offered as hosted SaaS, in a customer cloud, or under an enterprise source license.
image: https://bondren.ai/og-default.png
json_schemas:
- name: AiProviderSetup
  property_count: 40
  slug: bondren-ai-ai-provider-setup
- name: AiUsageSettingsProjection
  property_count: 24
  slug: bondren-ai-ai-usage-settings-projection
- name: ContractLicenseDimensionResponse
  property_count: 39
  slug: bondren-ai-contract-license-dimension-response
- name: IssueResponse
  property_count: 70
  slug: bondren-ai-issue-response
- name: LicenseCalculationDetailResponse
  property_count: 11
  slug: bondren-ai-license-calculation-detail-response
- name: RoleResponse
  property_count: 10
  slug: bondren-ai-role-response
jsonld:
- class_count: 120
  name: Bondren Ai Context
  property_count: 492
  slug: bondren-ai-context
layout: provider
mcp_servers:
- description: Remote MCP server at mcp.bondren.ai requiring OAuth.
  name: Bondren MCP servers
  slug: bondren-mcp-servers
modified: '2026-12-24'
name: Bondren
nav: Providers
network: true
overview: 'Bondren publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 120 APIs, including Account Plan publication API, Account Plans API, Account reviews API, and 117 more. Tagged areas include Company, Customer Success, Customer Service, Help Desk, and Knowledge Base.


  The Bondren catalog on APIs.io includes 1 event-driven AsyncAPI specification, 1 JSON-LD context, and 1 Spectral governance ruleset.


  Bondren''s developer surface includes CLI, changelog, authentication, documentation, API reference, getting-started guide, engineering blog, and 45 more developer resources.'
plans:
- name: Bondren Plans Pricing
  plan_count: 4
  slug: bondren-ai-plans-pricing
random_paper: 31
rate_limits:
- limit_count: 12
  name: Bondren Rate Limits
  slug: bondren-ai-rate-limits
rules:
- authorship: generated
  effective_rule_count: 89
  extends:
  - spectral:oas
  name: Bondren API Rules
  rule_count: 48
  severity_counts:
    error: 37
    hint: 0
    info: 2
    warn: 9
  slug: bondren-ai-rules
scopes:
- name: Bondren Scopes
  scope_count: 21
  slug: bondren-ai-scopes
  summary_line: 21 scopes
score:
  band: exemplar
  composite: 80.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 6.51
      facet: regulatory
      mean: 15.1
      score: 58.5
      weight: 0.15
    - against: peer mean
      contribution: 6.51
      facet: upsert
      mean: 7.06
      score: 72.2
      weight: 0.1
    base: 67.3
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 80.32
  coverage:
    artifact_dirs: 31
    catalog_earned: 86.8
    catalog_earned_first_party: 24.0
    catalog_gap: 28.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 68.1
    contract_governance: 22.0
    contract_quality: 72.3
    developer_ergonomics: 73.8
    discoverability: 76.7
    operational_transparency: 81.0
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 0.0
      derived: 0
      marker_coverage: 0.0
      total: 118
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 58.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: true
    score: 72.2
security:
- kind: authentication
  name: Bondren Authentication
  slug: bondren-ai-authentication
  summary_line: http/apiKey/oauth2 · 4 schemes
- kind: domain-security
  name: Bondren Domain Security
  slug: bondren-ai-domain-security
  summary_line: TLSv1.3 · DMARC
- kind: vulnerability-disclosure
  name: Bondren Vulnerability Disclosure
  slug: bondren-ai-vulnerability-disclosure
  summary_line: contact published
skill_count: 3
skills:
- name: bondren-log-account-follow-up
  slug: bondren-ai-log-account-follow-up
  url: https://artifacts.apis.io/bondren-ai/skills/bondren-ai-log-account-follow-up.md
- name: bondren-publish-knowledge-article
  slug: bondren-ai-publish-knowledge-article
  url: https://artifacts.apis.io/bondren-ai/skills/bondren-ai-publish-knowledge-article.md
- name: bondren-triage-support-issue
  slug: bondren-ai-triage-support-issue
  url: https://artifacts.apis.io/bondren-ai/skills/bondren-ai-triage-support-issue.md
slug: bondren-ai
tags:
- Company
- Customer Success
- Customer Service
- Help Desk
- Knowledge Base
- MCP
- AI Agents
- Software-as-a-Service
website: https://bondren.ai/
---
