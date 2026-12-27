---
access_model:
  confidence: low
  label: Paid
  onboarding: unknown
  pricing: paid
  public: false
  source:
  - plans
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
artifact_total: 2
common:
- group: commercial
  href: https://artifacts.apis.io/ultralight/plans/ultralight-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/ultralight-plans-pricing.yml
- group: auth
  href: https://artifacts.apis.io/ultralight/security/ultralight-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/ultralight-domain-security.yml
- group: design
  href: https://artifacts.apis.io/ultralight/conformance/ultralight-conformance.yml
  title: Conformance
  type: Conformance
  url: conformance/ultralight-conformance.yml
- group: auth
  title: HIPAA Compliance
  type: Compliance
  url: https://www.ultralighthealth.com/platform
- group: agent
  href: https://artifacts.apis.io/ultralight/llms/ultralight-llms.txt
  title: LLMs.txt
  type: LLMsTxt
  url: llms/ultralight-llms.txt
- group: company
  title: Website
  type: Website
  url: https://www.ultralighthealth.com/
- group: commercial
  title: Pricing
  type: Pricing
  url: https://www.ultralighthealth.com/pricing
- group: commercial
  title: Terms of Use
  type: TermsOfService
  url: https://www.ultralighthealth.com/terms-of-use
- group: commercial
  title: Privacy Policy
  type: PrivacyPolicy
  url: https://www.ultralighthealth.com/privacy-policy
- group: start
  title: Application Login
  type: Login
  url: https://app.ultralighthealth.com/
- group: company
  title: Resources Library
  type: Blog
  url: https://www.ultralighthealth.com/resources
- group: company
  title: LinkedIn
  type: LinkedIn
  url: https://www.linkedin.com/company/vibrantpractice/
- group: commercial
  href: https://artifacts.apis.io/ultralight/terms/ultralight-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/ultralight-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/ultralight/privacy/ultralight-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/ultralight-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/ultralight/eligibility/ultralight-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/ultralight-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/ultralight/ai-preferences/ultralight-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/ultralight-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/ultralight/data-license/ultralight-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/ultralight-data-license.yml
created: '2026-07-17'
description: Ultralight is an AI-native electronic health record (EHR) and operating system for functional, integrative, and longevity medicine practices. The platform brings clinical data, workflows, and intelligence into a single system, synthesizing wearable data, longitudinal symptoms, labs, and treatment history with a built-in, clinician-reviewed clinical intelligence layer, alongside a consumer-grade patient app, automated workflows, and HIPAA-compliant infrastructure. Ultralight is headquartered in San Francisco and backed by Anthemis through its Female Innovators Lab. The company publishes no public developer or API surface today.
image: https://cdn.prod.website-files.com/6995e2fab9583dcbfef5676c/69a1b5d7465a1b66aa29e040_favicon-256.png
layout: provider
modified: '2026-07-21'
name: Ultralight
nav: Providers
network: true
overview: 'Ultralight is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Healthcare, Electronic Health Records, Artificial Intelligence, and Functional Medicine.


  Ultralight''s developer surface includes pricing, engineering blog, and 15 more developer resources.'
plans:
- name: Ultralight Plans Pricing
  plan_count: 7
  slug: ultralight-plans-pricing
random_paper: 8
score:
  band: emerging
  composite: 25.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.46
      facet: regulatory
      mean: 12.1
      score: 15.2
      weight: 0.15
    base: 24.78
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 25.25
  coverage:
    artifact_dirs: 14
    catalog_earned: 39.0
    catalog_earned_first_party: 12.0
    catalog_gap: 76.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 83.0
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 2.3
    discoverability: 55.4
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-states
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - north-america
  previous_composite: 25.2
  provenance:
    conformance: first-party
  regulatory:
    applies: true
    jurisdictions:
    - jurisdiction: US
      standard: hipaa
    jurisdictions_satisfied: 1
    matched_via: tags
    regime: Health
    regime_id: health
    score: 15.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/ultralight/ultralight-2026-09-02T164832.png
security:
- kind: domain-security
  name: Ultralight Domain Security
  slug: ultralight-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: ultralight
tags:
- Company
- Healthcare
- Electronic Health Records
- Artificial Intelligence
- Functional Medicine
- Integrative Medicine
- Longevity Medicine
- Clinical Intelligence
- Patient Experience
website: https://www.ultralighthealth.com/
---
