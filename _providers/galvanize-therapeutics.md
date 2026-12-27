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
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: false
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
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
    protected_resource_metadata: verified
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 18.3
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 1
common:
- group: auth
  href: https://artifacts.apis.io/galvanize-therapeutics/security/galvanize-therapeutics-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/galvanize-therapeutics-domain-security.yml
- group: agent
  href: https://artifacts.apis.io/galvanize-therapeutics/llms/galvanize-therapeutics-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/galvanize-therapeutics-llms.txt
- group: company
  title: ''
  type: Website
  url: https://galvanizetx.com/
- group: company
  title: ''
  type: About
  url: https://galvanizetx.com/about/
- group: company
  title: ''
  type: Blog
  url: https://galvanizetx.com/news/
- group: company
  title: ''
  type: BlogRSS
  url: https://galvanizetx.com/feed/
- group: operate
  title: ''
  type: Support
  url: https://galvanizetx.com/contact-us/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://galvanizetx.com/terms-of-use/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://galvanizetx.com/privacy-policy/
- group: company
  title: ''
  type: Careers
  url: https://galvanizetx.com/careers/
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/galvanize-therapeutics
- group: other
  title: ''
  type: Products
  url: https://galvanizetx.com/products-pipeline/
- group: company
  title: ''
  type: Investors
  url: https://forgeglobal.com/galvanize-therapeutics_stock/
- group: commercial
  href: https://artifacts.apis.io/galvanize-therapeutics/terms/galvanize-therapeutics-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/galvanize-therapeutics-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/galvanize-therapeutics/privacy/galvanize-therapeutics-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/galvanize-therapeutics-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/galvanize-therapeutics/eligibility/galvanize-therapeutics-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/galvanize-therapeutics-eligibility.yml
created: '2026-08-04'
description: Galvanize Therapeutics, Inc. is a Redwood City, California medical device company founded in 2015 by Jonathan Waldstreicher, MD and William Krimsky, MD, and created and incubated by Apple Tree Partners (ATP). Galvanize develops pulsed electric field (PEF) therapies that deliver high-voltage, short-duration energy locally to alter the transmembrane potential of targeted cells, inducing non-thermal regulated cell death without denaturing cellular proteins or the extracellular matrix. Its Aliya PEF System is cleared for surgical ablation of soft tissue and is being studied in non-small cell lung cancer, while RheOx addresses chronic bronchitis in the airway. The company received FDA 510(k) clearance for the Aliya EX Generator in May 2026. Galvanize is a privately held, clinically-focused device manufacturer and publishes no public developer program, API, SDK, or machine-readable interface.
image: https://galvanizetx.com/wp-content/uploads/Galvanize-G-Favicon.svg
layout: provider
modified: '2026-08-04'
name: Galvanize Therapeutics
nav: Providers
network: true
overview: 'Galvanize Therapeutics is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Medical Devices, Healthcare, Oncology, and Pulmonology.


  Galvanize Therapeutics'' developer surface includes engineering blog, support, and 14 more developer resources.'
random_paper: 23
score:
  band: minimal
  composite: 10.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.64
      facet: regulatory
      mean: 12.1
      score: 7.8
      weight: 0.15
    base: 11.54
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 10.9
  coverage:
    artifact_dirs: 10
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 27.7
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 2.3
    discoverability: 55.4
    operational_transparency: 0.0
  previous_composite: 10.9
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
screenshot: https://apis.io/screenshots/galvanize-therapeutics/galvanize-therapeutics-2026-08-07T165534.png
security:
- kind: domain-security
  name: Galvanize Therapeutics Domain Security
  slug: galvanize-therapeutics-domain-security
  summary_line: TLSv1.3 · DMARC
slug: galvanize-therapeutics
tags:
- Company
- Medical Devices
- Healthcare
- Oncology
- Pulmonology
- Medical Technology
- Life Sciences
- Ablation
website: https://galvanizetx.com/
---
