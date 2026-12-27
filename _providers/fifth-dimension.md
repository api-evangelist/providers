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
artifact_total: 3
common:
- group: commercial
  href: https://artifacts.apis.io/fifth-dimension/plans/fifth-dimension-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/fifth-dimension-plans-pricing.yml
- group: company
  title: ''
  type: Website
  url: https://www.fifthdimensionai.com/
- group: company
  title: ''
  type: Blog
  url: https://www.fifthdimensionai.com/blogs/
- group: commercial
  title: ''
  type: Pricing
  url: https://www.fifthdimensionai.com/pricing/
- group: operate
  title: ''
  type: Support
  url: https://www.fifthdimensionai.com/contact/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.fifthdimensionai.com/terms/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.fifthdimensionai.com/privacy/
- group: auth
  title: ''
  type: Compliance
  url: https://www.fifthdimensionai.com/security/
- group: auth
  href: https://artifacts.apis.io/fifth-dimension/security/fifth-dimension-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/fifth-dimension-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/fifth-dimension/security/fifth-dimension-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/fifth-dimension-domain-security.yml
- group: agent
  href: https://artifacts.apis.io/fifth-dimension/llms/fifth-dimension-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/fifth-dimension-llms.txt
- group: design
  href: https://artifacts.apis.io/fifth-dimension/conformance/fifth-dimension-conformance.yml
  title: ''
  type: Conformance
  url: conformance/fifth-dimension-conformance.yml
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/5dai/
- group: commercial
  href: https://artifacts.apis.io/fifth-dimension/terms/fifth-dimension-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/fifth-dimension-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/fifth-dimension/privacy/fifth-dimension-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/fifth-dimension-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/fifth-dimension/compliance/fifth-dimension-compliance.yml
  title: ''
  type: Attestations
  url: compliance/fifth-dimension-compliance.yml
- group: other
  href: https://artifacts.apis.io/fifth-dimension/eligibility/fifth-dimension-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/fifth-dimension-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/fifth-dimension/ai-preferences/fifth-dimension-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/fifth-dimension-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/fifth-dimension/data-license/fifth-dimension-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/fifth-dimension-data-license.yml
created: '2026-07-17'
description: Fifth Dimension AI is a London-based decision intelligence platform for real-assets investors and asset managers. Its AI co-worker, Ellie, automates document-heavy real estate workflows — deal screening, underwriting, due diligence, and lease and investment analysis — by reading email bodies and PDF attachments and returning transparent, sourced, auditable reasoning rather than black-box answers. Founded in 2023 by Johnny Morris and Dr. Kate Jarvis, the platform integrates with existing property management, CRM, data room, and financial systems and preserves each fund's institutional knowledge and investment criteria. The company is backed by HV Capital, Seedcamp, Speedinvest and Anthemis, and raised a $26M Series A in 2026.
image: https://www.fifthdimensionai.com/wp-content/themes/bravestar/images/cover.png
layout: provider
modified: '2026-08-08'
name: Fifth Dimension
nav: Providers
network: true
overview: 'Fifth Dimension is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Artificial Intelligence, Real Estate, PropTech, and Decision Intelligence.


  Fifth Dimension''s developer surface includes engineering blog, pricing, support, and 16 more developer resources.'
plans:
- name: Fifth Dimension Plans Pricing
  plan_count: 2
  slug: fifth-dimension-plans-pricing
random_paper: 20
score:
  band: emerging
  composite: 24.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.11
      facet: regulatory
      mean: 17.9
      score: 18.6
      weight: 0.15
    base: 24.02
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 24.13
  coverage:
    artifact_dirs: 14
    catalog_earned: 35.0
    catalog_earned_first_party: 8.0
    catalog_gap: 80.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 74.5
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 7.0
    discoverability: 55.4
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-kingdom
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - europe
    - united-kingdom-ireland
  previous_composite: 24.1
  provenance:
    conformance: first-party
  regulatory:
    applies: true
    jurisdictions:
    - jurisdiction: EU
      standard: gdpr
    jurisdictions_satisfied: 1
    matched_via: residual_tags
    regime: AI & Biometrics
    regime_id: ai_biometrics
    score: 18.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/fifth-dimension/fifth-dimension-2026-07-25T214432.png
security:
- kind: domain-security
  name: Fifth Dimension Domain Security
  slug: fifth-dimension-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: trust-center
  name: Fifth Dimension Trust Center
  slug: fifth-dimension-trust-center
  summary_line: SOC 2, ISO 27001, GDPR
slug: fifth-dimension
tags:
- Company
- Artificial Intelligence
- Real Estate
- PropTech
- Decision Intelligence
- Document Processing
- Asset Management
- Generative AI
website: https://www.fifthdimensionai.com/
---
