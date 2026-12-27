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
  href: https://artifacts.apis.io/roger/security/roger-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/roger-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.goroger.com
- group: commercial
  title: ''
  type: Pricing
  url: https://www.goroger.com/preise
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.goroger.com/datenschutz
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.goroger.com/agb
- group: start
  title: ''
  type: Login
  url: https://desk.goroger.com/login
- group: operate
  title: ''
  type: Support
  url: https://www.goroger.com/wissen/hilfe
- group: company
  title: ''
  type: Blog
  url: https://www.goroger.com/wissen/wissenswertes
- group: commercial
  href: https://artifacts.apis.io/roger/terms/roger-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/roger-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/roger/privacy/roger-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/roger-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/roger/eligibility/roger-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/roger-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/roger/ai-preferences/roger-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/roger-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/roger/data-license/roger-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/roger-data-license.yml
created: '2026-07-17'
description: Roger (operated by Sanos Services GmbH, Berlin, Germany) is a B2B SaaS practice-management platform for dental clinics. It layers automation and AI onto existing German dental practice-management systems (PVS) such as CGM Z1, Charly, Dampsoft, Evident and Dento Office, adding patient recall, digital intake forms, WhatsApp/SMS communication, AI-assisted documentation with billing-position capture, digital treatment-plan signing, factoring with default protection and instant payout, and outsourced ZMV/reception staffing. The product is DSGVO/GDPR-compliant and hosted in Germany. As surfaced in the API Evangelist network via VC-portfolio discovery, Roger publishes a marketing and product site but no public developer portal, API documentation, or machine-readable API surface at this time.
image: https://cdn.prod.website-files.com/66d6de830d5d68dd79a93b91/66dac97d903c8371823b26a1_Roger_Logo_Main_Color_Web.svg
layout: provider
modified: '2026-07-21'
name: Roger
nav: Providers
network: true
overview: 'Roger is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Enterprise, Dental, Healthcare, and Practice Management.


  Roger''s developer surface includes pricing, support, engineering blog, and 10 more developer resources.'
random_paper: 23
score:
  band: emerging
  composite: 16.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.59
      facet: regulatory
      mean: 12.1
      score: 8.2
      weight: 0.15
    base: 17.16
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 16.58
  coverage:
    artifact_dirs: 9
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 51.1
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 7.0
    discoverability: 55.4
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - germany
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - dach
    - europe
  previous_composite: 16.6
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 8.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/roger/roger-2026-09-02T154049.png
security:
- kind: domain-security
  name: Roger Domain Security
  slug: roger-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
slug: roger
tags:
- Company
- Enterprise
- Dental
- Healthcare
- Practice Management
- Software-as-a-Service
- Germany
website: https://www.goroger.com
---
