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
  href: https://artifacts.apis.io/empower-semiconductor/security/empower-semiconductor-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/empower-semiconductor-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.empowersemi.com/
- group: company
  title: ''
  type: About
  url: https://www.empowersemi.com/about-us/
- group: other
  title: ''
  type: Products
  url: https://www.empowersemi.com/our-products/
- group: company
  title: ''
  type: Blog
  url: https://www.empowersemi.com/category/press-release/
- group: company
  title: ''
  type: BlogRSS
  url: https://www.empowersemi.com/feed/
- group: operate
  title: ''
  type: Support
  url: https://www.empowersemi.com/contact/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.empowersemi.com/terms-of-use/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.empowersemi.com/privacy-policy/
- group: agent
  href: https://artifacts.apis.io/empower-semiconductor/llms/empower-semiconductor-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/empower-semiconductor-llms.txt
- group: commercial
  href: https://artifacts.apis.io/empower-semiconductor/terms/empower-semiconductor-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/empower-semiconductor-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/empower-semiconductor/privacy/empower-semiconductor-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/empower-semiconductor-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/empower-semiconductor/eligibility/empower-semiconductor-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/empower-semiconductor-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/empower-semiconductor/ai-preferences/empower-semiconductor-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/empower-semiconductor-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/empower-semiconductor/data-license/empower-semiconductor-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/empower-semiconductor-data-license.yml
coverage:
  checked: '2026-08-12'
  detail: Empower Semiconductor sells silicon — integrated voltage regulators, silicon capacitors and vertical power-delivery hardware, now as an Analog Devices company — and its entire public presence is a 16-page WordPress marketing site with no developer, docs, or reference section; the only design collateral it publishes sits behind a WordPress password prompt at /design-resources/, and even the CMS REST API at /wp-json/ is deliberately closed to unauthenticated callers.
  evidence:
  - status: 404
    url: https://www.empowersemi.com/developers
  - status: 404
    url: https://www.empowersemi.com/openapi.json
  - status: 404
    url: https://www.empowersemi.com/.well-known/api-catalog
  - status: 404
    url: https://www.empowersemi.com/.well-known/agent-card.json
  - status: 200
    url: https://www.empowersemi.com/design-resources/
  - status: 401
    url: https://www.empowersemi.com/wp-json/
  - status: 200
    url: https://www.empowersemi.com/llms.txt
  reason: not-a-software-company
  state: none
created: '2026-08-12'
description: 'Empower Semiconductor is a fabless power-semiconductor company founded in 2014 and headquartered in San Jose, California, with an R&D office in Munich. It designs integrated voltage regulators (IVRs), silicon capacitors (ECAP) and vertical power-delivery platforms for AI, high-performance computing and embedded systems, built on its FinFast architecture combining FinFET-based design, advanced packaging, advanced magnetics and integrated silicon capacitors. Its Crescendo platform targets kilowatt-class vertical power delivery for AI and HPC processors and its Forte family delivers multi-domain integrated regulation up to 25W. Analog Devices completed its acquisition of Empower Semiconductor on 7 July 2026. Empower ships silicon, not software: it publishes no developer portal, no public API, and no machine-readable specification of any kind.'
image: https://www.empowersemi.com/wp-content/uploads/2025/09/EMPR-Crescendo-Hero-Image-v1-980x693-1.webp
layout: provider
modified: '2026-08-12'
name: Empower Semiconductor
nav: Providers
network: true
overview: 'Empower Semiconductor is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Semiconductors, Hardware, Power Management, and Integrated Voltage Regulators.


  Empower Semiconductor''s developer surface includes engineering blog, support, and 13 more developer resources.'
random_paper: 19
score:
  band: emerging
  composite: 12.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.84
      facet: regulatory
      mean: 13.2
      score: 7.6
      weight: 0.15
    base: 13.32
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 12.48
  coverage:
    artifact_dirs: 13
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
  previous_composite: 12.5
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Energy & Utilities
    regime_id: energy_utilities
    score: 7.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/empower-semiconductor/empower-semiconductor-2026-09-02T145352.png
security:
- kind: domain-security
  name: Empower Semiconductor Domain Security
  slug: empower-semiconductor-domain-security
  summary_line: TLSv1.3 · DMARC
slug: empower-semiconductor
tags:
- Company
- Semiconductors
- Hardware
- Power Management
- Integrated Voltage Regulators
- Silicon Capacitors
- Artificial Intelligence
- High Performance Computing
- Data Center
- Electronics
website: https://www.empowersemi.com/
---
