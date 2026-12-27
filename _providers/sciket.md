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
    markdown_negotiation: na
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
  score: 0.0
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 1
common:
- group: company
  title: ''
  type: Website
  url: https://sciket.com
- group: operate
  title: ''
  type: Support
  url: https://www.sciket.com/faq/1
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.sciket.com/policy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.sciket.com/purchase
- group: start
  title: ''
  type: SignUp
  url: https://www.sciket.com/register
- group: start
  title: ''
  type: Login
  url: https://www.sciket.com/login
- group: company
  title: ''
  type: Blog
  url: https://www.sciket.com/blog
- group: auth
  href: https://artifacts.apis.io/sciket/security/sciket-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/sciket-domain-security.yml
- group: commercial
  href: https://artifacts.apis.io/sciket/terms/sciket-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/sciket-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/sciket/privacy/sciket-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/sciket-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/sciket/eligibility/sciket-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/sciket-eligibility.yml
created: '2026-07-17'
description: Sciket (科研市集, operated by STAREK Scientific / 勢得科研股份有限公司) is Taiwan's specialized online marketplace for scientific research and technology procurement. The platform integrates thousands of global suppliers and millions of products — laboratory consumables and glassware, instruments and equipment, chemical reagents and materials, and industrial tools and hardware — into a single digitized purchasing, sourcing, and fast-shipment service for research labs, academic institutions, quality-control teams, and manufacturers. It offers enterprise purchasing, global sourcing, PunchOut system integration, monthly invoicing, and laboratory-construction services. Sciket runs an internal storefront/API host (api.sciket.com) but does not publish a public developer API program, documentation, or SDKs. This profile was surfaced as a 500 Global portfolio company and enriched with verified identity and domain-security data.
image: https://www.sciket.com/img/jpg/og.jpg
layout: provider
modified: '2026-07-21'
name: Sciket
nav: Providers
network: true
overview: 'Sciket is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, E-Commerce, Marketplace, Scientific Research, and Laboratory Supplies.


  Sciket''s developer surface includes support, signup flow, engineering blog, and 8 more developer resources.'
random_paper: 3
score:
  band: emerging
  composite: 13.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.48
      facet: regulatory
      mean: 15.1
      score: 11.9
      weight: 0.15
    base: 13.88
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 13.4
  coverage:
    artifact_dirs: 9
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 38.3
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 7.0
    discoverability: 48.2
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - taiwan
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - greater-china
  previous_composite: 13.4
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 11.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/sciket/sciket-2026-09-02T154544.png
security:
- kind: domain-security
  name: Sciket Domain Security
  slug: sciket-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: sciket
tags:
- Company
- E-Commerce
- Marketplace
- Scientific Research
- Laboratory Supplies
- Procurement
- Taiwan
- B2B
website: https://sciket.com
---
