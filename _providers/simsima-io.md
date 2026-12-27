---
access_model:
  confidence: high
  gated: none
  gated_source:
  - onboarding
  label: Free · Self-serve signup
  onboarding: self-serve
  pricing: free
  public: false
  source:
  - plans
  - authentication
  - rate-limits
  - security
  trial: false
  try_now: true
agent_readiness:
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: partial
    agentic_access: false
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: signal
    delegated_identity: served
    dns_aid_index: true
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: false
    event_surface_described: false
    idempotency: false
    markdown_negotiation: true
    mcp_registry_listing: na
    mcp_server: documented
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: na
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 27.2
  scored_at: '2026-12-26'
api_count: 2
apis:
- description: Free developer API for the Simsima eSIM Price Index, a daily-updated dataset of median prepaid travel eSIM price per GB across leading providers and 214 ranked countries. The summary and CSV/JSON expo
  name: Simsima eSIM Price Index API
  slug: esim-price-index-api
- description: Public, no-auth Model Context Protocol server (Streamable HTTP) that lets AI assistants browse Simsima eSIM destinations and plans. The provider documents read-only tools list_destinations, search_pla
  name: Simsima MCP Server
  slug: mcp-server
artifact_total: 7
common:
- group: build
  href: https://artifacts.apis.io/simsima-io/integrations/simsima-io-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/simsima-io-integration-edges.yml
- group: operate
  href: https://artifacts.apis.io/simsima-io/rate-limits/simsima-io-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/simsima-io-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/simsima-io/plans/simsima-io-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/simsima-io-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/simsima-io/conventions/simsima-io-conventions.yml
  title: ''
  type: Conventions
  url: conventions/simsima-io-conventions.yml
- group: auth
  href: https://artifacts.apis.io/simsima-io/authentication/simsima-io-authentication.yml
  title: ''
  type: Authentication
  url: authentication/simsima-io-authentication.yml
- group: design
  href: https://artifacts.apis.io/simsima-io/lifecycle/simsima-io-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/simsima-io-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/simsima-io/conformance/simsima-io-conformance.yml
  title: ''
  type: Conformance
  url: conformance/simsima-io-conformance.yml
- group: agent
  href: https://artifacts.apis.io/simsima-io/llms/simsima-io-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/simsima-io-llms.txt
- group: agent
  href: https://artifacts.apis.io/simsima-io/mcp/simsima-io-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/simsima-io-mcp.yml
- group: agent
  href: https://artifacts.apis.io/simsima-io/well-known/simsima-io-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/simsima-io-well-known.yml
- group: other
  href: https://artifacts.apis.io/simsima-io/hosts/simsima-io-hosts.yml
  title: ''
  type: Hosts
  url: hosts/simsima-io-hosts.yml
- group: other
  href: https://artifacts.apis.io/simsima-io/vendors/simsima-io-vendors.yml
  title: ''
  type: Vendors
  url: vendors/simsima-io-vendors.yml
- group: auth
  href: https://artifacts.apis.io/simsima-io/security/simsima-io-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/simsima-io-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://simsima.io/
- group: docs
  title: ''
  type: Documentation
  url: https://simsima.io/en/esim-price-index/data
- group: start
  title: ''
  type: GettingStarted
  url: https://simsima.io/en/help/getting-started/why-simsima
- group: operate
  title: ''
  type: HelpCenter
  url: https://simsima.io/en/help
- group: company
  title: ''
  type: Blog
  url: https://simsima.io/en/blog
- group: company
  title: ''
  type: AboutUs
  url: https://simsima.io/en/about-us
- group: commercial
  title: ''
  type: TermsOfService
  url: https://simsima.io/en/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://simsima.io/en/privacy
- group: agent
  title: ''
  type: LLMsTxt
  url: https://simsima.io/llms.txt
- group: other
  title: ''
  type: AgentCatalog
  url: https://simsima.io/en/agent/catalog
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/simsima/
- group: agent
  title: Agent Skills Index
  type: AgentSkills
  url: https://simsima.io/.well-known/agent-skills/index.json
created: '2026-11-25'
description: Simsima is a Barcelona-based travel eSIM marketplace selling prepaid, data-only eSIM plans for 190+ countries (local, regional and global plans, plus multi-country Trip Packs), installed via a one-tap Smart Link or QR code with no app, ID or KYC required, and also offered as iPhone and Android apps. For developers and AI agents it publishes the open eSIM Price Index dataset with a free developer API (keyless summary/export endpoints and an X-API-Key depth tier), a machine-readable plan catalog feed, and a public read-only MCP server (mcp.simsima.io). Per its Terms, the business is operated by Dimitri MORVAN BRAHIM trading as Simsima, Barcelona, Spain.
image: https://simsima.io/og-image-en.jpg
layout: provider
mcp_servers:
- description: Official public, read-only remote MCP server for the Simsima travel eSIM catalog (destinations, plans, coverage, recommendations, and links to plan pages on simsima.io where purchase happens). Documen
  name: Simsima MCP Server
  slug: simsima-mcp-server
modified: '2026-11-25'
name: Simsima
nav: Providers
network: true
overview: 'Simsima is listed with 2 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Company, eSIM, Travel, Mobile Data, and Telecommunications.


  Simsima''s developer surface includes authentication, documentation, getting-started guide, engineering blog, and 21 more developer resources.'
plans:
- name: Simsima Plans Pricing
  plan_count: 2
  slug: simsima-io-plans-pricing
random_paper: 16
rate_limits:
- limit_count: 1
  name: Simsima Rate Limits
  slug: simsima-io-rate-limits
score:
  band: thin
  composite: 29.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.51
      facet: regulatory
      mean: 20.4
      score: 17.0
      weight: 0.15
    base: 29.74
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 29.23
  coverage:
    artifact_dirs: 17
    catalog_earned: 53.0
    catalog_earned_first_party: 16.0
    catalog_gap: 62.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 34.0
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 45.8
    discoverability: 85.0
    operational_transparency: 23.8
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - spain
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - europe
    - france-iberia
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 29.2
  provenance:
    conformance: first-party
    mcp: first-party
  regulatory:
    applies: true
    matched_via: tags
    regime: Telecommunications
    regime_id: telecommunications
    score: 17.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: Simsima Authentication
  slug: simsima-io-authentication
  summary_line: 2 schemes
- kind: domain-security
  name: Simsima Domain Security
  slug: simsima-io-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
slug: simsima-io
tags:
- Company
- eSIM
- Travel
- Mobile Data
- Telecommunications
- Open Data
- MCP
website: https://simsima.io/
---
