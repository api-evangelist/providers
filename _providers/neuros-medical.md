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
  href: https://artifacts.apis.io/neuros-medical/security/neuros-medical-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/neuros-medical-domain-security.yml
- group: agent
  href: https://artifacts.apis.io/neuros-medical/llms/neuros-medical-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/neuros-medical-llms.txt
- group: company
  title: ''
  type: Website
  url: https://www.neurosmedical.com/
- group: company
  title: ''
  type: About
  url: https://www.neurosmedical.com/about/
- group: operate
  title: ''
  type: Support
  url: https://www.neurosmedical.com/contact-us/
- group: company
  title: ''
  type: Blog
  url: https://www.neurosmedical.com/news/
- group: company
  title: ''
  type: BlogRSS
  url: https://www.neurosmedical.com/feed/
- group: operate
  title: ''
  type: FAQ
  url: https://www.neurosmedical.com/faq/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.neurosmedical.com/terms-of-use/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.neurosmedical.com/privacy-policy-terms-of-use/
- group: company
  title: ''
  type: Careers
  url: https://www.neurosmedical.com/employment/
- group: commercial
  href: https://artifacts.apis.io/neuros-medical/terms/neuros-medical-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/neuros-medical-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/neuros-medical/privacy/neuros-medical-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/neuros-medical-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/neuros-medical/eligibility/neuros-medical-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/neuros-medical-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/neuros-medical/ai-preferences/neuros-medical-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/neuros-medical-ai-preferences.yml
coverage:
  checked: '2026-08-26'
  detail: Neuros Medical sells an implanted nerve-block device (Altius pulse generator, nerve cuff electrode and a handheld patient controller) to hospitals and pain physicians; neurosmedical.com is a WordPress patient-education site with no developer section, and every contract-discovery path including /openapi.json, /graphql, /developers and all /.well-known/* returned 404.
  evidence:
  - status: 404
    url: https://www.neurosmedical.com/openapi.json
  - status: 404
    url: https://www.neurosmedical.com/developers
  - status: 404
    url: https://www.neurosmedical.com/graphql
  - status: 404
    url: https://www.neurosmedical.com/.well-known/api-catalog
  - status: 404
    url: https://www.neurosmedical.com/.well-known/agent-card.json
  - status: 200
    url: https://www.neurosmedical.com/
  reason: not-a-software-company
  state: none
created: '2026-08-26'
description: Neuros Medical is a privately held medical device company headquartered in Arden Hills, Minnesota, and the maker of the Altius Direct Electrical Nerve Stimulation System — an implantable, patient-controlled high-frequency nerve block indicated as an aid in the management of chronic intractable phantom and residual lower limb post-amputation pain in adult amputees. The system pairs a nerve cuff electrode placed around a peripheral nerve with an implantable pulse generator and a handheld patient controller, and received FDA approval in 2024 after FDA Breakthrough Device Designation and the QUEST pivotal trial. The company sells an implantable therapy to health systems, pain physicians and amputees; it operates a marketing and patient-education website and publishes no developer program, public API, SDK or machine-readable contract.
image: https://www.neurosmedical.com/wp-content/uploads/2024/04/cropped-Neuros-Logo-270x270.png
layout: provider
modified: '2026-08-26'
name: Neuros Medical
nav: Providers
network: true
overview: 'Neuros Medical is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Medical Devices, Neuromodulation, Neurostimulation, and Pain Management.


  Neuros Medical''s developer surface includes support, engineering blog, FAQ, and 12 more developer resources.'
random_paper: 32
score:
  band: emerging
  composite: 12.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.64
      facet: regulatory
      mean: 12.1
      score: 7.8
      weight: 0.15
    base: 12.9
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 12.26
  coverage:
    artifact_dirs: 11
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 29.8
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
  previous_composite: 12.3
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 7.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/neuros-medical/neuros-medical-2026-09-02T150742.png
security:
- kind: domain-security
  name: Neuros Medical Domain Security
  slug: neuros-medical-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: neuros-medical
tags:
- Company
- Medical Devices
- Neuromodulation
- Neurostimulation
- Pain Management
- Healthcare
- Implantable Devices
- Life Sciences
website: https://www.neurosmedical.com/
---
