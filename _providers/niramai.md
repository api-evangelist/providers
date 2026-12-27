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
  href: https://artifacts.apis.io/niramai/security/niramai-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/niramai-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://niramai.com
- group: operate
  title: ''
  type: Support
  url: https://niramai.com/contact/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://niramai.com/terms-of-use-and-privacy-policy
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://niramai.com/terms-of-use-and-privacy-policy
- group: commercial
  href: https://artifacts.apis.io/niramai/terms/niramai-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/niramai-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/niramai/privacy/niramai-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/niramai-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/niramai/eligibility/niramai-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/niramai-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/niramai/data-license/niramai-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/niramai-data-license.yml
created: '2026-07-17'
description: NIRAMAI Health Analytix is a Bangalore, India based deep-tech healthcare company that develops AI-powered, radiation-free breast cancer screening solutions. Its core product, Thermalytix, uses machine learning and deep learning to analyze thermal images of the chest for early-stage tumor detection, complemented by the FDA-cleared SMILE-100 thermal imaging device and the Mythri mobile screening service for primary healthcare settings. The company reports 40+ patents, 55+ clinical publications, and 500,000+ women screened across 22+ countries. Backed by 500 Global. As of this enrichment pass, Niramai publishes no public API, developer portal, SDK, or documentation surface; this profile captures its company identity and domain-security posture.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/niramai.png
layout: provider
modified: '2026-07-20'
name: Niramai
nav: Providers
network: true
overview: 'Niramai is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Healthcare, Artificial Intelligence, Machine Learning, and Medical Imaging.


  Niramai''s developer surface includes support and 8 more developer resources.'
random_paper: 17
score:
  band: minimal
  composite: 10.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.84
      facet: regulatory
      mean: 12.1
      score: 6.5
      weight: 0.15
    base: 11.72
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 10.88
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
    developer_ergonomics: 4.7
    discoverability: 48.2
    operational_transparency: 0.0
  previous_composite: 10.9
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 6.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/niramai/niramai-2026-08-07T185335.png
security:
- kind: domain-security
  name: Niramai Domain Security
  slug: niramai-domain-security
  summary_line: TLSv1.3 · DMARC
slug: niramai
tags:
- Company
- Healthcare
- Artificial Intelligence
- Machine Learning
- Medical Imaging
- Breast Cancer Screening
- Diagnostics
- Health Tech
website: https://niramai.com
---
