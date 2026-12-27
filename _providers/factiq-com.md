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
  band: agent-ready
  band_gated_from: agent-native
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: served
    cli: false
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: true
    dynamic_client_registration: true
    error_semantics: verified
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: partial
    operation_distinctiveness: mostly
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: false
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
  score: 45.1
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 48
  human_in_the_loop: 4
  name: FactIQ Agentic Access
  operation_count: 139
  slug: factiq-com-agentic-access
  summary_line: 139 operations · 48 acting · 4 human-in-the-loop
api_count: 1
apis:
- baseURL: https://api.factiq.com
  baseurl_source: declared
  description: Admin dashboard endpoints.
  name: FactIQ Admin API
  slug: factiq-com-admin-api
- baseURL: https://api.factiq.com
  baseurl_source: declared
  description: Authenticate with Google OAuth and manage access/refresh tokens.
  name: FactIQ Auth API
  slug: factiq-com-auth-api
- baseURL: https://api.factiq.com
  baseurl_source: declared
  description: Stripe webhooks and billing-related callbacks.
  name: FactIQ Billing API
  slug: factiq-com-billing-api
- baseURL: https://api.factiq.com
  baseurl_source: declared
  description: The Catalog API from FactIQ — 13 operation(s) for catalog.
  name: FactIQ Catalog API
  slug: factiq-com-catalog-api
- baseURL: https://api.factiq.com
  baseurl_source: declared
  description: The Coverage status API from FactIQ — 1 operation(s) for coverage status.
  name: FactIQ Coverage status API
  slug: factiq-com-coverage-status-api
- baseURL: https://api.factiq.com
  baseurl_source: declared
  description: The Cron Admin API from FactIQ — 5 operation(s) for cron admin.
  name: FactIQ Cron Admin API
  slug: factiq-com-cron-admin-api
- baseURL: https://api.factiq.com
  baseurl_source: declared
  description: Pre-built interactive economic dashboards (public, no auth required).
  name: FactIQ Dashboards API
  slug: factiq-com-dashboards-api
- baseURL: https://api.factiq.com
  baseurl_source: declared
  description: The Data Updates API from FactIQ — 3 operation(s) for data updates.
  name: FactIQ Data Updates API
  slug: factiq-com-data-updates-api
- baseURL: https://api.factiq.com
  baseurl_source: declared
  description: The Equities API from FactIQ — 10 operation(s) for equities.
  name: FactIQ Equities API
  slug: factiq-com-equities-api
- baseURL: https://api.factiq.com
  baseurl_source: declared
  description: The FactIQ Worker Admin API from FactIQ — 3 operation(s) for factiq worker admin.
  name: FactIQ FactIQ Worker Admin API
  slug: factiq-com-factiq-worker-admin-api
- baseURL: https://api.factiq.com
  baseurl_source: declared
  description: The GWR Dashboard API from FactIQ — 5 operation(s) for gwr dashboard.
  name: FactIQ GWR Dashboard API
  slug: factiq-com-gwr-dashboard-api
- baseURL: https://api.factiq.com
  baseurl_source: declared
  description: The MCP OAuth API from FactIQ — 6 operation(s) for mcp oauth.
  name: FactIQ MCP OAuth API
  slug: factiq-com-mcp-oauth-api
- baseURL: https://api.factiq.com
  baseurl_source: declared
  description: The SEC Anomalies Admin API from FactIQ — 2 operation(s) for sec anomalies admin.
  name: FactIQ SEC Anomalies Admin API
  slug: factiq-com-sec-anomalies-admin-api
- baseURL: https://api.factiq.com
  baseurl_source: declared
  description: Lookup time series metadata and datapoints from the curated economic datasets.
  name: FactIQ Series API
  slug: factiq-com-series-api
- baseURL: https://api.factiq.com
  baseurl_source: declared
  description: Utility endpoints that expose health and operational details.
  name: FactIQ Service API
  slug: factiq-com-service-api
- baseURL: https://api.factiq.com
  baseurl_source: declared
  description: The Shared Charts API from FactIQ — 1 operation(s) for shared charts.
  name: FactIQ Shared Charts API
  slug: factiq-com-shared-charts-api
- baseURL: https://api.factiq.com
  baseurl_source: declared
  description: The Tools API from FactIQ — 12 operation(s) for tools.
  name: FactIQ Tools API
  slug: factiq-com-tools-api
- baseURL: https://api.factiq.com
  baseurl_source: declared
  description: The Transcript Sources API from FactIQ — 1 operation(s) for transcript sources.
  name: FactIQ Transcript Sources API
  slug: factiq-com-transcript-sources-api
- baseURL: https://api.factiq.com
  baseurl_source: declared
  description: The Transcripts Admin API from FactIQ — 10 operation(s) for transcripts admin.
  name: FactIQ Transcripts Admin API
  slug: factiq-com-transcripts-admin-api
- baseURL: https://api.factiq.com
  baseurl_source: declared
  description: The Waitlist API from FactIQ — 1 operation(s) for waitlist.
  name: FactIQ Waitlist API
  slug: factiq-com-waitlist-api
- baseURL: https://api.factiq.com
  baseurl_source: declared
  description: The Workspace API from FactIQ — 13 operation(s) for workspace.
  name: FactIQ Workspace API
  slug: factiq-com-workspace-api
artifact_total: 59
common:
- group: other
  href: https://artifacts.apis.io/factiq-com/capabilities/factiq-com-capability-edges.yml
  title: FactIQ Business Capability Map
  type: CapabilityMap
  url: capabilities/factiq-com-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/factiq-com/agentic-access/factiq-com-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/factiq-com-agentic-access.yml
- group: operate
  href: https://artifacts.apis.io/factiq-com/rate-limits/factiq-com-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/factiq-com-rate-limits.yml
- group: design
  href: https://artifacts.apis.io/factiq-com/rules/factiq-com-rules.yml
  title: ''
  type: Spectral
  url: rules/factiq-com-rules.yml
- group: design
  href: https://artifacts.apis.io/factiq-com/json-ld/factiq-com-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/factiq-com-context.jsonld
- group: design
  href: https://artifacts.apis.io/factiq-com/vocabulary/factiq-com-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/factiq-com-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/factiq-com/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/factiq-com/data-model/factiq-com-data-model.yml
  title: ''
  type: DataModel
  url: data-model/factiq-com-data-model.yml
- group: auth
  href: https://artifacts.apis.io/factiq-com/authentication/factiq-com-authentication.yml
  title: ''
  type: Authentication
  url: authentication/factiq-com-authentication.yml
- group: design
  href: https://artifacts.apis.io/factiq-com/errors/factiq-com-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/factiq-com-problem-types.yml
- group: design
  href: https://artifacts.apis.io/factiq-com/conformance/factiq-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/factiq-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/factiq-com/llms/factiq-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/factiq-com-llms.txt
- group: agent
  href: https://artifacts.apis.io/factiq-com/well-known/factiq-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/factiq-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/factiq-com/hosts/factiq-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/factiq-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/factiq-com/vendors/factiq-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/factiq-com-vendors.yml
- group: other
  title: ''
  type: Leadership
  url: https://www.factiq.com/catalog/companies/united-states/TEAM
- group: start
  title: ''
  type: DeveloperPortal
  url: https://api.factiq.com<!--
- group: auth
  href: https://artifacts.apis.io/factiq-com/security/factiq-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/factiq-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.factiq.com/
- group: docs
  title: ''
  type: Documentation
  url: https://www.factiq.com/docs
- group: docs
  title: ''
  type: APIReference
  url: https://www.factiq.com/docs
- group: start
  title: ''
  type: GettingStarted
  url: https://www.factiq.com/docs
- group: company
  title: ''
  type: Blog
  url: https://www.factiq.com/blog
- group: operate
  title: ''
  type: Support
  url: https://www.factiq.com/contact
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/defog-ai
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.factiq.com/legal
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.factiq.com/privacy
- group: commercial
  href: https://artifacts.apis.io/factiq-com/terms/factiq-com-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/factiq-com-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/factiq-com/privacy/factiq-com-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/factiq-com-privacy-policy.yml
- group: commercial
  href: https://artifacts.apis.io/factiq-com/data-license/factiq-com-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/factiq-com-data-license.yml
coverage:
  detail: the company serves an API surface but requires credentials before any description of it can be read
  evidence:
  - status: null
    url: https://api.factiq.com/openapi.json
  - status: 401
    url: https://api.factiq.com/mcp
  - status: 200
    url: https://factiq.com/
  reason: partner-login
  state: gated
created: '2026-11-07'
description: FactIQ provides AI agents with a reliable data layer delivering accurate macroeconomic, market, and company financial data. By aggregating earnings call transcripts, filings, official releases, and statistical sources, FactIQ enables agents to query, compute, and generate shareable reports with full provenance. Founded by the Defog.ai team, FactIQ bridges the gap between raw public data and AI-driven analysis, ensuring units, methodologies, and revisions are consistently reconciled for trustworthy insights.
image: https://www.factiq.com/logo-512.png
json_schemas:
- name: ApiKeyCreateResponse
  property_count: 3
  slug: factiq-com-api-key-create-response
- name: ApiKeyInfo
  property_count: 3
  slug: factiq-com-api-key-info
- name: BlockUserRequest
  property_count: 1
  slug: factiq-com-block-user-request
- name: ClaimReviewIn
  property_count: 7
  slug: factiq-com-claim-review-in
- name: CompanyFilingsRequest
  property_count: 14
  slug: factiq-com-company-filings-request
- name: CompleteRequest
  property_count: 2
  slug: factiq-com-complete-request
- name: CreateCheckoutSessionRequest
  property_count: 1
  slug: factiq-com-create-checkout-session-request
- name: DataSeries
  property_count: 20
  slug: factiq-com-data-series
- name: DisclosureCurationIn
  property_count: 4
  slug: factiq-com-disclosure-curation-in
- name: EarningsRequest
  property_count: 10
  slug: factiq-com-earnings-request
- name: EmailSignupRequest
  property_count: 3
  slug: factiq-com-email-signup-request
- name: InvitationCreateRequest
  property_count: 3
  slug: factiq-com-invitation-create-request
- name: InvitationEmailRequest
  property_count: 2
  slug: factiq-com-invitation-email-request
- name: MediaRequest
  property_count: 17
  slug: factiq-com-media-request
- name: MemberInvitationCreateRequest
  property_count: 1
  slug: factiq-com-member-invitation-create-request
- name: NewsRequest
  property_count: 8
  slug: factiq-com-news-request
- name: PasskeyInfo
  property_count: 6
  slug: factiq-com-passkey-info
- name: PressurePointReviewIn
  property_count: 3
  slug: factiq-com-pressure-point-review-in
- name: RecipientRequest
  property_count: 1
  slug: factiq-com-recipient-request
- name: RegenerateRequest
  property_count: 1
  slug: factiq-com-regenerate-request
- name: RoleRequest
  property_count: 1
  slug: factiq-com-role-request
- name: SetUserPlanRequest
  property_count: 2
  slug: factiq-com-set-user-plan-request
- name: SharedChartResponse
  property_count: 14
  slug: factiq-com-shared-chart-response
- name: TokenResponse
  property_count: 6
  slug: factiq-com-token-response
- name: TopicCurationIn
  property_count: 5
  slug: factiq-com-topic-curation-in
- name: UserProfile
  property_count: 4
  slug: factiq-com-user-profile
- name: WaitlistRequest
  property_count: 3
  slug: factiq-com-waitlist-request
- name: WatchlistCreate
  property_count: 1
  slug: factiq-com-watchlist-create
- name: WatchlistItemCreate
  property_count: 2
  slug: factiq-com-watchlist-item-create
- name: Watchlist
  property_count: 6
  slug: factiq-com-watchlist
- name: WatchlistUpdate
  property_count: 2
  slug: factiq-com-watchlist-update
jsonld:
- class_count: 62
  name: Factiq Com Context
  property_count: 161
  slug: factiq-com-context
layout: provider
modified: '2026-11-07'
name: FactIQ
nav: Providers
network: true
overview: 'FactIQ publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 21 APIs, including Admin API, Auth API, Billing API, and 18 more. Tagged areas include Data, Finance, Artificial Intelligence, Economics, and Analytics.


  The FactIQ catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  FactIQ''s developer surface includes authentication, documentation, API reference, getting-started guide, engineering blog, support, and 24 more developer resources.'
random_paper: 36
rate_limits:
- limit_count: 2
  name: FactIQ Rate Limits
  slug: factiq-com-rate-limits
rules:
- authorship: generated
  effective_rule_count: 95
  extends:
  - spectral:oas
  name: FactIQ API Rules
  rule_count: 54
  severity_counts:
    error: 45
    hint: 0
    info: 3
    warn: 6
  slug: factiq-com-rules
score:
  band: developing
  composite: 48.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.49
      facet: regulatory
      mean: 15.1
      score: 18.4
      weight: 0.15
    - against: peer mean
      contribution: 1.51
      facet: upsert
      mean: 7.06
      score: 22.2
      weight: 0.1
    base: 46.53
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 48.54
  coverage:
    artifact_dirs: 36
    catalog_earned: 70.8
    catalog_earned_first_party: 8.0
    catalog_gap: 44.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 27.7
    contract_governance: 22.0
    contract_quality: 65.1
    developer_ergonomics: 57.4
    discoverability: 75.0
    operational_transparency: 23.8
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 48.5
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 0.0
      derived: 0
      marker_coverage: 0.0
      total: 21
    mcp: derived
    skills: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 18.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 22.2
security:
- kind: authentication
  name: FactIQ Authentication
  slug: factiq-com-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: FactIQ Domain Security
  slug: factiq-com-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 1
skills:
- name: get-series
  slug: factiq-com-get-series
  url: https://artifacts.apis.io/factiq-com/skills/factiq-com-get-series.md
slug: factiq-com
tags:
- Data
- Finance
- Artificial Intelligence
- Economics
- Analytics
website: https://www.factiq.com/
---
