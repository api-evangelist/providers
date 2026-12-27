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
artifact_total: 2
common:
- group: company
  title: ''
  type: Blog
  url: https://oaknorth.co.uk/category/blog-categories/business-banking-blog-categories/
- group: company
  title: ''
  type: BlogRSS
  url: https://oaknorth.co.uk/category/blog-categories/business-banking-blog-categories/feed/
- group: auth
  href: https://artifacts.apis.io/oaknorth/security/oaknorth-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/oaknorth-vulnerability-disclosure.yml
- group: auth
  title: ''
  type: Security
  url: https://oaknorth.co.uk/responsible-disclosure-policy/
- group: auth
  href: https://artifacts.apis.io/oaknorth/security/oaknorth-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/oaknorth-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://oaknorth.co.uk
- group: company
  title: ''
  type: About
  url: https://oaknorth.co.uk/about/
- group: company
  title: ''
  type: Blog
  url: https://oaknorth.co.uk/blog/
- group: operate
  title: ''
  type: Support
  url: https://oaknorth.co.uk/contact-us/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://oaknorth.co.uk/legal/privacy-notice/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://oaknorth.co.uk/legal/
created: '2026-07-17'
description: OakNorth is a UK-based commercial bank and business-lending institution founded in 2015, providing debt financing to mid-market and lower-mid-market businesses in the UK and, through its New York team, the United States. Its products span business loans (from roughly GBP 1m to tens of millions), commercial real estate lending, commercial & industrial cash-flow financing, fund finance, and business and personal savings accounts. OakNorth is backed by the SoftBank Vision Fund. It publicly exposes no developer API, open-banking API, or developer portal; its public technical surface is limited to a HackerOne responsible-disclosure program and standard web/legal properties. This profile was enriched by the API Evangelist pipeline.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/oaknorth.png
layout: provider
modified: '2026-10-06'
name: OakNorth
nav: Providers
network: true
overview: 'OakNorth is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Fintech, Banking, Lending, and Commercial Real Estate.


  OakNorth''s developer surface includes engineering blog, support, and 9 more developer resources.'
random_paper: 30
score:
  band: minimal
  composite: 11.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.54
      facet: regulatory
      mean: 20.4
      score: 16.8
      weight: 0.15
    base: 11.58
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 11.04
  coverage:
    artifact_dirs: 6
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 17.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 7.0
    discoverability: 55.4
    operational_transparency: 9.5
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-kingdom
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
  previous_composite: 11.0
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Banking & Open Finance
    regime_id: banking_open_finance
    score: 16.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/oaknorth/oaknorth-2026-08-07T185841.png
security:
- kind: domain-security
  name: OakNorth Domain Security
  slug: oaknorth-domain-security
  summary_line: TLSv1.3 · DMARC
- kind: vulnerability-disclosure
  name: OakNorth Vulnerability Disclosure
  slug: oaknorth-vulnerability-disclosure
  summary_line: Hackerone
slug: oaknorth
tags:
- Company
- Fintech
- Banking
- Lending
- Commercial Real Estate
- Business Banking
- Savings
- SME Finance
website: https://oaknorth.co.uk
---
