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
- group: other
  href: https://artifacts.apis.io/brii-biosciences/hosts/brii-biosciences-hosts.yml
  title: ''
  type: Hosts
  url: hosts/brii-biosciences-hosts.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.briibio.com/en/terms-of-use/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.briibio.com/en/privacy-statement/
- group: other
  title: ''
  type: Leadership
  url: https://www.briibio.com/en/company/leadership/
- group: auth
  href: https://artifacts.apis.io/brii-biosciences/security/brii-biosciences-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/brii-biosciences-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.briibio.com
- group: commercial
  href: https://artifacts.apis.io/brii-biosciences/terms/brii-biosciences-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/brii-biosciences-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/brii-biosciences/privacy/brii-biosciences-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/brii-biosciences-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/brii-biosciences/eligibility/brii-biosciences-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/brii-biosciences-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/brii-biosciences/data-license/brii-biosciences-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/brii-biosciences-data-license.yml
coverage:
  detail: the company publishes no developer documentation host and no machine-readable contract on its own domain
  evidence:
  - status: 200
    url: https://www.briibio.com
  - status: 403
    url: https://forgeglobal.com/brii-biosciences_stock/
  reason: no-developer-program
  state: none
created: '2026-10-06'
description: 'Brii BioSciences Limited (stock code: 2137.HK) is a biotechnology company founded in 2018, developing therapies for high unmet medical needs, notably hepatitis B virus infection. Operating in China and the United States, the firm focuses on innovative therapeutic candidates and has a pipeline of unique programs. It employs a visionary leadership team and aims to improve patient health through advanced biotech research.'
layout: provider
modified: '2026-10-06'
name: Brii BioSciences
nav: Providers
network: true
overview: Brii BioSciences is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Biotechnology, Monoclonal Antibodies, Infectious Diseases, Hepatitis B, and COVID-19.
random_paper: 26
score:
  band: minimal
  composite: 9.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.66
      facet: regulatory
      mean: 15.1
      score: 10.7
      weight: 0.15
    base: 10.6
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 9.94
  coverage:
    artifact_dirs: 11
    catalog_earned: 25.0
    catalog_earned_first_party: 0.0
    catalog_gap: 90.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 29.8
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 46.4
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - china
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - greater-china
  previous_composite: 9.9
  provenance:
    mcp: unknown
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
screenshot: https://apis.io/screenshots/brii-biosciences/brii-biosciences-2026-11-03T122640.png
security:
- kind: domain-security
  name: Brii BioSciences Domain Security
  slug: brii-biosciences-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: brii-biosciences
tags:
- Biotechnology
- Monoclonal Antibodies
- Infectious Diseases
- Hepatitis B
- COVID-19
- Neuroscience
- China
website: https://www.briibio.com
---
