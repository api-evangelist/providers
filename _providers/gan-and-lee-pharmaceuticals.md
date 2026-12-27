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
  href: https://artifacts.apis.io/gan-and-lee-pharmaceuticals/security/gan-and-lee-pharmaceuticals-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/gan-and-lee-pharmaceuticals-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://ganlee.com
- group: operate
  title: ''
  type: Support
  url: https://ganlee.com/contact.html
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://ganlee.com/privacy.html
- group: commercial
  title: ''
  type: TermsOfService
  url: https://ganlee.com/statement.html
created: '2026-07-17'
description: 'Gan & Lee Pharmaceuticals (Shanghai Stock Exchange: 603087) is a Chinese biopharmaceutical company founded in 1998, specializing in the research, development, production, and commercialization of recombinant insulin analogs and injection devices for diabetes care, alongside a growing oncology pipeline and medical devices. Its products, including insulin glargine injections and prefilled pen injectors, are marketed across 23 countries with 19 products launched globally and clinical trials running in 10 countries. Gan & Lee does not currently publish a public developer API, SDK, or developer portal; this API Evangelist profile tracks the company''s public web presence and domain security posture.'
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/gan-and-lee-pharmaceuticals.png
layout: provider
modified: '2026-07-19'
name: Gan & Lee Pharmaceuticals
nav: Providers
network: true
overview: 'Gan & Lee Pharmaceuticals is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Pharmaceuticals, Diabetes, Insulin, and Oncology.


  Gan & Lee Pharmaceuticals'' developer surface includes support and 4 more developer resources.'
random_paper: 12
score:
  band: minimal
  composite: 3.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.41
      facet: regulatory
      mean: 12.1
      score: 2.7
      weight: 0.15
    base: 4.82
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 3.41
  coverage:
    artifact_dirs: 4
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 0.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 48.2
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - china
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - greater-china
  previous_composite: 3.4
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 2.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/gan-and-lee-pharmaceuticals/gan-and-lee-pharmaceuticals-2026-07-25T215436.png
security:
- kind: domain-security
  name: Gan & Lee Pharmaceuticals Domain Security
  slug: gan-and-lee-pharmaceuticals-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: gan-and-lee-pharmaceuticals
tags:
- Company
- Pharmaceuticals
- Diabetes
- Insulin
- Oncology
- Biotechnology
- Medical Devices
- Healthcare
- China
website: https://ganlee.com
---
