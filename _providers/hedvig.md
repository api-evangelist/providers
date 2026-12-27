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
  href: https://artifacts.apis.io/hedvig/security/hedvig-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/hedvig-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://hedvig.com
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/HedvigInsurance
- group: company
  title: ''
  type: Blog
  url: https://www.hedvig.com/se/blogg
- group: operate
  title: ''
  type: Support
  url: https://www.hedvig.com/se/hjalp/faq
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.hedvig.com/se/hjalp/villkor
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.hedvig.com/se/hedvig/personuppgifter
- group: other
  href: https://artifacts.apis.io/hedvig/privacy/hedvig-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/hedvig-privacy-policy.yml
created: '2026-07-17'
description: Hedvig is a Swedish insurtech offering mobile-first digital insurance to consumers, with more than 200,000 customers managing policies and reporting claims through its app. Products span home and apartment (hemförsäkring), villa, car, pet (dog and cat), accident, student, and travel insurance, with in-app chat support and fast digital claims. Backed by Anthemis and Obvious Ventures, Hedvig operates a consumer app over internal APIs and publishes no public developer API surface; this network profile captures the company identity, public web properties, and domain security posture.
image: https://assets.hedvig.com/f/165473/1500x1500/93bd48e18f/bil-baklucka-solrosor.jpg
layout: provider
modified: '2026-07-19'
name: Hedvig
nav: Providers
network: true
overview: 'Hedvig is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Insurtech, Insurance, Sweden, and Consumer.


  Hedvig''s developer surface includes engineering blog, support, and 6 more developer resources.'
random_paper: 31
score:
  band: minimal
  composite: 10.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.04
      facet: regulatory
      mean: 16.6
      score: 9.7
      weight: 0.15
    base: 11.1
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 10.07
  coverage:
    artifact_dirs: 6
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
    developer_ergonomics: 7.0
    discoverability: 48.2
    operational_transparency: 4.8
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - sweden
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - europe
    - nordics
  previous_composite: 10.1
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Insurance
    regime_id: insurance
    score: 9.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/hedvig/hedvig-2026-07-25T220904.png
security:
- kind: domain-security
  name: Hedvig Domain Security
  slug: hedvig-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: hedvig
tags:
- Company
- Insurtech
- Insurance
- Sweden
- Consumer
- Mobile
- Home Insurance
- Pet Insurance
website: https://hedvig.com
---
