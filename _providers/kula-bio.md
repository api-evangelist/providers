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
- group: auth
  href: https://artifacts.apis.io/kula-bio/security/kula-bio-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/kula-bio-domain-security.yml
- group: agent
  href: https://artifacts.apis.io/kula-bio/llms/kula-bio-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/kula-bio-llms.txt
- group: company
  title: ''
  type: Website
  url: https://www.kulabio.com/
- group: company
  title: ''
  type: About
  url: https://www.kulabio.com/about
- group: company
  title: ''
  type: Blog
  url: https://www.kulabio.com/news
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.kulabio.com/terms-conditions
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.kulabio.com/privacy
- group: operate
  title: ''
  type: Contact
  url: https://www.kulabio.com/contact
- group: other
  title: ''
  type: Product
  url: https://www.kulabio.com/product
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/kulabio
- group: other
  href: https://artifacts.apis.io/kula-bio/privacy/kula-bio-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/kula-bio-privacy-policy.yml
coverage:
  checked: '2026-08-23'
  detail: Kula Bio manufactures Kula-N, a physical nitrogen-fixing microbial biofertilizer sold to growers through agronomic distribution; its entire web presence is an eight-page Webflow marketing site with no developer, docs, or api subdomain in DNS, and every contract-discovery path probed on www.kulabio.com (/openapi.json, /graphql, /llms.txt, /.well-known/agent-card.json) returned a clean 404.
  evidence:
  - status: 200
    url: https://www.kulabio.com/
  - status: 404
    url: https://www.kulabio.com/openapi.json
  - status: 404
    url: https://www.kulabio.com/graphql
  - status: 404
    url: https://www.kulabio.com/llms.txt
  - status: 404
    url: https://www.kulabio.com/.well-known/agent-card.json
  - status: 404
    url: https://api.github.com/orgs/kulabio
  reason: not-a-software-company
  state: none
created: '2026-08-23'
description: Kula Bio is an agricultural biotechnology company headquartered in Natick, Massachusetts that manufactures Kula-N, a nitrogen-fixing microbial biofertilizer built on the bacterium Xanthobacter autotrophicus. The company's process, originating in Dr. Dan Nocera's research, "supercharges" the microbe with renewable energy so it fixes atmospheric nitrogen at the root zone, letting growers replace a portion of synthetic nitrogen while cutting the greenhouse-gas footprint of the applied product. Kula Bio sells a liquid formulation and, since February 2026, a Soluble Powder (SP) line, serving produce and row-crop growers through agronomic distribution rather than through software. It raised a $50M Series A led by Lowercarbon Capital and was named to TIME's list of America's Top GreenTech Companies of 2026. Kula Bio publishes no developer program, API, SDK, or machine-readable contract of any kind; this profile records that measured absence alongside its verified public corporate surface.
image: https://cdn.prod.website-files.com/669e8de72476f4b31efa3737/669e8de72476f4b31efa375a_kb-logo.svg
layout: provider
modified: '2026-08-23'
name: Kula Bio
nav: Providers
network: true
overview: 'Kula Bio is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Agriculture, AgTech, Biotechnology, and Fertilizer.


  Kula Bio''s developer surface includes engineering blog and 10 more developer resources.'
random_paper: 28
score:
  band: minimal
  composite: 8.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.66
      facet: regulatory
      mean: 15.1
      score: 10.7
      weight: 0.15
    base: 9.54
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 8.88
  coverage:
    artifact_dirs: 8
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 21.3
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 2.3
    discoverability: 48.2
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-states
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - north-america
  previous_composite: 8.9
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 10.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/kula-bio/kula-bio-2026-09-02T150201.png
security:
- kind: domain-security
  name: Kula Bio Domain Security
  slug: kula-bio-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: kula-bio
tags:
- Company
- Agriculture
- AgTech
- Biotechnology
- Fertilizer
- Sustainability
- Climate
- Manufacturing
website: https://www.kulabio.com/
---
