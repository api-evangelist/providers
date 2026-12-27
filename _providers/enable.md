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
  href: https://artifacts.apis.io/enable/security/enable-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/enable-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://enablemedicine.com/
- group: start
  title: ''
  type: Login
  url: https://app.enablemedicine.com/login
- group: operate
  title: ''
  type: Support
  url: https://enablemedicine.com/contact-us
- group: company
  title: ''
  type: Blog
  url: https://enablemedicine.com/blog
- group: commercial
  title: ''
  type: TermsOfService
  url: https://enablemedicine.com/legal/terms-conditions
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://enablemedicine.com/legal/privacy-policy
- group: commercial
  href: https://artifacts.apis.io/enable/terms/enable-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/enable-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/enable/privacy/enable-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/enable-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/enable/eligibility/enable-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/enable-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/enable/ai-preferences/enable-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/enable-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/enable/data-license/enable-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/enable-data-license.yml
created: '2026-07-17'
description: Enable Medicine is a healthcare and life-sciences data company that licenses an integrated, AI-ready index of clinical, spatial, cellular, and molecular data. Its research platform helps biopharma companies, academic institutions, and healthcare providers run spatial-biology analysis — spatial proteomics, cell phenotyping, tumor-microenvironment characterization, immune profiling, and biomarker identification — across 20+ disease areas over harmonized datasets spanning 10M+ patients and 125M+ cells. The platform is delivered through a login-gated web application at app.enablemedicine.com; no public developer API is currently documented. Backed by initialized-capital, insight-partners, lightspeed-venture-partners, menlo-ventures, norwest-venture-partners, and sierra-ventures.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/enable.png
layout: provider
modified: '2026-07-19'
name: Enable
nav: Providers
network: true
overview: 'Enable is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Healthcare, Life Sciences, Spatial Biology, and Biopharma.


  Enable''s developer surface includes support, engineering blog, and 10 more developer resources.'
random_paper: 15
score:
  band: emerging
  composite: 14.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.72
      facet: regulatory
      mean: 12.1
      score: 7.3
      weight: 0.15
    base: 14.74
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 14.02
  coverage:
    artifact_dirs: 11
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 42.6
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 7.0
    discoverability: 48.2
    operational_transparency: 0.0
  previous_composite: 14.0
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 7.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/enable/enable-2026-07-25T213258.png
security:
- kind: domain-security
  name: Enable Domain Security
  slug: enable-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: enable
tags:
- Company
- Healthcare
- Life Sciences
- Spatial Biology
- Biopharma
- Data Platform
- Oncology
- Artificial Intelligence
website: https://enablemedicine.com/
---
