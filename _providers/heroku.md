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
  band: agent-ready
  band_gated_from: agent-native
  dimensions:
    agent_card: false
    agent_skills: verified
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: served
    cli: half
    consent_identity: signal
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: documented
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: documented
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: false
    protected_resource_metadata: verified
    rate_limit_signal: documented
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: served
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 50.0
  scored_at: '2026-12-20'
agentic_access:
- acting_count: 154
  human_in_the_loop: 7
  name: Heroku Agentic Access
  operation_count: 336
  slug: heroku-agentic-access
  summary_line: 336 operations · 154 acting · 7 human-in-the-loop
api_count: 2
apis:
- description: Heroku's remote MCP server (OAuth) at https://mcp.heroku.com/mcp and its stdio package @heroku/mcp-server, exposing app, add-on, dyno, pipeline and Postgres tools to AI agents.
  name: Heroku MCP Server
  slug: heroku-mcp-server
- baseURL: https://api.heroku.com
  baseurl_source: declared
  description: Account management
  name: Heroku Account API
  slug: heroku-account-api
- baseURL: https://api.heroku.com
  baseurl_source: declared
  description: Add-on service management
  name: Heroku Add-ons API
  slug: heroku-add-ons-api
- baseURL: https://api.heroku.com
  baseurl_source: declared
  description: Application management
  name: Heroku Apps API
  slug: heroku-apps-api
- baseURL: https://api.heroku.com
  baseurl_source: declared
  description: Build management
  name: Heroku Builds API
  slug: heroku-builds-api
- baseURL: https://api.heroku.com
  baseurl_source: declared
  description: App collaborator management
  name: Heroku Collaborators API
  slug: heroku-collaborators-api
- baseURL: https://api.heroku.com
  baseurl_source: declared
  description: Environment configuration variables
  name: Heroku Config Vars API
  slug: heroku-config-vars-api
- baseURL: https://api.heroku.com
  baseurl_source: declared
  description: Custom domain management
  name: Heroku Domains API
  slug: heroku-domains-api
- baseURL: https://api.heroku.com
  baseurl_source: declared
  description: Process (dyno) management
  name: Heroku Dynos API
  slug: heroku-dynos-api
- baseURL: https://api.heroku.com
  baseurl_source: declared
  description: Process type scaling
  name: Heroku Formation API
  slug: heroku-formation-api
- baseURL: https://api.heroku.com
  baseurl_source: declared
  description: Application logging
  name: Heroku Log Sessions API
  slug: heroku-log-sessions-api
- baseURL: https://api.heroku.com
  baseurl_source: declared
  description: Deployment pipeline management
  name: Heroku Pipelines API
  slug: heroku-pipelines-api
- baseURL: https://api.heroku.com
  baseurl_source: declared
  description: Available regions
  name: Heroku Regions API
  slug: heroku-regions-api
- baseURL: https://api.heroku.com
  baseurl_source: declared
  description: Release management
  name: Heroku Releases API
  slug: heroku-releases-api
- baseURL: https://api.heroku.com
  baseurl_source: declared
  description: Available stacks
  name: Heroku Stacks API
  slug: heroku-stacks-api
- baseURL: https://api.heroku.com
  baseurl_source: declared
  description: The Account Delinquency API from Heroku — 1 operation(s) for account delinquency.
  name: Heroku Account Delinquency API
  slug: heroku-account-delinquency-api
- baseURL: https://api.heroku.com
  baseurl_source: declared
  description: The Account Feature API from Heroku — 2 operation(s) for account feature.
  name: Heroku Account Feature API
  slug: heroku-account-feature-api
- baseURL: https://api.heroku.com
  baseurl_source: declared
  description: The Add-on Action API from Heroku — 2 operation(s) for add-on action.
  name: Heroku Add-on Action API
  slug: heroku-add-on-action-api
- baseURL: https://api.heroku.com
  baseurl_source: declared
  description: The Add-on API from Heroku — 6 operation(s) for add-on.
  name: Heroku Add On API
  slug: heroku-add-on-api
- baseURL: https://api.heroku.com
  baseurl_source: declared
  description: The Add-on Attachment API from Heroku — 6 operation(s) for add-on attachment.
  name: Heroku Add-on Attachment API
  slug: heroku-add-on-attachment-api
- baseURL: https://api.heroku.com
  baseurl_source: declared
  description: The Add-on Config API from Heroku — 1 operation(s) for add-on config.
  name: Heroku Add-on Config API
  slug: heroku-add-on-config-api
- baseURL: https://api.heroku.com
  baseurl_source: declared
  description: The Add-on Region Capability API from Heroku — 3 operation(s) for add-on region capability.
  name: Heroku Add-on Region Capability API
  slug: heroku-add-on-region-capability-api
- baseURL: https://api.heroku.com
  baseurl_source: declared
  description: The Add-on Service API from Heroku — 2 operation(s) for add-on service.
  name: Heroku Add-on Service API
  slug: heroku-add-on-service-api
- baseURL: https://api.heroku.com
  baseurl_source: declared
  description: The Add-on Webhook API from Heroku — 2 operation(s) for add-on webhook.
  name: Heroku Add-on Webhook API
  slug: heroku-add-on-webhook-api
- baseURL: https://api.heroku.com
  baseurl_source: declared
  description: The Add-on Webhook Delivery API from Heroku — 2 operation(s) for add-on webhook delivery.
  name: Heroku Add-on Webhook Delivery API
  slug: heroku-add-on-webhook-delivery-api
- baseURL: https://api.heroku.com
  baseurl_source: declared
  description: The Add-on Webhook Event API from Heroku — 2 operation(s) for add-on webhook event.
  name: Heroku Add-on Webhook Event API
  slug: heroku-add-on-webhook-event-api
- baseURL: https://api.heroku.com
  baseurl_source: declared
  description: The Allowed Add-on Service API from Heroku — 2 operation(s) for allowed add-on service.
  name: Heroku Allowed Add-on Service API
  slug: heroku-allowed-add-on-service-api
- baseURL: https://api.heroku.com
  baseurl_source: declared
  description: The App API from Heroku — 3 operation(s) for app.
  name: Heroku App API
  slug: heroku-app-api
- baseURL: https://api.heroku.com
  baseurl_source: declared
  description: The App Feature API from Heroku — 2 operation(s) for app feature.
  name: Heroku App Feature API
  slug: heroku-app-feature-api
- baseURL: https://api.heroku.com
  baseurl_source: declared
  description: The App Transfer API from Heroku — 2 operation(s) for app transfer.
  name: Heroku App Transfer API
  slug: heroku-app-transfer-api
- baseURL: https://api.heroku.com
  baseurl_source: declared
  description: The App Webhook API from Heroku — 2 operation(s) for app webhook.
  name: Heroku App Webhook API
  slug: heroku-app-webhook-api
- baseURL: https://api.heroku.com
  baseurl_source: declared
  description: The App Webhook Delivery API from Heroku — 2 operation(s) for app webhook delivery.
  name: Heroku App Webhook Delivery API
  slug: heroku-app-webhook-delivery-api
- baseURL: https://api.heroku.com
  baseurl_source: declared
  description: The App Webhook Event API from Heroku — 2 operation(s) for app webhook event.
  name: Heroku App Webhook Event API
  slug: heroku-app-webhook-event-api
- baseURL: https://api.heroku.com
  baseurl_source: declared
  description: The Audit Trail Archive API from Heroku — 2 operation(s) for audit trail archive.
  name: Heroku Audit Trail Archive API
  slug: heroku-audit-trail-archive-api
- baseURL: https://api.heroku.com
  baseurl_source: declared
  description: The Audit Trail Event API from Heroku — 1 operation(s) for audit trail event.
  name: Heroku Audit Trail Event API
  slug: heroku-audit-trail-event-api
- baseURL: https://api.heroku.com
  baseurl_source: declared
  description: The Buildpack Installations API from Heroku — 1 operation(s) for buildpack installations.
  name: Heroku Buildpack Installations API
  slug: heroku-buildpack-installations-api
- baseURL: https://api.heroku.com
  baseurl_source: declared
  description: The Collaborator API from Heroku — 2 operation(s) for collaborator.
  name: Heroku Collaborator API
  slug: heroku-collaborator-api
- baseURL: https://api.heroku.com
  baseurl_source: declared
  description: The Credit API from Heroku — 2 operation(s) for credit.
  name: Heroku Credit API
  slug: heroku-credit-api
- baseURL: https://api.heroku.com
  baseurl_source: declared
  description: The Domain API from Heroku — 2 operation(s) for domain.
  name: Heroku Domain API
  slug: heroku-domain-api
- baseURL: https://api.heroku.com
  baseurl_source: declared
  description: The Dyno API from Heroku — 5 operation(s) for dyno.
  name: Heroku Dyno API
  slug: heroku-dyno-api
- baseURL: https://api.heroku.com
  baseurl_source: declared
  description: The Dyno Size API from Heroku — 3 operation(s) for dyno size.
  name: Heroku Dyno Size API
  slug: heroku-dyno-size-api
- baseURL: https://api.heroku.com
  baseurl_source: declared
  description: The Enterprise Account API from Heroku — 2 operation(s) for enterprise account.
  name: Heroku Enterprise Account API
  slug: heroku-enterprise-account-api
- baseURL: https://api.heroku.com
  baseurl_source: declared
  description: The Enterprise Account Daily Usage API from Heroku — 1 operation(s) for enterprise account daily usage.
  name: Heroku Enterprise Account Daily Usage API
  slug: heroku-enterprise-account-daily-usage-api
- baseURL: https://api.heroku.com
  baseurl_source: declared
  description: The Enterprise Account Member API from Heroku — 2 operation(s) for enterprise account member.
  name: Heroku Enterprise Account Member API
  slug: heroku-enterprise-account-member-api
- baseURL: https://api.heroku.com
  baseurl_source: declared
  description: The Enterprise Account Monthly Usage API from Heroku — 1 operation(s) for enterprise account monthly usage.
  name: Heroku Enterprise Account Monthly Usage API
  slug: heroku-enterprise-account-monthly-usage-api
- baseURL: https://api.heroku.com
  baseurl_source: declared
  description: The Filters API from Heroku — 1 operation(s) for filters.
  name: Heroku Filters API
  slug: heroku-filters-api
- baseURL: https://api.heroku.com
  baseurl_source: declared
  description: The Generation API from Heroku — 3 operation(s) for generation.
  name: Heroku Generation API
  slug: heroku-generation-api
- baseURL: https://api.heroku.com
  baseurl_source: declared
  description: The Heroku Build API - Build API from Heroku — 3 operation(s) for heroku build api - build.
  name: Heroku Heroku Build API - Build API
  slug: heroku-heroku-build-api-build-api
- baseURL: https://api.heroku.com
  baseurl_source: declared
  description: The Heroku Setup API - App Setup API from Heroku — 2 operation(s) for heroku setup api - app setup.
  name: Heroku Heroku Setup API - App Setup API
  slug: heroku-heroku-setup-api-app-setup-api
- baseURL: https://api.heroku.com
  baseurl_source: declared
  description: The Heroku Vault API - Invoice Address API from Heroku — 1 operation(s) for heroku vault api - invoice address.
  name: Heroku Heroku Vault API - Invoice Address API
  slug: heroku-heroku-vault-api-invoice-address-api
- baseURL: https://api.heroku.com
  baseurl_source: declared
  description: The Identity Provider API from Heroku — 2 operation(s) for identity provider.
  name: Heroku Identity Provider API
  slug: heroku-identity-provider-api
- baseURL: https://api.heroku.com
  baseurl_source: declared
  description: The Inbound Ruleset API from Heroku — 3 operation(s) for inbound ruleset.
  name: Heroku Inbound Ruleset API
  slug: heroku-inbound-ruleset-api
- baseURL: https://api.heroku.com
  baseurl_source: declared
  description: The Invoice API from Heroku — 2 operation(s) for invoice.
  name: Heroku Invoice API
  slug: heroku-invoice-api
- baseURL: https://api.heroku.com
  baseurl_source: declared
  description: The Key API from Heroku — 2 operation(s) for key.
  name: Heroku Key API
  slug: heroku-key-api
- baseURL: https://api.heroku.com
  baseurl_source: declared
  description: The Log Drain API from Heroku — 4 operation(s) for log drain.
  name: Heroku Log Drain API
  slug: heroku-log-drain-api
- baseURL: https://api.heroku.com
  baseurl_source: declared
  description: The Log Session API from Heroku — 1 operation(s) for log session.
  name: Heroku Log Session API
  slug: heroku-log-session-api
- baseURL: https://api.heroku.com
  baseurl_source: declared
  description: The OAuth Authorization API from Heroku — 3 operation(s) for oauth authorization.
  name: Heroku OAuth Authorization API
  slug: heroku-oauth-authorization-api
- baseURL: https://api.heroku.com
  baseurl_source: declared
  description: The OAuth Client API from Heroku — 3 operation(s) for oauth client.
  name: Heroku OAuth Client API
  slug: heroku-oauth-client-api
- baseURL: https://api.heroku.com
  baseurl_source: declared
  description: The OAuth Session API from Heroku — 2 operation(s) for oauth session.
  name: Heroku OAuth Session API
  slug: heroku-oauth-session-api
- baseURL: https://api.heroku.com
  baseurl_source: declared
  description: The OAuth Token API from Heroku — 2 operation(s) for oauth token.
  name: Heroku OAuth Token API
  slug: heroku-oauth-token-api
- baseURL: https://api.heroku.com
  baseurl_source: declared
  description: The OCI Image API from Heroku — 2 operation(s) for oci image.
  name: Heroku OCI Image API
  slug: heroku-oci-image-api
- baseURL: https://api.heroku.com
  baseurl_source: declared
  description: The PasswordReset API from Heroku — 2 operation(s) for passwordreset.
  name: Heroku Password Reset API
  slug: heroku-passwordreset-api
- baseURL: https://api.heroku.com
  baseurl_source: declared
  description: The Peering API from Heroku — 3 operation(s) for peering.
  name: Heroku Peering API
  slug: heroku-peering-api
- baseURL: https://api.heroku.com
  baseurl_source: declared
  description: The Peering Info API from Heroku — 1 operation(s) for peering info.
  name: Heroku Peering Info API
  slug: heroku-peering-info-api
- baseURL: https://api.heroku.com
  baseurl_source: declared
  description: The Permission Entity API from Heroku — 1 operation(s) for permission entity.
  name: Heroku Permission Entity API
  slug: heroku-permission-entity-api
- baseURL: https://api.heroku.com
  baseurl_source: declared
  description: The Pipeline API from Heroku — 1 operation(s) for pipeline.
  name: Heroku Pipeline API
  slug: heroku-pipeline-api
- baseURL: https://api.heroku.com
  baseurl_source: declared
  description: The Pipeline Build API from Heroku — 1 operation(s) for pipeline build.
  name: Heroku Pipeline Build API
  slug: heroku-pipeline-build-api
- baseURL: https://api.heroku.com
  baseurl_source: declared
  description: The Pipeline Config Vars API from Heroku — 1 operation(s) for pipeline config vars.
  name: Heroku Pipeline Config Vars API
  slug: heroku-pipeline-config-vars-api
- baseURL: https://api.heroku.com
  baseurl_source: declared
  description: The Pipeline Coupling API from Heroku — 5 operation(s) for pipeline coupling.
  name: Heroku Pipeline Coupling API
  slug: heroku-pipeline-coupling-api
- baseURL: https://api.heroku.com
  baseurl_source: declared
  description: The Pipeline Deployment API from Heroku — 1 operation(s) for pipeline deployment.
  name: Heroku Pipeline Deployment API
  slug: heroku-pipeline-deployment-api
- baseURL: https://api.heroku.com
  baseurl_source: declared
  description: The Pipeline Promotion API from Heroku — 2 operation(s) for pipeline promotion.
  name: Heroku Pipeline Promotion API
  slug: heroku-pipeline-promotion-api
- baseURL: https://api.heroku.com
  baseurl_source: declared
  description: The Pipeline Promotion Target API from Heroku — 1 operation(s) for pipeline promotion target.
  name: Heroku Pipeline Promotion Target API
  slug: heroku-pipeline-promotion-target-api
- baseURL: https://api.heroku.com
  baseurl_source: declared
  description: The Pipeline Release API from Heroku — 1 operation(s) for pipeline release.
  name: Heroku Pipeline Release API
  slug: heroku-pipeline-release-api
- baseURL: https://api.heroku.com
  baseurl_source: declared
  description: The Pipeline Stack API from Heroku — 1 operation(s) for pipeline stack.
  name: Heroku Pipeline Stack API
  slug: heroku-pipeline-stack-api
- baseURL: https://api.heroku.com
  baseurl_source: declared
  description: The Pipeline Transfer API from Heroku — 1 operation(s) for pipeline transfer.
  name: Heroku Pipeline Transfer API
  slug: heroku-pipeline-transfer-api
- baseURL: https://api.heroku.com
  baseurl_source: declared
  description: The Plan API from Heroku — 3 operation(s) for plan.
  name: Heroku Plan API
  slug: heroku-plan-api
- baseURL: https://api.heroku.com
  baseurl_source: declared
  description: The Private Spaces VPN API from Heroku — 2 operation(s) for private spaces vpn.
  name: Heroku Private Spaces VPN API
  slug: heroku-private-spaces-vpn-api
- baseURL: https://api.heroku.com
  baseurl_source: declared
  description: The Rate Limit API from Heroku — 1 operation(s) for rate limit.
  name: Heroku Rate Limit API
  slug: heroku-rate-limit-api
- baseURL: https://api.heroku.com
  baseurl_source: declared
  description: The Region API from Heroku — 1 operation(s) for region.
  name: Heroku Region API
  slug: heroku-region-api
- baseURL: https://api.heroku.com
  baseurl_source: declared
  description: The Release API from Heroku — 2 operation(s) for release.
  name: Heroku Release API
  slug: heroku-release-api
- baseURL: https://api.heroku.com
  baseurl_source: declared
  description: The Review App API from Heroku — 4 operation(s) for review app.
  name: Heroku Review App API
  slug: heroku-review-app-api
- baseURL: https://api.heroku.com
  baseurl_source: declared
  description: The Review App Configuration API from Heroku — 1 operation(s) for review app configuration.
  name: Heroku Review App Configuration API
  slug: heroku-review-app-configuration-api
- baseURL: https://api.heroku.com
  baseurl_source: declared
  description: The Slug API from Heroku — 2 operation(s) for slug.
  name: Heroku Slug API
  slug: heroku-slug-api
- baseURL: https://api.heroku.com
  baseurl_source: declared
  description: The SMS Number API from Heroku — 3 operation(s) for sms number.
  name: Heroku SMS Number API
  slug: heroku-sms-number-api
- baseURL: https://api.heroku.com
  baseurl_source: declared
  description: The SNI Endpoint API from Heroku — 2 operation(s) for sni endpoint.
  name: Heroku SNI Endpoint API
  slug: heroku-sni-endpoint-api
- baseURL: https://api.heroku.com
  baseurl_source: declared
  description: The Source API from Heroku — 2 operation(s) for source.
  name: Heroku Source API
  slug: heroku-source-api
- baseURL: https://api.heroku.com
  baseurl_source: declared
  description: The Space Access API from Heroku — 2 operation(s) for space access.
  name: Heroku Space Access API
  slug: heroku-space-access-api
- baseURL: https://api.heroku.com
  baseurl_source: declared
  description: The Space API from Heroku — 2 operation(s) for space.
  name: Heroku Space API
  slug: heroku-space-api
- baseURL: https://api.heroku.com
  baseurl_source: declared
  description: The Space Network Address Translation API from Heroku — 1 operation(s) for space network address translation.
  name: Heroku Space Network Address Translation API
  slug: heroku-space-network-address-translation-api
- baseURL: https://api.heroku.com
  baseurl_source: declared
  description: The Space Topology API from Heroku — 1 operation(s) for space topology.
  name: Heroku Space Topology API
  slug: heroku-space-topology-api
- baseURL: https://api.heroku.com
  baseurl_source: declared
  description: The Space Transfer API from Heroku — 1 operation(s) for space transfer.
  name: Heroku Space Transfer API
  slug: heroku-space-transfer-api
- baseURL: https://api.heroku.com
  baseurl_source: declared
  description: The Stack API from Heroku — 2 operation(s) for stack.
  name: Heroku Stack API
  slug: heroku-stack-api
- baseURL: https://api.heroku.com
  baseurl_source: declared
  description: The Team Add-on API from Heroku — 1 operation(s) for team add-on.
  name: Heroku Team Add-on API
  slug: heroku-team-add-on-api
- baseURL: https://api.heroku.com
  baseurl_source: declared
  description: The Team API from Heroku — 3 operation(s) for team.
  name: Heroku Team API
  slug: heroku-team-api
- baseURL: https://api.heroku.com
  baseurl_source: declared
  description: The Team App API from Heroku — 3 operation(s) for team app.
  name: Heroku Team App API
  slug: heroku-team-app-api
- baseURL: https://api.heroku.com
  baseurl_source: declared
  description: The Team App Collaborator API from Heroku — 3 operation(s) for team app collaborator.
  name: Heroku Team App Collaborator API
  slug: heroku-team-app-collaborator-api
- baseURL: https://api.heroku.com
  baseurl_source: declared
  description: The Team App Permission API from Heroku — 1 operation(s) for team app permission.
  name: Heroku Team App Permission API
  slug: heroku-team-app-permission-api
- baseURL: https://api.heroku.com
  baseurl_source: declared
  description: The Team Daily Usage API from Heroku — 1 operation(s) for team daily usage.
  name: Heroku Team Daily Usage API
  slug: heroku-team-daily-usage-api
- baseURL: https://api.heroku.com
  baseurl_source: declared
  description: The Team Delinquency API from Heroku — 1 operation(s) for team delinquency.
  name: Heroku Team Delinquency API
  slug: heroku-team-delinquency-api
- baseURL: https://api.heroku.com
  baseurl_source: declared
  description: The Team Feature API from Heroku — 2 operation(s) for team feature.
  name: Heroku Team Feature API
  slug: heroku-team-feature-api
- baseURL: https://api.heroku.com
  baseurl_source: declared
  description: The Team Invitation API from Heroku — 5 operation(s) for team invitation.
  name: Heroku Team Invitation API
  slug: heroku-team-invitation-api
- baseURL: https://api.heroku.com
  baseurl_source: declared
  description: The Team Invoice API from Heroku — 2 operation(s) for team invoice.
  name: Heroku Team Invoice API
  slug: heroku-team-invoice-api
- baseURL: https://api.heroku.com
  baseurl_source: declared
  description: The Team Member API from Heroku — 3 operation(s) for team member.
  name: Heroku Team Member API
  slug: heroku-team-member-api
- baseURL: https://api.heroku.com
  baseurl_source: declared
  description: The Team Monthly Usage API from Heroku — 1 operation(s) for team monthly usage.
  name: Heroku Team Monthly Usage API
  slug: heroku-team-monthly-usage-api
- baseURL: https://api.heroku.com
  baseurl_source: declared
  description: The Team Preferences API from Heroku — 1 operation(s) for team preferences.
  name: Heroku Team Preferences API
  slug: heroku-team-preferences-api
- baseURL: https://api.heroku.com
  baseurl_source: declared
  description: The Team Space API from Heroku — 1 operation(s) for team space.
  name: Heroku Team Space API
  slug: heroku-team-space-api
- baseURL: https://api.heroku.com
  baseurl_source: declared
  description: The Telemetry Drain API from Heroku — 4 operation(s) for telemetry drain.
  name: Heroku Telemetry Drain API
  slug: heroku-telemetry-drain-api
- baseURL: https://api.heroku.com
  baseurl_source: declared
  description: The Test Case API from Heroku — 1 operation(s) for test case.
  name: Heroku Test Case API
  slug: heroku-test-case-api
- baseURL: https://api.heroku.com
  baseurl_source: declared
  description: The Test Node API from Heroku — 1 operation(s) for test node.
  name: Heroku Test Node API
  slug: heroku-test-node-api
- baseURL: https://api.heroku.com
  baseurl_source: declared
  description: The Test Run API from Heroku — 5 operation(s) for test run.
  name: Heroku Test Run API
  slug: heroku-test-run-api
- baseURL: https://api.heroku.com
  baseurl_source: declared
  description: The User Preferences API from Heroku — 1 operation(s) for user preferences.
  name: Heroku User Preferences API
  slug: heroku-user-preferences-api
artifact_total: 185
collections:
- collection_type: postman
  name: Heroku Platform Account API
  slug: postman-heroku-account-api
- collection_type: postman
  name: Heroku Platform Account Add-ons API
  slug: postman-heroku-add-ons-api
- collection_type: postman
  name: Heroku Platform Account Apps API
  slug: postman-heroku-apps-api
- collection_type: postman
  name: Heroku Platform Account Builds API
  slug: postman-heroku-builds-api
- collection_type: postman
  name: Heroku Platform Account Collaborators API
  slug: postman-heroku-collaborators-api
- collection_type: postman
  name: Heroku Platform Account Config Vars API
  slug: postman-heroku-config-vars-api
- collection_type: postman
  name: Heroku Platform Account Domains API
  slug: postman-heroku-domains-api
- collection_type: postman
  name: Heroku Platform Account Dynos API
  slug: postman-heroku-dynos-api
- collection_type: postman
  name: Heroku Platform Account Formation API
  slug: postman-heroku-formation-api
- collection_type: postman
  name: Heroku Platform Account Log Sessions API
  slug: postman-heroku-log-sessions-api
- collection_type: postman
  name: Heroku Platform Account Pipelines API
  slug: postman-heroku-pipelines-api
- collection_type: postman
  name: Heroku Platform Account Regions API
  slug: postman-heroku-regions-api
- collection_type: postman
  name: Heroku Platform Account Releases API
  slug: postman-heroku-releases-api
- collection_type: postman
  name: Heroku Platform Account Stacks API
  slug: postman-heroku-stacks-api
- collection_type: open
  name: Heroku Platform Account API
  slug: open-heroku-account-api
- collection_type: open
  name: Heroku Platform Account Add-ons API
  slug: open-heroku-add-ons-api
- collection_type: open
  name: Heroku App Webhooks
  slug: open-heroku-app-webhooks-asyncapi
- collection_type: open
  name: Heroku Platform Account Apps API
  slug: open-heroku-apps-api
- collection_type: open
  name: Heroku Platform Account Builds API
  slug: open-heroku-builds-api
- collection_type: open
  name: Heroku Platform Account Collaborators API
  slug: open-heroku-collaborators-api
- collection_type: open
  name: Heroku Platform Account Config Vars API
  slug: open-heroku-config-vars-api
- collection_type: open
  name: Heroku Platform Account Domains API
  slug: open-heroku-domains-api
- collection_type: open
  name: Heroku Platform Account Dynos API
  slug: open-heroku-dynos-api
- collection_type: open
  name: Heroku Platform Account Formation API
  slug: open-heroku-formation-api
- collection_type: open
  name: Heroku Platform Account Log Sessions API
  slug: open-heroku-log-sessions-api
- collection_type: open
  name: Heroku Platform Account Pipelines API
  slug: open-heroku-pipelines-api
- collection_type: open
  name: Heroku Platform API
  slug: open-heroku-platform-api
- collection_type: open
  name: Heroku Platform Account Regions API
  slug: open-heroku-regions-api
- collection_type: open
  name: Heroku Platform Account Releases API
  slug: open-heroku-releases-api
- collection_type: open
  name: Heroku Platform Account Stacks API
  slug: open-heroku-stacks-api
common:
- group: design
  href: https://artifacts.apis.io/heroku/rules/heroku-rules.yml
  title: ''
  type: Spectral
  url: rules/heroku-rules.yml
- group: design
  href: https://artifacts.apis.io/heroku/rules/heroku-jsonschema-spectral-rules.yml
  title: ''
  type: Spectral
  url: rules/heroku-jsonschema-spectral-rules.yml
- group: design
  href: https://artifacts.apis.io/heroku/json-ld/heroku-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/heroku-context.jsonld
- group: design
  href: https://artifacts.apis.io/heroku/vocabulary/heroku-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/heroku-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/heroku/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/heroku/data-model/heroku-data-model.yml
  title: ''
  type: DataModel
  url: data-model/heroku-data-model.yml
- group: build
  href: https://artifacts.apis.io/heroku/cli/heroku-cli.yml
  title: ''
  type: CLI
  url: cli/heroku-cli.yml
- group: operate
  href: https://artifacts.apis.io/heroku/changelog/heroku-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/heroku-changelog.yml
- group: design
  href: https://artifacts.apis.io/heroku/conventions/heroku-conventions.yml
  title: ''
  type: Conventions
  url: conventions/heroku-conventions.yml
- group: auth
  href: https://artifacts.apis.io/heroku/scopes/heroku-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/heroku-scopes.yml
- group: operate
  title: ''
  type: Deprecation
  url: https://devcenter.heroku.com/articles/api-compatibility-policy
- group: design
  href: https://artifacts.apis.io/heroku/lifecycle/heroku-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/heroku-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/heroku/errors/heroku-error-codes.yml
  title: ''
  type: ErrorCatalog
  url: errors/heroku-error-codes.yml
- group: design
  href: https://artifacts.apis.io/heroku/errors/heroku-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/heroku-problem-types.yml
- group: design
  href: https://artifacts.apis.io/heroku/conformance/heroku-conformance.yml
  title: ''
  type: Conformance
  url: conformance/heroku-conformance.yml
- group: agent
  href: https://artifacts.apis.io/heroku/llms/heroku-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/heroku-llms.txt
- group: build
  href: https://artifacts.apis.io/heroku/mcp/heroku-tool-crosswalk.yml
  title: ''
  type: ToolCrosswalk
  url: mcp/heroku-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/heroku/mcp/heroku-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/heroku-mcp.yml
- group: agent
  href: https://artifacts.apis.io/heroku/well-known/heroku-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/heroku-well-known.yml
- group: other
  href: https://artifacts.apis.io/heroku/hosts/heroku-hosts.yml
  title: ''
  type: Hosts
  url: hosts/heroku-hosts.yml
- group: build
  href: https://artifacts.apis.io/heroku/integrations/heroku-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/heroku-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/heroku/vendors/heroku-vendors.yml
  title: ''
  type: Vendors
  url: vendors/heroku-vendors.yml
- group: build
  href: https://artifacts.apis.io/heroku/packages/heroku-packages.yml
  title: ''
  type: SDKs
  url: packages/heroku-packages.yml
- group: build
  href: https://artifacts.apis.io/heroku/packages/heroku-packages.yml
  title: ''
  type: Packages
  url: packages/heroku-packages.yml
- group: auth
  title: ''
  type: Security
  url: https://www.heroku.com/policy/security/
- group: commercial
  href: https://artifacts.apis.io/heroku/plans/heroku-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/heroku-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/heroku/rate-limits/heroku-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/heroku-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/heroku/finops/heroku-finops.yml
  title: ''
  type: FinOps
  url: finops/heroku-finops.yml
- group: other
  href: https://artifacts.apis.io/heroku/capabilities/heroku-capability-edges.yml
  title: Heroku Business Capability Map
  type: CapabilityMap
  url: capabilities/heroku-capability-edges.yml
- group: other
  title: Salesforce
  type: ParentCompany
  url: https://apis.io/providers/salesforce/
- group: build
  title: ''
  type: PostmanWorkspace
  url: https://www.postman.com/kinlaneapi/heroku/overview
- group: agent
  href: https://artifacts.apis.io/heroku/agentic-access/heroku-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/heroku-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/heroku/security/heroku-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/heroku-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/heroku/authentication/heroku-authentication.yml
  title: ''
  type: Authentication
  url: authentication/heroku-authentication.yml
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/heroku
- group: start
  title: ''
  type: Portal
  url: https://devcenter.heroku.com/
- group: company
  title: ''
  type: Website
  url: https://www.heroku.com/
- group: start
  title: ''
  type: GettingStarted
  url: https://devcenter.heroku.com/start
- group: docs
  title: ''
  type: Documentation
  url: https://devcenter.heroku.com/
- group: start
  title: ''
  type: Signup
  url: https://signup.heroku.com/
- group: start
  title: ''
  type: Login
  url: https://id.heroku.com/login
- group: operate
  title: ''
  type: StatusPage
  url: https://status.heroku.com/
- group: company
  title: ''
  type: Blog
  url: https://blog.heroku.com/
- group: operate
  title: ''
  type: Support
  url: https://help.heroku.com/
- group: commercial
  title: ''
  type: Pricing
  url: https://www.heroku.com/pricing
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/heroku
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.heroku.com/policy/tos
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.heroku.com/policy/privacy
- group: docs
  title: ''
  type: APIReference
  url: https://devcenter.heroku.com/articles/platform-api-reference
- group: operate
  title: ''
  type: ChangeLog
  url: https://devcenter.heroku.com/changelog
- group: start
  title: ''
  type: DeveloperPortal
  url: https://www.heroku.com/developers/
- group: agent
  title: ''
  type: LlmsText
  url: https://heroku.com/llms.txt
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/heroku/heroku-claude-plugin
created: '2025-02-08'
description: Heroku is a cloud platform as a service (PaaS) that enables developers to build, run, and operate applications entirely in the cloud. The Heroku Platform API enables programmatic access to Heroku's features for app deployment, scaling, and management.
features:
- 'Eco Dynos: $5/mo for 1,000 dyno-hours pool (sleeps when idle)'
- 'Basic Dyno: $7/mo, never sleeps, 512 MB RAM'
- 'Standard-1X: $25/mo, 512 MB RAM, horizontal scaling'
- 'Standard-2X: $50/mo, 1 GB RAM'
- 'Performance-M/L/XL/2XL: $250-$1,500/mo, dedicated infra'
- 'Heroku Postgres Essential: $5-$9/mo (hobby)'
- 'Heroku Postgres Standard: $50-$200/mo (production)'
- 'Heroku Postgres Premium: $200-$350/mo (HA)'
- 'Heroku Key-Value Store (Redis-compatible): $3-$120/mo'
- 'Platform API: 4,500 req/hr/token rate limit'
- Buildpacks for languages (Node, Ruby, Python, Java, Go, etc.)
- Heroku Connect for Salesforce sync (separate)
- Heroku Add-ons marketplace
- Pipelines for staging→production promotion
- Review apps for PR previews
- Salesforce-owned with Salesforce integration
finops:
- has_sources: true
  method: derived
  name: Heroku Finops
  primary_unit: dyno
  service_category: ''
  slug: heroku-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/heroku.png
json_schemas:
- name: Account
  property_count: 16
  slug: heroku-account
- name: Addon
  property_count: 12
  slug: heroku-addon
- name: App
  property_count: 20
  slug: heroku-app
- name: Build
  property_count: 11
  slug: heroku-build
- name: Collaborator
  property_count: 7
  slug: heroku-collaborator
- name: Domain
  property_count: 11
  slug: heroku-domain
- name: Dyno
  property_count: 11
  slug: heroku-dyno
- name: Formation
  property_count: 8
  slug: heroku-formation
- name: PipelineCoupling
  property_count: 6
  slug: heroku-pipeline-coupling
- name: Pipeline
  property_count: 5
  slug: heroku-pipeline
- name: PipelineCoupling
  property_count: 6
  slug: heroku-pipelinecoupling
- name: Release
  property_count: 11
  slug: heroku-release
json_structures:
- name: Heroku Structure
  property_count: 0
  slug: heroku-structure
jsonld:
- class_count: 90
  name: Heroku Context
  property_count: 268
  slug: heroku-context
layout: provider
mcp_servers:
- description: Remote MCP server at mcp.heroku.com requiring OAuth; 32 tools listed.
  name: Heroku MCP Server
  slug: heroku-mcp-server
modified: '2026-11-25'
name: Heroku
nav: Providers
network: true
overview: 'Heroku publishes 2 API contracts, indexed on the [APIs.io](https://apis.io/) network as 111 APIs, including Account API, Add-ons API, Apps API, and 108 more. Tagged areas include Application Deployment, Cloud Platform, DevOps, and Platform-as-a-Service.


  The Heroku catalog on APIs.io includes 1 JSON-LD context and 2 Spectral governance rulesets.


  Heroku''s developer surface includes CLI, changelog, authentication, developer portal, getting-started guide, documentation, signup flow, and 46 more developer resources.'
plans:
- name: Heroku Plans Pricing
  plan_count: 20
  slug: heroku-plans-pricing
- name: Heroku Price Estimates
  plan_count: 0
  slug: heroku-price-estimates
random_paper: 14
rate_limits:
- limit_count: 1
  name: Heroku Rate Limits
  slug: heroku-rate-limits
rules:
- authorship: generated
  effective_rule_count: 5
  extends: []
  name: Heroku — jsonschema rules
  rule_count: 5
  severity_counts:
    error: 0
    hint: 0
    info: 1
    warn: 4
  slug: heroku-jsonschema-spectral-rules
- authorship: generated
  effective_rule_count: 108
  extends:
  - spectral:oas
  name: Heroku API Rules
  rule_count: 67
  severity_counts:
    error: 50
    hint: 0
    info: 2
    warn: 15
  slug: heroku-rules
scopes:
- name: Heroku Scopes
  scope_count: 6
  slug: heroku-scopes
  summary_line: 6 scopes
score:
  band: exemplar
  composite: 67.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.93
      facet: regulatory
      mean: 15.1
      score: 34.6
      weight: 0.15
    - against: peer mean
      contribution: 1.51
      facet: upsert
      mean: 7.06
      score: 22.2
      weight: 0.1
    base: 63.5
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 67.94
  coverage:
    artifact_dirs: 45
    catalog_earned: 80.8
    catalog_earned_first_party: 20.0
    catalog_gap: 34.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.2
  facets:
    access_clarity: 68.1
    contract_governance: 22.0
    contract_quality: 70.1
    developer_ergonomics: 75.0
    discoverability: 66.7
    operational_transparency: 61.9
  previous_composite: 67.7
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 111
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 34.6
  schema_version: 0.42.1
  scored_at: '2026-12-20'
  trend: flat
  upsert:
    applies: true
    score: 22.2
screenshot: https://apis.io/screenshots/heroku/heroku-2026-06-20T182649.png
security:
- kind: authentication
  name: Heroku Authentication
  slug: heroku-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: Heroku Domain Security
  slug: heroku-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 3
skills:
- name: heroku-deploy-app
  slug: heroku-deploy-app
- name: heroku-promote-pipeline
  slug: heroku-promote-pipeline
- name: heroku-rollback-release
  slug: heroku-rollback-release
slug: heroku
tags:
- Application Deployment
- Cloud Platform
- DevOps
- Platform-as-a-Service
website: https://www.heroku.com/
---
