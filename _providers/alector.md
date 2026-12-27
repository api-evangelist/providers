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
  href: https://artifacts.apis.io/alector/security/alector-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/alector-domain-security.yml
- group: company
  title: ''
  type: Website
  url: http://alector.com
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://alector.com/privacy-policy/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://alector.com/terms-of-use-2/
- group: operate
  title: ''
  type: Support
  url: https://alector.com/contact/
- group: company
  title: ''
  type: Blog
  url: https://investors.alector.com/news-events/news-releases
- group: commercial
  href: https://artifacts.apis.io/alector/terms/alector-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/alector-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/alector/privacy/alector-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/alector-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/alector/eligibility/alector-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/alector-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/alector/data-license/alector-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/alector-data-license.yml
created: '2026-07-17'
description: Alector is a clinical-stage biotechnology company developing immuno-neurology therapies for neurodegenerative diseases, including frontotemporal dementia (FTD), Alzheimer's disease, and amyotrophic lateral sclerosis (ALS). Combining human genetics, neuroscience, and immunology, the company designs potential first- and best-in-class medicines that remove toxic proteins, replace deficient proteins, and restore immune and nerve cell function. Alector was added to the API Evangelist network as a GV portfolio company; it publishes no public developer API, SDK, or documentation surface, so this profile captures corporate and domain-security signals only.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/alector.png
layout: provider
modified: '2026-07-17'
name: Alector
nav: Providers
network: true
overview: 'Alector is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Life Sciences, Biotechnology, Neuroscience, and Neurodegeneration.


  Alector''s developer surface includes support, engineering blog, and 8 more developer resources.'
random_paper: 26
score:
  band: emerging
  composite: 11.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.51
      facet: regulatory
      mean: 12.1
      score: 8.7
      weight: 0.15
    base: 12.18
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 11.67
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
    discoverability: 48.2
    operational_transparency: 0.0
  previous_composite: 11.7
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 8.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/alector/alector-2026-07-25T195550.png
security:
- kind: domain-security
  name: Alector Domain Security
  slug: alector-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: alector
tags:
- Company
- Life Sciences
- Biotechnology
- Neuroscience
- Neurodegeneration
- Immunology
- Therapeutics
- Drug Development
website: http://alector.com
---
