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
    markdown_negotiation: true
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
  score: 0.7
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 1
common:
- group: company
  title: ''
  type: Website
  url: https://www.layerhealth.com
- group: company
  title: ''
  type: About
  url: https://www.layerhealth.com/company
- group: company
  title: ''
  type: Careers
  url: https://www.layerhealth.com/company#roles
- group: company
  title: ''
  type: Blog
  url: https://www.layerhealth.com/press-and-articles
- group: operate
  title: ''
  type: Support
  url: https://www.layerhealth.com/book-a-call
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.layerhealth.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.layerhealth.com/privacy
- group: auth
  href: https://artifacts.apis.io/layer-health/security/layer-health-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/layer-health-domain-security.yml
- group: commercial
  href: https://artifacts.apis.io/layer-health/terms/layer-health-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/layer-health-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/layer-health/privacy/layer-health-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/layer-health-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/layer-health/eligibility/layer-health-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/layer-health-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/layer-health/data-license/layer-health-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/layer-health-data-license.yml
created: '2026-07-17'
description: Layer Health is a healthcare AI company building a clinical intelligence platform that reads longitudinal medical records at scale to automate labor-intensive clinical workflows for health systems. Its products span clinical registry abstraction automation (cardiovascular, surgical, and oncology registries), clinical pathways that surface guideline-aligned care opportunities and eligible patients, site-of-care optimization, and automated quality measurement of custom clinical variables. The company positions clinician-validated AI as an embedded workflow layer rather than a standalone tool, citing 50%+ time savings on registry abstraction, and works with health systems including Johns Hopkins Medicine, Intermountain Health, MultiCare, and White Plains Hospital. Backed by GV. As of this enrichment pass Layer Health publishes a marketing and company site only and exposes no public API, developer portal, or documentation surface.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/layer-health.png
layout: provider
modified: '2026-07-20'
name: Layer Health
nav: Providers
network: true
overview: 'Layer Health is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Life Sciences, Healthcare, Artificial Intelligence, and Clinical Intelligence.


  Layer Health''s developer surface includes engineering blog, support, and 10 more developer resources.'
random_paper: 16
score:
  band: emerging
  composite: 12.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.59
      facet: regulatory
      mean: 12.1
      score: 8.2
      weight: 0.15
    base: 12.9
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 12.32
  coverage:
    artifact_dirs: 9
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
  previous_composite: 12.3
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
screenshot: https://apis.io/screenshots/layer-health/layer-health-2026-07-25T224652.png
security:
- kind: domain-security
  name: Layer Health Domain Security
  slug: layer-health-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: layer-health
tags:
- Company
- Life Sciences
- Healthcare
- Artificial Intelligence
- Clinical Intelligence
- Electronic Health Records
- Digital Health
website: https://www.layerhealth.com
---
