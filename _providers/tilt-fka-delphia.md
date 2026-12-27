---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - authentication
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
    cli: na
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: true
    dynamic_client_registration: true
    error_semantics: verified
    event_surface_described: false
    idempotency: verified
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: documented
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: partial
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: false
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: verified
    ratelimit_headers_declared: na
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: na
    usage_api: true
    well_known_catalog: true
  schema_version: '0.2'
  score: 62.3
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 441
  human_in_the_loop: 7
  name: Tilt Agentic Access
  operation_count: 869
  slug: tilt-fka-delphia-agentic-access
  summary_line: 869 operations · 441 acting · 7 human-in-the-loop
api_count: 5
apis:
- description: Remote MCP server that lets an external agent delegate work to Tilt Agent, follow runs, continue or cancel conversations, and subscribe to Tilt events delivered as Standard Webhooks. OAuth 2.0 authori
  name: Tilt MCP Server
  slug: tilt-mcp-server
- baseURL: https://api.tilt.now
  baseurl_source: declared
  description: The admin API from Tilt, for admin.
  name: Tilt Admin API
  slug: tilt-fka-delphia-admin-api
- baseURL: https://api.tilt.now
  baseurl_source: declared
  description: The auth API from Tilt, for auth.
  name: Tilt Auth API
  slug: tilt-fka-delphia-auth-api
- baseURL: https://api.tilt.now
  baseurl_source: declared
  description: The backchannel API from Tilt, for backchannel.
  name: Tilt Backchannel API
  slug: tilt-fka-delphia-backchannel-api
- baseURL: https://x.invalid
  baseurl_source: declared
  description: Backtest a saved Tilt using its configured rebalance behavior.
  name: Tilt Backtests API
  slug: tilt-fka-delphia-backtests-api
- baseURL: https://api.tilt.now
  baseurl_source: declared
  description: The brokerages API from Tilt, for brokerages.
  name: Tilt Brokerages API
  slug: tilt-fka-delphia-brokerages-api
- baseURL: https://x.invalid
  baseurl_source: declared
  description: Discover fields, functions, universes, and classifications used in expressions.
  name: Tilt Catalog API
  slug: tilt-fka-delphia-catalog-api
- baseURL: https://x.invalid
  baseurl_source: declared
  description: Apply methodology and read its saved weighted evaluation.
  name: Tilt Construction API
  slug: tilt-fka-delphia-construction-api
- baseURL: https://api.tilt.now
  baseurl_source: declared
  description: The content_sources API from Tilt, for content_sources.
  name: Tilt Content Sources API
  slug: tilt-fka-delphia-content-sources-api
- baseURL: https://api.tilt.now
  baseurl_source: declared
  description: The corporate_actions API from Tilt, for corporate_actions.
  name: Tilt Corporate Actions API
  slug: tilt-fka-delphia-corporate-actions-api
- baseURL: https://api.tilt.now
  baseurl_source: declared
  description: The Custom API from Tilt, for custom.
  name: Tilt Custom API
  slug: tilt-fka-delphia-custom-api
- baseURL: https://api.tilt.now
  baseurl_source: declared
  description: The data_overrides API from Tilt, for data_overrides.
  name: Tilt Data Overrides API
  slug: tilt-fka-delphia-data-overrides-api
- baseURL: https://api.tilt.now
  baseurl_source: declared
  description: The dimensions API from Tilt, for dimensions.
  name: Tilt Dimensions API
  slug: tilt-fka-delphia-dimensions-api
- baseURL: https://api.tilt.now
  baseurl_source: declared
  description: The docs API from Tilt, for docs.
  name: Tilt Docs API
  slug: tilt-fka-delphia-docs-api
- baseURL: https://tilt.io
  baseurl_source: declared
  description: The Dow Jones Archive API from Tilt, for dow jones archive.
  name: Tilt Dow Jones Archive API
  slug: tilt-fka-delphia-dow-jones-archive-api
- baseURL: https://api.tilt.now
  baseurl_source: declared
  description: The event_contract_field_values API from Tilt, for event_contract_field_values.
  name: Tilt Event Contract Field Values API
  slug: tilt-fka-delphia-event-contract-field-values-api
- baseURL: https://api.tilt.now
  baseurl_source: declared
  description: The event_contract_fields API from Tilt, for event_contract_fields.
  name: Tilt Event Contract Fields API
  slug: tilt-fka-delphia-event-contract-fields-api
- baseURL: https://api.tilt.now
  baseurl_source: declared
  description: The event_contracts API from Tilt, for event_contracts.
  name: Tilt Event Contracts API
  slug: tilt-fka-delphia-event-contracts-api
- baseURL: https://api.tilt.now
  baseurl_source: declared
  description: The event_subjects API from Tilt, for event_subjects.
  name: Tilt Event Subjects API
  slug: tilt-fka-delphia-event-subjects-api
- baseURL: https://api.tilt.now
  baseurl_source: declared
  description: The event_types API from Tilt, for event_types.
  name: Tilt Event Types API
  slug: tilt-fka-delphia-event-types-api
- baseURL: https://api.tilt.now
  baseurl_source: declared
  description: The governance API from Tilt, for governance.
  name: Tilt Governance API
  slug: tilt-fka-delphia-governance-api
- baseURL: https://api.tilt.now
  baseurl_source: declared
  description: The index_methodologies API from Tilt, for index_methodologies.
  name: Tilt Index Methodologies API
  slug: tilt-fka-delphia-index-methodologies-api
- baseURL: https://api.tilt.now
  baseurl_source: declared
  description: The index-research API from Tilt, for index-research.
  name: Tilt Index Research API
  slug: tilt-fka-delphia-index-research-api
- baseURL: https://api.tilt.now
  baseurl_source: declared
  description: The Indexes API from Tilt, for indexes.
  name: Tilt Indexes API
  slug: tilt-fka-delphia-indexes-api
- baseURL: https://api.tilt.now
  baseurl_source: declared
  description: The internal API from Tilt, for internal.
  name: Tilt Internal API
  slug: tilt-fka-delphia-internal-api
- baseURL: https://api.tilt.now
  baseurl_source: declared
  description: The investos API from Tilt, for investos.
  name: Tilt Investos API
  slug: tilt-fka-delphia-investos-api
- baseURL: https://api.tilt.now
  baseurl_source: declared
  description: The manual_assets API from Tilt, for manual_assets.
  name: Tilt Manual Assets API
  slug: tilt-fka-delphia-manual-assets-api
- baseURL: https://tilt.io
  baseurl_source: declared
  description: The News API from Tilt, for news.
  name: Tilt News API
  slug: tilt-fka-delphia-news-api
- baseURL: https://api.tilt.now
  baseurl_source: declared
  description: The newsletter API from Tilt, for newsletter.
  name: Tilt Newsletter API
  slug: tilt-fka-delphia-newsletter-api
- baseURL: https://api.tilt.now
  baseurl_source: declared
  description: The notification_unsubscribes API from Tilt, for notification_unsubscribes.
  name: Tilt Notification Unsubscribes API
  slug: tilt-fka-delphia-notification-unsubscribes-api
- baseURL: https://api.tilt.now
  baseurl_source: declared
  description: The oauth API from Tilt, for oauth.
  name: Tilt OAuth API
  slug: tilt-fka-delphia-oauth-api
- baseURL: https://api.tilt.now
  baseurl_source: declared
  description: The org API from Tilt, for org.
  name: Tilt Org API
  slug: tilt-fka-delphia-org-api
- baseURL: https://api.tilt.now
  baseurl_source: declared
  description: The organizations API from Tilt, for organizations.
  name: Tilt Organizations API
  slug: tilt-fka-delphia-organizations-api
- baseURL: https://api.tilt.now
  baseurl_source: declared
  description: The payout API from Tilt, for payout.
  name: Tilt Payout API
  slug: tilt-fka-delphia-payout-api
- baseURL: https://api.tilt.now
  baseurl_source: declared
  description: The portfolio API from Tilt, for portfolio.
  name: Tilt Portfolio API
  slug: tilt-fka-delphia-portfolio-api
- baseURL: https://api.tilt.now
  baseurl_source: declared
  description: The prices API from Tilt, for prices.
  name: Tilt Prices API
  slug: tilt-fka-delphia-prices-api
- baseURL: https://api.tilt.now
  baseurl_source: declared
  description: The pro API from Tilt, for pro.
  name: Tilt Pro API
  slug: tilt-fka-delphia-pro-api
- baseURL: https://api.tilt.now
  baseurl_source: declared
  description: The rft API from Tilt, for rft.
  name: Tilt Rft API
  slug: tilt-fka-delphia-rft-api
- baseURL: https://tilt.io
  baseurl_source: declared
  description: The Risk API from Tilt, for risk.
  name: Tilt Risk API
  slug: tilt-fka-delphia-risk-api
- baseURL: https://api.tilt.now
  baseurl_source: declared
  description: The sanctions API from Tilt, for sanctions.
  name: Tilt Sanctions API
  slug: tilt-fka-delphia-sanctions-api
- baseURL: https://tilt.io
  baseurl_source: declared
  description: The Scenarios API from Tilt, for scenarios.
  name: Tilt Scenarios API
  slug: tilt-fka-delphia-scenarios-api
- baseURL: https://api.tilt.now
  baseurl_source: declared
  description: The security_field_values API from Tilt, for security_field_values.
  name: Tilt Security Field Values API
  slug: tilt-fka-delphia-security-field-values-api
- baseURL: https://api.tilt.now
  baseurl_source: declared
  description: The security_fields API from Tilt, for security_fields.
  name: Tilt Security Fields API
  slug: tilt-fka-delphia-security-fields-api
- baseURL: https://api.tilt.now
  baseurl_source: declared
  description: The signals API from Tilt, for signals.
  name: Tilt Signals API
  slug: tilt-fka-delphia-signals-api
- baseURL: https://api.tilt.now
  baseurl_source: declared
  description: The stripe API from Tilt, for stripe.
  name: Tilt Stripe API
  slug: tilt-fka-delphia-stripe-api
- baseURL: https://api.tilt.now
  baseurl_source: declared
  description: The subscription API from Tilt, for subscription.
  name: Tilt Subscription API
  slug: tilt-fka-delphia-subscription-api
- baseURL: https://api.tilt.now
  baseurl_source: declared
  description: The t2t API from Tilt, for t2t.
  name: Tilt T2t API
  slug: tilt-fka-delphia-t2t-api
- baseURL: https://api.tilt.now
  baseurl_source: declared
  description: The t2t_document_research API from Tilt, for t2t_document_research.
  name: Tilt T2t Document Research API
  slug: tilt-fka-delphia-t2t-document-research-api
- baseURL: https://api.tilt.now
  baseurl_source: declared
  description: The t2t_enrichment API from Tilt, for t2t_enrichment.
  name: Tilt T2t Enrichment API
  slug: tilt-fka-delphia-t2t-enrichment-api
- baseURL: https://api.tilt.now
  baseurl_source: declared
  description: The t2t_rebalance API from Tilt, for t2t_rebalance.
  name: Tilt T2t Rebalance API
  slug: tilt-fka-delphia-t2t-rebalance-api
- baseURL: https://api.tilt.now
  baseurl_source: declared
  description: The t2t_research API from Tilt, for t2t_research.
  name: Tilt T2t Research API
  slug: tilt-fka-delphia-t2t-research-api
- baseURL: https://api.tilt.now
  baseurl_source: declared
  description: The t2t_scoring API from Tilt, for t2t_scoring.
  name: Tilt T2t Scoring API
  slug: tilt-fka-delphia-t2t-scoring-api
- baseURL: https://api.tilt.now
  baseurl_source: declared
  description: The tilt API from Tilt, for tilt.
  name: Tilt Tilt API
  slug: tilt-fka-delphia-tilt-api
- baseURL: https://api.tilt.now
  baseurl_source: declared
  description: The triggers API from Tilt, for triggers.
  name: Tilt Triggers API
  slug: tilt-fka-delphia-triggers-api
- baseURL: https://api.tilt.now
  baseurl_source: declared
  description: The users API from Tilt, for users.
  name: Tilt Users API
  slug: tilt-fka-delphia-users-api
- baseURL: https://api.tilt.now
  baseurl_source: declared
  description: The .well-known API from Tilt, for .well-known.
  name: Tilt .well Known API
  slug: tilt-fka-delphia-well-known-api
- baseURL: https://tilt.io
  baseurl_source: declared
  description: The Companies API from Tilt, for companies.
  name: Tilt Companies API
  slug: tilt-fka-delphia-companies-api
- baseURL: https://api.tilt.now
  baseurl_source: declared
  description: The Health Check API from Tilt, for health check.
  name: Tilt Health Check API
  slug: tilt-fka-delphia-health-check-api
- baseURL: https://x.invalid
  baseurl_source: declared
  description: Resolve security identifiers to exact Tilt asset IDs.
  name: Tilt Tickers API
  slug: tilt-fka-delphia-tickers-api
- baseURL: https://x.invalid
  baseurl_source: declared
  description: Organization-owned Tilt projects and versions.
  name: Tilt Tilts API
  slug: tilt-fka-delphia-tilts-api
artifact_total: 90
common:
- group: auth
  title: ''
  type: Security
  url: https://tilt.now/profiles/security
- group: company
  title: ''
  type: Newsroom
  url: https://tilt.now/news/sagas
- group: start
  title: ''
  type: DeveloperPortal
  url: https://docs.tilt.now/.well-known/search?q={query}
- group: agent
  href: https://artifacts.apis.io/tilt-fka-delphia/agentic-access/tilt-fka-delphia-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/tilt-fka-delphia-agentic-access.yml
- group: operate
  href: https://artifacts.apis.io/tilt-fka-delphia/rate-limits/tilt-fka-delphia-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/tilt-fka-delphia-rate-limits.yml
- group: design
  href: https://artifacts.apis.io/tilt-fka-delphia/rules/tilt-fka-delphia-rules.yml
  title: ''
  type: Spectral
  url: rules/tilt-fka-delphia-rules.yml
- group: design
  href: https://artifacts.apis.io/tilt-fka-delphia/json-ld/tilt-fka-delphia-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/tilt-fka-delphia-context.jsonld
- group: design
  href: https://artifacts.apis.io/tilt-fka-delphia/vocabulary/tilt-fka-delphia-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/tilt-fka-delphia-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/tilt-fka-delphia/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/tilt-fka-delphia/data-model/tilt-fka-delphia-data-model.yml
  title: ''
  type: DataModel
  url: data-model/tilt-fka-delphia-data-model.yml
- group: operate
  href: https://artifacts.apis.io/tilt-fka-delphia/changelog/tilt-fka-delphia-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/tilt-fka-delphia-changelog.yml
- group: design
  href: https://artifacts.apis.io/tilt-fka-delphia/conventions/tilt-fka-delphia-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/tilt-fka-delphia-conventions.yml
- group: design
  href: https://artifacts.apis.io/tilt-fka-delphia/conventions/tilt-fka-delphia-conventions.yml
  title: ''
  type: Conventions
  url: conventions/tilt-fka-delphia-conventions.yml
- group: auth
  title: ''
  type: Compliance
  url: https://trust.tilt.io/
- group: auth
  href: https://artifacts.apis.io/tilt-fka-delphia/security/tilt-fka-delphia-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/tilt-fka-delphia-trust-center.yml
- group: design
  href: https://artifacts.apis.io/tilt-fka-delphia/lifecycle/tilt-fka-delphia-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/tilt-fka-delphia-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/tilt-fka-delphia/errors/tilt-fka-delphia-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/tilt-fka-delphia-problem-types.yml
- group: design
  href: https://artifacts.apis.io/tilt-fka-delphia/conformance/tilt-fka-delphia-conformance.yml
  title: ''
  type: Conformance
  url: conformance/tilt-fka-delphia-conformance.yml
- group: agent
  href: https://artifacts.apis.io/tilt-fka-delphia/llms/tilt-fka-delphia-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/tilt-fka-delphia-llms.txt
- group: other
  href: https://artifacts.apis.io/tilt-fka-delphia/a2a/tilt-fka-delphia-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/tilt-fka-delphia-a2a.yml
- group: build
  href: https://artifacts.apis.io/tilt-fka-delphia/mcp/tilt-fka-delphia-tool-crosswalk.yml
  title: ''
  type: X-ToolCrosswalk
  url: mcp/tilt-fka-delphia-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/tilt-fka-delphia/mcp/tilt-fka-delphia-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/tilt-fka-delphia-mcp.yml
- group: auth
  href: https://artifacts.apis.io/tilt-fka-delphia/well-known/tilt-fka-delphia-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/tilt-fka-delphia-security.txt
- group: agent
  href: https://artifacts.apis.io/tilt-fka-delphia/well-known/tilt-fka-delphia-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/tilt-fka-delphia-well-known.yml
- group: other
  href: https://artifacts.apis.io/tilt-fka-delphia/hosts/tilt-fka-delphia-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/tilt-fka-delphia-hosts.yml
- group: build
  href: https://artifacts.apis.io/tilt-fka-delphia/integrations/tilt-fka-delphia-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/tilt-fka-delphia-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/tilt-fka-delphia/vendors/tilt-fka-delphia-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/tilt-fka-delphia-vendors.yml
- group: auth
  href: https://artifacts.apis.io/tilt-fka-delphia/authentication/tilt-fka-delphia-authentication.yml
  title: ''
  type: Authentication
  url: authentication/tilt-fka-delphia-authentication.yml
- group: company
  title: ''
  type: Website
  url: https://tilt.now/
- group: auth
  href: https://artifacts.apis.io/tilt-fka-delphia/security/tilt-fka-delphia-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/tilt-fka-delphia-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/tilt-fka-delphia/security/tilt-fka-delphia-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/tilt-fka-delphia-domain-security.yml
- group: docs
  title: ''
  type: Documentation
  url: https://docs.tilt.now/
- group: docs
  title: ''
  type: APIReference
  url: https://docs.tilt.now/api-reference/endpoint/list-indexes
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.tilt.now/quick-start
- group: operate
  title: Advisor changelog
  type: ChangeLog
  url: https://docs.tilt.now/advisor/changelog
- group: operate
  title: ''
  type: StatusPage
  url: https://status.tilt.io/brokerages
- group: commercial
  title: ''
  type: TermsOfService
  url: https://tilt.now/legal/terms-of-service
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://tilt.now/legal/privacy-notice
- group: other
  title: ''
  type: DataSubjectRequest
  url: https://tilt.now/legal/privacy-notice
- group: start
  title: Tilt dashboard
  type: SignUp
  url: https://tilt.io
- group: other
  title: ''
  type: Subprocessors
  url: https://trust.tilt.io/?tab=subprocessors
- group: other
  title: ''
  type: DataResidency
  url: https://trust.tilt.io/?tab=subprocessors
created: '2026-12-24'
description: 'Tilt (formerly Delphia; tilt.io now redirects to tilt.now) builds software for investment advisors and index providers: an AI-assisted portfolio platform (Tilt Agent) for rebalancing, tax-loss harvesting, household planning and trading across custodians, Pulse market intelligence that prices news scenarios against portfolio holdings, and index construction and a Marketplace of custom indexes. Developers integrate through the Marketplace API (index levels, constituents, corporate actions, notifications), the Pulse API, a published OpenAPI schema for the wider platform, and a remote OAuth-protected MCP server that lets external agents delegate work to Tilt Agent and subscribe to account events.'
image: https://tilt.now/tilt_meta_image.png
json_schemas:
- name: ArticleFeedRequest
  property_count: 26
  slug: tilt-fka-delphia-article-feed-request
- name: ArticleFeedResponse
  property_count: 10
  slug: tilt-fka-delphia-article-feed-response
- name: ArticleScenarioResponse
  property_count: 23
  slug: tilt-fka-delphia-article-scenario-response
- name: ArticleSearchRequest
  property_count: 15
  slug: tilt-fka-delphia-article-search-request
- name: Backtest
  property_count: 4
  slug: tilt-fka-delphia-backtest
- name: CatalogInspectResponse
  property_count: 8
  slug: tilt-fka-delphia-catalog-inspect-response
- name: ConstructionApplyResult
  property_count: 14
  slug: tilt-fka-delphia-construction-apply-result
- name: PatchedPortfolioConfigWrite
  property_count: 58
  slug: tilt-fka-delphia-patched-portfolio-config-write
- name: PortfolioConfigListRead
  property_count: 69
  slug: tilt-fka-delphia-portfolio-config-list-read
- name: PortfolioConfigRead
  property_count: 69
  slug: tilt-fka-delphia-portfolio-config-read
- name: PortfolioConfigWrite
  property_count: 58
  slug: tilt-fka-delphia-portfolio-config-write
- name: ProposalEditSnapshot
  property_count: 31
  slug: tilt-fka-delphia-proposal-edit-snapshot
- name: ReportingResponse
  property_count: 20
  slug: tilt-fka-delphia-reporting-response
- name: ScenarioPortfolioRequest
  property_count: 8
  slug: tilt-fka-delphia-scenario-portfolio-request
- name: ScenarioPortfolioResponse
  property_count: 13
  slug: tilt-fka-delphia-scenario-portfolio-response
- name: TiltConstructionUpdate
  property_count: 10
  slug: tilt-fka-delphia-tilt-construction-update
- name: Tilt
  property_count: 21
  slug: tilt-fka-delphia-tilt
- name: WeightedConstituentSnapshot
  property_count: 6
  slug: tilt-fka-delphia-weighted-constituent-snapshot
jsonld:
- class_count: 120
  name: Tilt Fka Delphia Context
  property_count: 341
  slug: tilt-fka-delphia-context
layout: provider
mcp_servers:
- description: 'Remote MCP server that lets an external agent delegate work to Tilt Agent, follow and read runs, continue, cancel or close conversations, and subscribe to Tilt events delivered by webhook. Tool names '
  name: Tilt MCP Server
  slug: tilt-mcp-server
modified: '2026-12-24'
name: Tilt
nav: Providers
network: true
overview: 'Tilt publishes 5 API contracts, indexed on the [APIs.io](https://apis.io/) network as 60 APIs, including Admin API, Auth API, Backchannel API, and 57 more. Tagged areas include Company, Investment Management, Wealth Management, Index, and Portfolio Management.


  The Tilt catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Tilt''s developer surface includes changelog, authentication, documentation, API reference, getting-started guide, signup flow, and 36 more developer resources.'
plans:
- name: Tilt Plans Pricing
  plan_count: 0
  slug: tilt-fka-delphia-plans-pricing
random_paper: 8
rate_limits:
- limit_count: 1
  name: Tilt Rate Limits
  slug: tilt-fka-delphia-rate-limits
rules:
- authorship: generated
  effective_rule_count: 91
  extends:
  - spectral:oas
  name: Tilt API Rules
  rule_count: 50
  severity_counts:
    error: 32
    hint: 0
    info: 3
    warn: 15
  slug: tilt-fka-delphia-rules
score:
  band: strong
  composite: 61.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 5.07
      facet: regulatory
      mean: 15.1
      score: 48.9
      weight: 0.15
    - against: peer mean
      contribution: 2.07
      facet: upsert
      mean: 7.06
      score: 27.8
      weight: 0.1
    base: 54.53
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 61.68
  coverage:
    artifact_dirs: 26
    catalog_earned: 73.8
    catalog_earned_first_party: 8.0
    catalog_gap: 41.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 40.4
    contract_governance: 22.0
    contract_quality: 68.4
    developer_ergonomics: 50.6
    discoverability: 91.7
    operational_transparency: 57.1
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 94.9
      derived: 0
      marker_coverage: 0.0
      total: 59
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 48.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: true
    score: 27.8
security:
- kind: authentication
  name: Tilt Authentication
  slug: tilt-fka-delphia-authentication
  summary_line: apiKey/http · 5 schemes
- kind: domain-security
  name: Tilt Domain Security
  slug: tilt-fka-delphia-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Tilt Vulnerability Disclosure
  slug: tilt-fka-delphia-vulnerability-disclosure
  summary_line: security.txt · contact published
- kind: trust-center
  name: Tilt Trust Center
  slug: tilt-fka-delphia-trust-center
  summary_line: trust center published
skill_count: 2
skills:
- name: follow-index-notifications
  slug: tilt-fka-delphia-follow-index-notifications
  url: https://artifacts.apis.io/tilt-fka-delphia/skills/tilt-fka-delphia-follow-index-notifications.md
- name: read-index-data
  slug: tilt-fka-delphia-read-index-data
  url: https://artifacts.apis.io/tilt-fka-delphia/skills/tilt-fka-delphia-read-index-data.md
slug: tilt-fka-delphia
tags:
- Company
- Investment Management
- Wealth Management
- Index
- Portfolio Management
- Market Intelligence
- Fintech
- MCP
website: https://tilt.now/
---
