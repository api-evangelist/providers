---
access_model:
  confidence: medium
  label: Gated
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - https://help.spate.nyc/en/article/api-overview
  - https://www.spate.nyc/pricing
  trial: false
  try_now: false
agent_readiness:
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: false
    agentic_commerce: false
    auth_clarity: bearer
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: documented
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: verified
    mcp_tool_quality: three_quarters
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: na
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 18.9
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: The Spate API surface is reached at api.spate.nyc. Its only publicly discoverable contract is a remote Model Context Protocol server at https://api.spate.nyc/mcp, which answers anonymous initialize an
  name: Spate API
  slug: spate-api
artifact_total: 11
common:
- group: company
  title: ''
  type: Website
  url: https://spate.nyc
- group: company
  title: ''
  type: About
  url: https://www.spate.nyc/company
- group: company
  title: ''
  type: Blog
  url: https://www.spate.nyc/resources/blog
- group: operate
  title: ''
  type: HelpCenter
  url: https://help.spate.nyc/en
- group: docs
  title: ''
  type: Documentation
  url: https://help.spate.nyc/en/article/api-overview
- group: commercial
  title: ''
  type: Pricing
  url: https://www.spate.nyc/pricing
- group: start
  title: ''
  type: SignUp
  url: https://www.spate.nyc/trial
- group: start
  title: ''
  type: Login
  url: https://app.spate.nyc
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.spate.nyc/terms-of-service
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.spate.nyc/privacy-policy
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/SPATENYC
- group: operate
  title: ''
  type: StatusPage
  url: https://status.spate.nyc/
- group: operate
  title: ''
  type: SLA
  url: https://help.spate.nyc/en/article/sla-service-level-agreement
- group: agent
  href: https://artifacts.apis.io/spate/mcp/spate-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/spate-mcp.yml
- group: auth
  href: https://artifacts.apis.io/spate/authentication/spate-authentication.yml
  title: ''
  type: Authentication
  url: authentication/spate-authentication.yml
- group: auth
  href: https://artifacts.apis.io/spate/scopes/spate-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/spate-scopes.yml
- group: agent
  href: https://artifacts.apis.io/spate/well-known/spate-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/spate-well-known.yml
- group: agent
  href: https://artifacts.apis.io/spate/llms/spate-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/spate-llms.txt
- group: design
  href: https://artifacts.apis.io/spate/conformance/spate-conformance.yml
  title: ''
  type: Conformance
  url: conformance/spate-conformance.yml
- group: auth
  href: https://artifacts.apis.io/spate/security/spate-trust-center.yml
  title: ''
  type: Compliance
  url: security/spate-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/spate/security/spate-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/spate-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/spate/security/spate-vulnerability-disclosure.yml
  title: ''
  type: Security
  url: security/spate-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/spate/security/spate-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/spate-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/spate/security/spate-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/spate-domain-security.yml
- group: design
  href: https://artifacts.apis.io/spate/errors/spate-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/spate-problem-types.yml
- group: design
  href: https://artifacts.apis.io/spate/conventions/spate-conventions.yml
  title: ''
  type: Conventions
  url: conventions/spate-conventions.yml
- group: design
  href: https://artifacts.apis.io/spate/data-model/spate-data-model.yml
  title: ''
  type: DataModel
  url: data-model/spate-data-model.yml
- group: design
  href: https://artifacts.apis.io/spate/lifecycle/spate-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/spate-lifecycle.yml
- group: commercial
  href: https://artifacts.apis.io/spate/plans/spate-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/spate-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/spate/rate-limits/spate-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/spate-rate-limits.yml
- group: agent
  href: https://artifacts.apis.io/spate/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: commercial
  href: https://artifacts.apis.io/spate/terms/spate-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/spate-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/spate/privacy/spate-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/spate-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/spate/compliance/spate-compliance.yml
  title: ''
  type: Attestations
  url: compliance/spate-compliance.yml
- group: other
  href: https://artifacts.apis.io/spate/eligibility/spate-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/spate-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/spate/data-license/spate-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/spate-data-license.yml
created: '2026-07-17'
description: 'Spate is an AI-powered consumer trend forecasting and market intelligence platform for beauty, wellness, and food and beverage brands. It analyzes hundreds of billions of search signals and hundreds of millions of social posts across TikTok, Instagram, Reddit, and Google to predict emerging trends, benchmark competitors, surface whitespace opportunities, and track viral content and sentiment. Used by 200+ brands including Sephora, L''Oreal, P&G, Unilever, and e.l.f. Beauty across marketing, R&D, sales, and retail teams. Spate operates a live remote Model Context Protocol server at https://api.spate.nyc/mcp that exposes four trend-intelligence tools to AI agents, plus a sales-provisioned Brand Data and Trend Data API sold as a subscription add-on. Neither surface has a published OpenAPI, developer portal, SDK, or self-serve API key: Spate states that API integrations are manually configured by its technical team.'
image: https://cdn.prod.website-files.com/687007b9a91ba29ace417424/68f11383d3f1743e47db90d4_OGImage.png
layout: provider
mcp_servers:
- description: Spate operates a live, remote Model Context Protocol server at https://api.spate.nyc/mcp that exposes its consumer trend intelligence — the Spate popularity index, TikTok and Reddit time series, categ
  name: Spate MCP Server
  slug: spate-api
modified: '2026-08-13'
name: Spate
nav: Providers
network: true
overview: 'Spate is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Enterprise Saas, Market Intelligence, Trend Forecasting, and Consumer Insights.


  Spate''s developer surface includes engineering blog, documentation, pricing, signup flow, authentication, and 31 more developer resources.'
plans:
- name: Spate Plans Pricing
  plan_count: 0
  slug: spate-plans-pricing
random_paper: 21
rate_limits:
- limit_count: 0
  name: Spate Rate Limits
  slug: spate-rate-limits
scopes:
- name: Spate Scopes
  scope_count: 1
  slug: spate-scopes
  summary_line: 1 scope
score:
  band: thin
  composite: 36.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 4.45
      facet: regulatory
      mean: 15.1
      score: 44.8
      weight: 0.15
    base: 32.23
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 36.69
  coverage:
    artifact_dirs: 24
    catalog_earned: 37.0
    catalog_earned_first_party: 0.0
    catalog_gap: 78.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 66.0
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 29.7
    discoverability: 75.0
    operational_transparency: 26.2
  previous_composite: 36.7
  provenance:
    conformance: first-party
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 44.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/spate/spate-2026-09-02T160345.png
security:
- kind: authentication
  name: Spate Authentication
  slug: spate-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: Spate Domain Security
  slug: spate-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Spate Vulnerability Disclosure
  slug: spate-vulnerability-disclosure
  summary_line: Hackerone
- kind: trust-center
  name: Spate Trust Center
  slug: spate-trust-center
  summary_line: SOC 2, GDPR
skill_count: 2
skills:
- name: spate-category-trend-discovery
  slug: spate-category-trend-discovery
  url: https://artifacts.apis.io/spate/skills/spate-category-trend-discovery.md
- name: spate-trend-trajectory-and-adjacency
  slug: spate-trend-trajectory-and-adjacency
  url: https://artifacts.apis.io/spate/skills/spate-trend-trajectory-and-adjacency.md
slug: spate
tags:
- Company
- Enterprise Saas
- Market Intelligence
- Trend Forecasting
- Consumer Insights
- Social Listening
- Analytics
- Beauty
- MCP
- AI Agents
- Trend Data
- Consumer Packaged Goods
website: https://spate.nyc
---
