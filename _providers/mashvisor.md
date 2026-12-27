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
  - sandbox
  trial: false
  try_now: false
agent_readiness:
  band: agent-ready
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: bearer
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: na
    dynamic_client_registration: false
    error_semantics: verified
    event_surface_described: false
    idempotency: na
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: na
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 33.7
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 0
  human_in_the_loop: 0
  name: Mashvisor Agentic Access
  operation_count: 28
  slug: mashvisor-agentic-access
  summary_line: 28 operations
api_count: 1
apis:
- baseURL: https://api.mashvisor.com/v1.1
  baseurl_source: declared
  description: ROI, investment breakdowns, and rental performance
  name: Mashvisor Investment Analysis API
  slug: mashvisor-investment-analysis-api
- baseURL: https://api.mashvisor.com/v1.1
  baseurl_source: declared
  description: Property records, images, taxing, transactions, estimates
  name: Mashvisor Property Info API
  slug: mashvisor-property-info-api
- baseURL: https://api.mashvisor.com/v1.1
  baseurl_source: declared
  description: Traditional and Airbnb rental-rate estimates
  name: Mashvisor Rental Rates API
  slug: mashvisor-rental-rates-api
- baseURL: https://api.mashvisor.com/v1.1
  baseurl_source: declared
  description: City, neighborhood, and listing search
  name: Mashvisor Search API
  slug: mashvisor-search-api
- baseURL: https://api.mashvisor.com/v1.1
  baseurl_source: declared
  description: Market trends and heatmaps
  name: Mashvisor Trends API
  slug: mashvisor-trends-api
artifact_total: 16
collections:
- collection_type: open
  name: Mashvisor Data Investment Analysis API
  slug: open-mashvisor-investment-analysis-api
- collection_type: open
  name: Mashvisor Data Investment Analysis Property Info API
  slug: open-mashvisor-property-info-api
- collection_type: open
  name: Mashvisor Data Investment Analysis Rental Rates API
  slug: open-mashvisor-rental-rates-api
- collection_type: open
  name: Mashvisor Data Investment Analysis Search API
  slug: open-mashvisor-search-api
- collection_type: open
  name: Mashvisor Data Investment Analysis Trends API
  slug: open-mashvisor-trends-api
common:
- group: company
  title: ''
  type: BlogRSS
  url: https://www.mashvisor.com/blog/feed/
- group: other
  href: https://artifacts.apis.io/mashvisor/overlays/mashvisor-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/mashvisor-overlay.yaml
- group: company
  title: ''
  type: Website
  url: https://mashvisor.com
- group: docs
  title: ''
  type: Documentation
  url: https://www.mashvisor.com/api-doc-v2
- group: docs
  title: ''
  type: APIReference
  url: https://www.mashvisor.com/api-doc-v2
- group: start
  title: ''
  type: GettingStarted
  url: https://www.mashvisor.com/api-doc-v2/authentication
- group: commercial
  title: ''
  type: Pricing
  url: https://www.mashvisor.com/api-plans
- group: start
  title: ''
  type: SignUp
  url: https://www.mashvisor.com/explore/profile/developers?api-trial=true
- group: company
  title: ''
  type: Blog
  url: https://www.mashvisor.com/blog/
- group: operate
  title: ''
  type: Support
  url: https://www.mashvisor.com/contact-us/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.mashvisor.com/terms-of-use/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.mashvisor.com/privacy-policy/
- group: auth
  href: https://artifacts.apis.io/mashvisor/authentication/mashvisor-authentication.yml
  title: ''
  type: Authentication
  url: authentication/mashvisor-authentication.yml
- group: agent
  href: https://artifacts.apis.io/mashvisor/agentic-access/mashvisor-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/mashvisor-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/mashvisor/security/mashvisor-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/mashvisor-domain-security.yml
- group: design
  href: https://artifacts.apis.io/mashvisor/conventions/mashvisor-conventions.yml
  title: ''
  type: Conventions
  url: conventions/mashvisor-conventions.yml
- group: design
  href: https://artifacts.apis.io/mashvisor/errors/mashvisor-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/mashvisor-problem-types.yml
- group: design
  href: https://artifacts.apis.io/mashvisor/lifecycle/mashvisor-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/mashvisor-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/mashvisor/conformance/mashvisor-conformance.yml
  title: ''
  type: Conformance
  url: conformance/mashvisor-conformance.yml
- group: design
  href: https://artifacts.apis.io/mashvisor/data-model/mashvisor-data-model.yml
  title: ''
  type: DataModel
  url: data-model/mashvisor-data-model.yml
- group: start
  href: https://artifacts.apis.io/mashvisor/sandbox/mashvisor-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/mashvisor-sandbox.yml
- group: agent
  href: https://artifacts.apis.io/mashvisor/mcp/mashvisor-mcp.yml
  title: ''
  type: X-MCPServerCandidate
  url: mcp/mashvisor-mcp.yml
- group: agent
  href: https://artifacts.apis.io/mashvisor/llms/mashvisor-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/mashvisor-llms.txt
- group: agent
  href: https://artifacts.apis.io/mashvisor/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: other
  href: https://artifacts.apis.io/mashvisor/privacy/mashvisor-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/mashvisor-privacy-policy.yml
created: '2026-07-17'
description: Mashvisor is a real estate investment analytics platform for the US housing market. Its Data API gives investors, agents, property managers, and developers programmatic access to short-term (Airbnb) and long-term (traditional) rental performance, MLS listings and property records, neighborhood and city analytics, rental-rate estimates, investment ROI and cash-flow breakdowns, predictive scores, and market trends. All API operations are read-only GET requests authenticated with an x-api-key header and scoped by US state; responses are JSON. Plans range from a free developer trial to Enterprise. Mashvisor was surfaced as a 500 Global portfolio company and enriched by the API Evangelist pipeline from its public developer documentation.
image: https://www.mashvisor.com/favicon-32x32.png
layout: provider
modified: '2026-10-06'
name: Mashvisor
nav: Providers
network: true
overview: 'Mashvisor publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 5 APIs, including Investment Analysis API, Property Info API, Rental Rates API, and 2 more. Tagged areas include Company, Real Estate, Property Data, Analytics, and Rentals.


  The Mashvisor catalog on APIs.io includes 1 Spectral governance ruleset.


  Mashvisor''s developer surface includes documentation, API reference, getting-started guide, pricing, signup flow, engineering blog, support, and 18 more developer resources.'
random_paper: 28
rules:
- authorship: generated
  effective_rule_count: 105
  extends:
  - spectral:oas
  name: Mashvisor API Rules
  rule_count: 64
  severity_counts:
    error: 62
    hint: 0
    info: 1
    warn: 1
  slug: mashvisor-rules
score:
  band: thin
  composite: 37.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.15
      facet: regulatory
      mean: 15.1
      score: 16.1
      weight: 0.15
    base: 37.43
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 37.58
  coverage:
    artifact_dirs: 27
    catalog_earned: 41.5
    catalog_earned_first_party: 0.0
    catalog_gap: 73.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 23.4
    contract_governance: 18.2
    contract_quality: 63.7
    developer_ergonomics: 36.6
    discoverability: 73.2
    operational_transparency: 0.0
  previous_composite: 37.6
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 100.0
      total: 5
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 16.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: this provider''s published contracts declare no write operations, and a read-only API cannot create-or-update. Excluded from the denominator, not zeroed.'
    reason: read_only
screenshot: https://apis.io/screenshots/mashvisor/mashvisor-2026-07-25T230328.png
security:
- kind: authentication
  name: Mashvisor Authentication
  slug: mashvisor-authentication
  summary_line: apiKey · 1 scheme
- kind: domain-security
  name: Mashvisor Domain Security
  slug: mashvisor-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 2
skills:
- name: Analyze a property investment with Mashvisor
  slug: mashvisor-analyze-property-investment
  url: https://artifacts.apis.io/mashvisor/skills/mashvisor-analyze-property-investment.md
- name: Scout a rental market with Mashvisor
  slug: mashvisor-scout-rental-market
  url: https://artifacts.apis.io/mashvisor/skills/mashvisor-scout-rental-market.md
slug: mashvisor
tags:
- Company
- Real Estate
- Property Data
- Analytics
- Rentals
- Airbnb
- Investment
- MLS
- Housing
website: https://mashvisor.com
---
