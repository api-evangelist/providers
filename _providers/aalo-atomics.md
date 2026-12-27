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
  href: https://artifacts.apis.io/aalo-atomics/security/aalo-atomics-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/aalo-atomics-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://aalo.com/
- group: company
  title: ''
  type: Blog
  url: https://www.aalo.com/updates
- group: operate
  title: ''
  type: Support
  url: https://www.aalo.com/contact
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.aalo.com/legal
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.aalo.com/legal
- group: commercial
  href: https://artifacts.apis.io/aalo-atomics/terms/aalo-atomics-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/aalo-atomics-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/aalo-atomics/privacy/aalo-atomics-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/aalo-atomics-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/aalo-atomics/eligibility/aalo-atomics-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/aalo-atomics-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/aalo-atomics/ai-preferences/aalo-atomics-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/aalo-atomics-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/aalo-atomics/data-license/aalo-atomics-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/aalo-atomics-data-license.yml
created: '2026-07-17'
description: Aalo Atomics is an Austin, Texas-based advanced nuclear engineering company, founded in 2021, working to make reactor deployment fast, repeatable, and economical through factory manufacturing. It is developing the Aalo-1, a factory-fabricated sodium-cooled microreactor (~10 MWe class), and Aalo Pod power plants that combine five Aalo-1 reactors to deliver roughly 50 megawatts of electricity for data centers, industrial facilities, and communities. The company describes a new XMR ("extra modular reactor") category, has raised a $100M Series B, and is advancing through U.S. Nuclear Regulatory Commission pre-application activities and a U.S. Department of Energy experimental microreactor site in Idaho. This API Evangelist profile tracks Aalo Atomics as a company in the network; the company does not currently publish a public developer API.
image: https://cdn.prod.website-files.com/6a041fc89fb1bebfac0d93d2/6a43a69a78ab10719ce236af_favicon-light-mode.png
layout: provider
modified: '2026-07-17'
name: Aalo Atomics
nav: Providers
network: true
overview: 'Aalo Atomics is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Climate Tech, Nuclear Energy, Advanced Nuclear, and Microreactor.


  Aalo Atomics'' developer surface includes engineering blog, support, and 9 more developer resources.'
random_paper: 10
score:
  band: emerging
  composite: 12.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.48
      facet: regulatory
      mean: 13.2
      score: 10.0
      weight: 0.15
    base: 13.32
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 12.84
  coverage:
    artifact_dirs: 10
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 31.9
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 7.0
    discoverability: 55.4
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-states
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - north-america
  previous_composite: 12.8
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Energy & Utilities
    regime_id: energy_utilities
    score: 10.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/aalo-atomics/aalo-atomics-2026-07-25T181322.png
security:
- kind: domain-security
  name: Aalo Atomics Domain Security
  slug: aalo-atomics-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
slug: aalo-atomics
tags:
- Company
- Climate Tech
- Nuclear Energy
- Advanced Nuclear
- Microreactor
- Small Modular Reactor
- Clean Energy
- Data Center Power
- Energy
website: https://aalo.com/
---
