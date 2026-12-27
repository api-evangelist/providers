---
access_model:
  confidence: low
  gated: none
  gated_source:
  - onboarding
  label: Self-serve signup
  onboarding: self-serve
  pricing: unknown
  public: false
  source:
  - authentication
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-aware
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
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: documented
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
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 23.1
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 6
  human_in_the_loop: 0
  name: TwentyCi Agentic Access
  operation_count: 58
  slug: twentyci-agentic-access
  summary_line: 58 operations · 6 acting
api_count: 2
apis:
- baseURL: https://api.twentyci.co.uk
  baseurl_source: declared
  description: '- Partial Address Matching'
  name: TwentyCi Address Match API
  slug: twentyci-address-match-api
- baseURL: https://api.twentyci.co.uk
  baseurl_source: declared
  description: '- Agent Performance based on Sales Data - Agent Performance based on Rental Data'
  name: TwentyCi Agent Performance API
  slug: twentyci-agent-performance-api
- baseURL: https://api.twentyci.co.uk
  baseurl_source: declared
  description: Bearer-token issuance for TwentyAPI.
  name: TwentyCi Authorisation API
  slug: twentyci-authorisation-api
- baseURL: https://api.twentyci.co.uk
  baseurl_source: declared
  description: '- Obtain a List of Categories for a Property - Obtain a Specific Categories for a Property'
  name: TwentyCi Categories API
  slug: twentyci-categories-api
- baseURL: https://api.twentyci.co.uk
  baseurl_source: declared
  description: '- Property Information by Pagination - Properties Information by UPRN - Properties Details by UPRN - Recent Property Sales in the Area - Similar properties for sale in the area - Average Property Valu'
  name: TwentyCi Properties API
  slug: twentyci-properties-api
- baseURL: https://api.twentyci.co.uk
  baseurl_source: declared
  description: '- Nearby Schools by Postcode'
  name: TwentyCi Schools API
  slug: twentyci-schools-api
- baseURL: https://api.twentyci.co.uk
  baseurl_source: declared
  description: '- Local Search - National Search'
  name: TwentyCi This is Now | Retail Propensity To Buy Goods API
  slug: twentyci-this-is-now-retail-propensity-to-buy-goods-api
- baseURL: https://api.twentyci.co.uk
  baseurl_source: declared
  description: '- Obtain a Specific Trigger - Get Properties by Trigger Type - Get no UPRN Properties by Trigger Type - Trigger History'
  name: TwentyCi Trigger Information API
  slug: twentyci-trigger-information-api
- baseURL: https://api.twentyci.co.uk
  baseurl_source: declared
  description: '- New Instructions, SSTC''s and PCD''s for a Specific Timeframe'
  name: TwentyCi UK Housing Market Metrics API
  slug: twentyci-uk-housing-market-metrics-api
artifact_total: 22
collections:
- collection_type: open
  name: TwentyAPI (TwentyCi) OAuth 2.0 Token API
  slug: open-twentyci-twentyapi-oauth
- collection_type: open
  name: TwentyAPI (TwentyCi) v2
  slug: open-twentyci-twentyapi
common:
- group: agent
  href: https://artifacts.apis.io/twentyci/agentic-access/twentyci-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/twentyci-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/twentyci/security/twentyci-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/twentyci-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/twentyci/scopes/twentyci-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/twentyci-scopes.yml
- group: auth
  href: https://artifacts.apis.io/twentyci/authentication/twentyci-authentication.yml
  title: ''
  type: Authentication
  url: authentication/twentyci-authentication.yml
- group: design
  href: https://artifacts.apis.io/twentyci/vocabulary/twentyci-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/twentyci-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/twentyci/conventions/twentyci-conventions.yml
  title: ''
  type: Conventions
  url: conventions/twentyci-conventions.yml
- group: design
  href: https://artifacts.apis.io/twentyci/errors/twentyci-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/twentyci-problem-types.yml
- group: build
  href: https://artifacts.apis.io/twentyci/examples/twentyci-examples.yml
  title: ''
  type: Examples
  url: examples/twentyci-examples.yml
- group: design
  href: https://artifacts.apis.io/twentyci/data-model/twentyci-data-model.yml
  title: ''
  type: DataModel
  url: data-model/twentyci-data-model.yml
- group: design
  href: https://artifacts.apis.io/twentyci/lifecycle/twentyci-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/twentyci-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/twentyci/conformance/twentyci-conformance.yml
  title: ''
  type: Conformance
  url: conformance/twentyci-conformance.yml
- group: auth
  title: ''
  type: Compliance
  url: https://www.twentyci.co.uk/privacy-policy/
- group: build
  href: https://artifacts.apis.io/twentyci/packages/twentyci-packages.yml
  title: ''
  type: Packages
  url: packages/twentyci-packages.yml
- group: agent
  href: https://artifacts.apis.io/twentyci/mcp/twentyci-mcp.yml
  title: ''
  type: X-MCPServerCandidate
  url: mcp/twentyci-mcp.yml
- group: agent
  href: https://artifacts.apis.io/twentyci/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: agent
  href: https://artifacts.apis.io/twentyci/llms/twentyci-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/twentyci-llms.txt
- group: other
  href: https://artifacts.apis.io/twentyci/overlays/twentyci-twentyapi-overlay.yaml
  title: TwentyAPI v2 enhancements
  type: Overlay
  url: overlays/twentyci-twentyapi-overlay.yaml
- group: other
  href: https://artifacts.apis.io/twentyci/overlays/twentyci-twentyapi-oauth-overlay.yaml
  title: TwentyAPI OAuth token enhancements
  type: Overlay
  url: overlays/twentyci-twentyapi-oauth-overlay.yaml
- group: company
  title: ''
  type: Website
  url: https://www.twentyci.co.uk/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://api.twentyci.co.uk/documentation
- group: docs
  title: ''
  type: Documentation
  url: https://api.twentyci.co.uk/documentation
- group: docs
  title: ''
  type: APIReference
  url: https://api.twentyci.co.uk/documentation#properties
- group: start
  title: ''
  type: GettingStarted
  url: https://api.twentyci.co.uk/documentation#overview
- group: operate
  title: ''
  type: Contact
  url: https://www.twentyci.co.uk/contact/
- group: company
  title: ''
  type: About
  url: https://www.twentyci.co.uk/about-us/
- group: company
  title: ''
  type: Blog
  url: https://news.twentyci.co.uk/blog
- group: company
  title: ''
  type: BlogRSS
  url: https://www.twentyci.co.uk/feed/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.twentyci.co.uk/privacy-policy/
- group: other
  title: ''
  type: CookiePolicy
  url: https://www.twentyci.co.uk/cookies-policy/
- group: other
  title: ''
  type: SustainabilityPolicy
  url: https://www.twentyci.co.uk/sustainability-policy/
- group: company
  title: ''
  type: Careers
  url: https://www.twentyci.co.uk/careers/
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/twentyci/
- group: company
  title: ''
  type: Twitter
  url: https://twitter.com/TwentyCi
- group: company
  title: ''
  type: Facebook
  url: https://www.facebook.com/TwentyCi
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/twentyci
- group: other
  href: https://artifacts.apis.io/twentyci/privacy/twentyci-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/twentyci-privacy-policy.yml
created: '2026-07-26'
description: TwentyCi is a United Kingdom residential property data and home-mover intelligence company. It aggregates roughly 31.5 million UK addresses and tens of billions of data points from hundreds of primary sources into the DOMUS property database, and sells that data to estate agents, lenders, insurers, conveyancers, house builders, retailers and media agencies through the TwentyCi, TwentyEA and TwentyConvey brands. In the UK value chain it sits on the data-supply side rather than the listing side - there is no UK MLS, listings are controlled by the Rightmove and Zoopla portals, and TwentyCi is one of the private aggregators that resells transaction, valuation and home-mover signal on top of that closed market. Its API posture is honest but commercial - TwentyAPI is a genuine RESTful v2 API at https://api.twentyci.co.uk/api/v2 with a live, publicly readable documentation portal covering roughly 57 documented operations across properties, AVM valuation, transaction triggers, agent
  performance, address matching, schools, housing market metrics and retail propensity - but every endpoint returns 401 without a TwentyCi-issued OAuth 2.0 bearer token, there is no self-serve signup, no published pricing, and the specification download TwentyCi advertises at https://api.twentyci.co.uk/docs/v2/spec.json returns HTTP 404. Access is sales-led and partner-only. RESO is entirely absent - the UK has no MLS or RESO regime and TwentyCi identifies property by UPRN, the Ordnance Survey/GeoPlace Unique Property Reference Number, rather than by any RESO Universal Property Identifier.
image: https://www.twentyci.co.uk/favicon.ico
layout: provider
modified: '2026-07-26'
name: TwentyCi
nav: Providers
network: true
overview: 'TwentyCi publishes 2 API contracts, indexed on the [APIs.io](https://apis.io/) network as 9 APIs, including Address Match API, Agent Performance API, Authorisation API, and 6 more. Tagged areas include Real Estate, United Kingdom, PropTech, Property Data, and Valuation.


  The TwentyCi catalog on APIs.io includes 1 Spectral governance ruleset.


  TwentyCi''s developer surface includes authentication, code examples, documentation, API reference, getting-started guide, engineering blog, and 30 more developer resources.'
random_paper: 7
rules:
- authorship: generated
  effective_rule_count: 111
  extends:
  - spectral:oas
  name: TwentyCi API Rules
  rule_count: 70
  severity_counts:
    error: 59
    hint: 0
    info: 2
    warn: 9
  slug: twentyci-rules
scopes:
- name: TwentyCi Scopes
  scope_count: 1
  slug: twentyci-scopes
  summary_line: 1 scope · password
score:
  band: thin
  composite: 34.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.07
      facet: regulatory
      mean: 15.1
      score: 28.9
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 32.61
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 33.97
  coverage:
    artifact_dirs: 27
    catalog_earned: 46.5
    catalog_earned_first_party: 5.0
    catalog_gap: 68.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 19.1
    contract_governance: 47.0
    contract_quality: 18.5
    developer_ergonomics: 52.9
    discoverability: 73.2
    operational_transparency: 4.8
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-kingdom
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - europe
    - united-kingdom-ireland
  previous_composite: 34.0
  provenance:
    agentic_access: derived
    conformance: first-party
    contracts:
      callable: 100.0
      derived: 9
      marker_coverage: 100.0
      total: 9
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 28.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/twentyci/twentyci-2026-09-02T164620.png
security:
- kind: authentication
  name: TwentyCi Authentication
  slug: twentyci-authentication
  summary_line: oauth2 · 1 scheme
- kind: domain-security
  name: TwentyCi Domain Security
  slug: twentyci-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 6
skills:
- name: Authenticate against TwentyAPI and make a first call
  slug: twentyci-authenticate
  url: https://artifacts.apis.io/twentyci/skills/twentyci-authenticate.md
- name: Benchmark estate and letting agent brands
  slug: twentyci-benchmark-agent-brands
  url: https://artifacts.apis.io/twentyci/skills/twentyci-benchmark-agent-brands.md
- name: Enrich a property record with neighbourhood context
  slug: twentyci-enrich-a-property-record
  url: https://artifacts.apis.io/twentyci/skills/twentyci-enrich-a-property-record.md
- name: Read the UK housing market and retail propensity
  slug: twentyci-market-and-propensity
  url: https://artifacts.apis.io/twentyci/skills/twentyci-market-and-propensity.md
- name: Track home-mover triggers
  slug: twentyci-track-homemover-triggers
  url: https://artifacts.apis.io/twentyci/skills/twentyci-track-homemover-triggers.md
- name: Value a UK property with the TwentyCi AVM
  slug: twentyci-value-a-property
  url: https://artifacts.apis.io/twentyci/skills/twentyci-value-a-property.md
slug: twentyci
tags:
- Real Estate
- United Kingdom
- PropTech
- Property Data
- Valuation
- AVM
- Rentals
- Address Data
- Conveyancing
- Homemover Data
- Agent Performance
- Data as a Service
website: https://www.twentyci.co.uk/
---
