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
- group: company
  title: ''
  type: BlogRSS
  url: https://seer.bio/feed/
- group: company
  title: ''
  type: Website
  url: https://seer.bio/
- group: start
  title: ''
  type: GettingStarted
  url: https://seer.bio/getting-started/
- group: start
  title: ''
  type: Login
  url: https://pas.seer.software
- group: operate
  title: ''
  type: Support
  url: https://seer.bio/locations-contact-us
- group: company
  title: ''
  type: Blog
  url: https://seer.bio/newsroom/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://seer.bio/privacy-policy/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://seer.bio/terms-of-use/
- group: auth
  href: https://artifacts.apis.io/seer/security/seer-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/seer-domain-security.yml
- group: commercial
  href: https://artifacts.apis.io/seer/terms/seer-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/seer-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/seer/privacy/seer-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/seer-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/seer/eligibility/seer-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/seer-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/seer/data-license/seer-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/seer-data-license.yml
created: '2026-07-17'
description: 'Seer, Inc. (NASDAQ: SEER) is a Redwood City, California life-sciences company pioneering proteomics, the large-scale study of proteins. Its Proteograph Product Suite pairs engineered nanoparticles with automated sample preparation and mass spectrometry to profile tens of thousands of proteins across biological samples at scale, and its cloud-based Proteograph Analysis System (PAS) software processes and interprets the resulting proteomic data for pharmaceutical, biopharma, and academic research. Seer exposes no public developer API; its software surface is the login-gated PAS platform delivered to customers of the Proteograph suite.'
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/seer.png
layout: provider
modified: '2026-10-06'
name: Seer
nav: Providers
network: true
overview: 'Seer is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Health Tech, Proteomics, Life Sciences, and Biotechnology.


  Seer''s developer surface includes getting-started guide, support, engineering blog, and 10 more developer resources.'
random_paper: 31
score:
  band: emerging
  composite: 16.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.51
      facet: regulatory
      mean: 12.1
      score: 8.7
      weight: 0.15
    base: 17.34
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 16.83
  coverage:
    artifact_dirs: 9
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 40.4
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 18.6
    discoverability: 55.4
    operational_transparency: 0.0
  previous_composite: 16.8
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
screenshot: https://apis.io/screenshots/seer/seer-2026-09-02T154759.png
security:
- kind: domain-security
  name: Seer Domain Security
  slug: seer-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: seer
tags:
- Company
- Health Tech
- Proteomics
- Life Sciences
- Biotechnology
- Mass Spectrometry
- Research Tools
website: https://seer.bio/
---
