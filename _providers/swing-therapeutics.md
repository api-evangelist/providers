---
access_model:
  confidence: low
  gated: private
  gated_source:
  - tag:No Public API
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
- group: auth
  href: https://artifacts.apis.io/swing-therapeutics/security/swing-therapeutics-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/swing-therapeutics-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://swingtherapeutics.com/
- group: operate
  title: ''
  type: Support
  url: https://swingtherapeutics.com/contact-us/
- group: company
  title: ''
  type: Blog
  url: https://swingtherapeutics.com/resources/
- group: company
  title: ''
  type: BlogRSS
  url: https://swingtherapeutics.com/feed/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://swingtherapeutics.com/terms-of-use/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://swingtherapeutics.com/privacy-policy/
- group: agent
  href: https://artifacts.apis.io/swing-therapeutics/llms/swing-therapeutics-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/swing-therapeutics-llms.txt
- group: commercial
  href: https://artifacts.apis.io/swing-therapeutics/plans/swing-therapeutics-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/swing-therapeutics-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/swing-therapeutics/rate-limits/swing-therapeutics-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/swing-therapeutics-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/swing-therapeutics/terms/swing-therapeutics-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/swing-therapeutics-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/swing-therapeutics/privacy/swing-therapeutics-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/swing-therapeutics-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/swing-therapeutics/eligibility/swing-therapeutics-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/swing-therapeutics-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/swing-therapeutics/ai-preferences/swing-therapeutics-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/swing-therapeutics-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/swing-therapeutics/data-license/swing-therapeutics-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/swing-therapeutics-data-license.yml
coverage:
  checked: '2026-08-29'
  detail: 'Swing Therapeutics ships one regulated end-user product — Stanza, a prescription-only digital therapeutic dispensed to patients as a native iOS/Android app — and has no developer program of any kind: api., developer. and docs.swingtherapeutics.com are all NXDOMAIN, no GitHub organization exists, and the full STEP 0b contract-discovery probe set 404s on every host the company controls.'
  evidence:
  - status: 404
    url: https://swingtherapeutics.com/openapi.json
  - status: 404
    url: https://swingtherapeutics.com/.well-known/api-catalog
  - status: 404
    url: https://app.swingtherapeutics.com/openapi.json
  - status: 404
    url: https://www.swing.care/.well-known/agent-card.json
  - status: 404
    url: https://api.github.com/orgs/swingtherapeutics
  - status: 200
    url: https://swingtherapeutics.com/for-clinicians/
  reason: no-developer-program
  state: none
created: '2026-08-29'
description: Swing Therapeutics is a San Francisco digital therapeutics company founded in 2019 that develops evidence-based, smartphone-delivered treatments for chronic illness. Its lead product, Stanza, is a 12-week prescription digital therapeutic delivering Acceptance and Commitment Therapy (ACT) for the management of fibromyalgia symptoms in adults, and in 2023 it became the first digital therapeutic to receive FDA De Novo marketing authorization for that indication. Stanza is prescribed by clinicians and dispensed to patients as a native iOS/Android application; the company also operates Swing Care, a virtual fibromyalgia clinic offering physician visits, medication management and coaching. Swing Therapeutics and Swing Care were acquired by XRHealth in July 2026. The company publishes no public API, developer portal, SDK or machine-readable specification — its software is delivered exclusively as a regulated end-user therapy, and it is an API consumer (its clinical operations run on
  the Healthie EHR API) rather than an API provider.
image: https://swingtherapeutics.com/wp-content/uploads/2021/08/SWI_Favicon_L1R1@2x.png
layout: provider
modified: '2026-08-29'
name: Swing Therapeutics
nav: Providers
network: true
overview: 'Swing Therapeutics is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Digital Therapeutics, Health, Healthcare, and Digital Health.


  Swing Therapeutics'' developer surface includes support, engineering blog, and 13 more developer resources.'
plans:
- name: Swing Therapeutics Plans Pricing
  plan_count: 0
  slug: swing-therapeutics-plans-pricing
random_paper: 14
rate_limits:
- limit_count: 0
  name: Swing Therapeutics Rate Limits
  slug: swing-therapeutics-rate-limits
score:
  band: emerging
  composite: 12.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.78
      facet: regulatory
      mean: 12.1
      score: 6.9
      weight: 0.15
    base: 13.32
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 12.54
  coverage:
    artifact_dirs: 15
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
  previous_composite: 12.5
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 6.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/swing-therapeutics/swing-therapeutics-2026-09-02T161408.png
security:
- kind: domain-security
  name: Swing Therapeutics Domain Security
  slug: swing-therapeutics-domain-security
  summary_line: TLSv1.3 · DMARC
slug: swing-therapeutics
tags:
- Company
- Digital Therapeutics
- Health
- Healthcare
- Digital Health
- Fibromyalgia
- Chronic Pain
- Behavioral Health
- Prescription Digital Therapeutic
- Telehealth
- Mobile App
website: https://swingtherapeutics.com/
---
