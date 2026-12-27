---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - security
  trial: false
  try_now: false
agent_readiness:
  band: human-only
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: false
    agentic_commerce: false
    auth_clarity: false
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: false
    event_surface_described: false
    idempotency: false
    markdown_negotiation: true
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: na
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 0.7
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 2
common:
- group: company
  title: ''
  type: BlogRSS
  url: https://endowus.com/insights/rss.xml
- group: company
  title: ''
  type: Website
  url: https://endowus.com
- group: company
  title: ''
  type: Blog
  url: https://endowus.com/insights
- group: operate
  title: ''
  type: Support
  url: https://webflow.endowus.com/getting-started
- group: start
  title: ''
  type: SignUp
  url: https://app.sg.endowus.com/create-account
- group: start
  title: ''
  type: Login
  url: https://app.sg.endowus.com
- group: commercial
  title: ''
  type: TermsOfService
  url: https://webflow.endowus.com/legal/terms-and-conditions
- group: auth
  title: ''
  type: Security
  url: https://endowus.com/security
- group: auth
  href: https://artifacts.apis.io/endowus/security/endowus-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/endowus-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/endowus/security/endowus-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/endowus-domain-security.yml
- group: commercial
  href: https://artifacts.apis.io/endowus/terms/endowus-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/endowus-terms-of-service.yml
created: '2026-07-17'
description: Endowus is a Singapore- and Hong Kong-based digital wealth management platform founded in 2017 by Gregory Van and Samuel Rhee. It gives retail, accredited, and private-wealth clients access to low-fee institutional share-class funds, advised and self-directed portfolios, and private-market and alternatives strategies across Cash, CPF (Central Provident Fund), and SRS (Supplementary Retirement Scheme) accounts. Its conflict-free model rebates 100% of trailer fees and fund-manager commissions to clients. Endowus is licensed by the Monetary Authority of Singapore (CMS License 101051), serves 300,000+ clients, and manages over US$10 billion in assets. It was added to the API Evangelist network as a portfolio-company lead; the company operates consumer apps but publishes no public developer API or documentation at this time.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/endowus.png
layout: provider
modified: '2026-10-06'
name: Endowus
nav: Providers
network: true
overview: 'Endowus is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Wealth Management, Fintech, Investing, and Robo-Advisor.


  Endowus'' developer surface includes engineering blog, support, signup flow, and 8 more developer resources.'
random_paper: 13
score:
  band: emerging
  composite: 13.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.29
      facet: regulatory
      mean: 15.1
      score: 17.0
      weight: 0.15
    base: 12.86
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 13.14
  coverage:
    artifact_dirs: 6
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 23.4
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 7.0
    discoverability: 55.4
    operational_transparency: 9.5
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - singapore
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - greater-china
    - southeast-asia
  previous_composite: 13.1
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 17.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/endowus/endowus-2026-07-25T213321.png
security:
- kind: domain-security
  name: Endowus Domain Security
  slug: endowus-domain-security
  summary_line: TLSv1.3 · DMARC
- kind: vulnerability-disclosure
  name: Endowus Vulnerability Disclosure
  slug: endowus-vulnerability-disclosure
  summary_line: no policy recorded
slug: endowus
tags:
- Company
- Wealth Management
- Fintech
- Investing
- Robo-Advisor
- Financial Services
- Singapore
- Hong Kong
website: https://endowus.com
---
