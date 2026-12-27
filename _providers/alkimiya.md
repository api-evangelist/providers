---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - rate-limits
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
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 2.5
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 3
common:
- group: commercial
  href: https://artifacts.apis.io/alkimiya/plans/alkimiya-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/alkimiya-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/alkimiya/rate-limits/alkimiya-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/alkimiya-rate-limits.yml
- group: company
  title: ''
  type: Website
  url: https://www.alkimiya.eu/
- group: company
  title: ''
  type: About
  url: https://www.alkimiya.eu/chi-siamo/67/
- group: operate
  title: ''
  type: Support
  url: https://www.alkimiya.eu/contatti/
- group: company
  title: ''
  type: Blog
  url: https://www.alkimiya.eu/articoli/news/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.alkimiya.eu/privacy/
- group: start
  title: ''
  type: Login
  url: https://www.alkimiya.eu/login/
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/alkimiya
- group: auth
  href: https://artifacts.apis.io/alkimiya/security/alkimiya-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/alkimiya-domain-security.yml
- group: agent
  href: https://artifacts.apis.io/alkimiya/llms/alkimiya-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/alkimiya-llms.txt
- group: other
  href: https://artifacts.apis.io/alkimiya/privacy/alkimiya-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/alkimiya-privacy-policy.yml
coverage:
  checked: '2026-09-02'
  detail: Alkimiya's SmartCare product page markets an integration API in prose but the company publishes no developer portal, reference or spec anywhere — every contract-discovery path on www.alkimiya.eu 404s, certificate transparency shows no api/dev/docs subdomain exists, and the only published route to the API is the contact form at /contatti/ and info@alkimiya.eu.
  evidence:
  - status: 200
    url: https://www.alkimiya.eu/soluzioni/smartcare/427/
  - status: 404
    url: https://www.alkimiya.eu/openapi.json
  - status: 404
    url: https://www.alkimiya.eu/docs/
  - status: 200
    url: https://www.alkimiya.eu/contatti/
  reason: sales-gate
  state: gated
created: '2026-09-02'
description: Alkimiya SRL is an Italian digital-health startup headquartered in Rome that builds and distributes clinical decision support systems grounded in Evidence Based Medicine. It is the exclusive Italian distributor of EBMEDS, a third-generation CDSS owned by Duodecim Publication Company of Finland carrying more than 1,000 clinical algorithms for drug interaction, contraindication, dosage and medication-reconciliation checking. Alkimiya is also developing SmartCare, its own Digital Clinical Decision Pathway platform for the proactive support of post-discharge and chronic patients, combining an evidence-based knowledge base, a rules engine and an integration API meant to make telemedicine systems and electronic health records act on clinical guidance. Continuum of Care packages the same pathway engine as cloud SaaS with patient-facing mobile apps. The company markets the SmartCare API but publishes no developer portal, reference or machine-readable contract.
image: https://www.alkimiya.eu/assets/images/logo.jpg
layout: provider
modified: '2026-09-02'
name: Alkimiya
nav: Providers
network: true
overview: 'Alkimiya is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Health, Healthcare, Clinical Decision Support, and Evidence-Based Medicine.


  Alkimiya''s developer surface includes support, engineering blog, and 10 more developer resources.'
plans:
- name: Alkimiya Plans Pricing
  plan_count: 0
  slug: alkimiya-plans-pricing
random_paper: 9
rate_limits:
- limit_count: 0
  name: Alkimiya Rate Limits
  slug: alkimiya-rate-limits
score:
  band: minimal
  composite: 9.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.23
      facet: regulatory
      mean: 12.1
      score: 3.9
      weight: 0.15
    base: 10.9
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 9.67
  coverage:
    artifact_dirs: 11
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
    discoverability: 48.2
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - italy
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - europe
    - italy-southern-europe
  previous_composite: 9.7
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 3.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/alkimiya/alkimiya-2026-10-11T093636.png
security:
- kind: domain-security
  name: Alkimiya Domain Security
  slug: alkimiya-domain-security
  summary_line: TLSv1.3
slug: alkimiya
tags:
- Company
- Health
- Healthcare
- Clinical Decision Support
- Evidence-Based Medicine
- Digital Health
- Telehealth
- Chronic Care
- Italy
website: https://www.alkimiya.eu/
---
