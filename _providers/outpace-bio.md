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
  href: https://artifacts.apis.io/outpace-bio/security/outpace-bio-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/outpace-bio-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.outpacebio.com/
- group: company
  title: ''
  type: Blog
  url: https://www.outpacebio.com/news
- group: operate
  title: ''
  type: Support
  url: https://www.outpacebio.com/connect
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.outpacebio.com/resources/privacy-policy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.outpacebio.com/resources/terms-of-use
- group: company
  title: ''
  type: Careers
  url: https://jobs.lever.co/outpacebio
- group: commercial
  href: https://artifacts.apis.io/outpace-bio/terms/outpace-bio-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/outpace-bio-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/outpace-bio/privacy/outpace-bio-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/outpace-bio-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/outpace-bio/eligibility/outpace-bio-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/outpace-bio-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/outpace-bio/data-license/outpace-bio-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/outpace-bio-data-license.yml
created: '2026-07-17'
description: Outpace Bio is a clinical-stage biotechnology company applying AI-powered protein design to cell therapy, with the mission of curing solid tumors. The company engineers novel proteins that reprogram immune cells to overcome the limitations of current cancer immunotherapies, built on a set of proprietary platform technologies (OUTSPACER, OUTSMART, OUTLAST, OUTSAFE) and logic-gated cell targeting. Outpace Bio is a private, research-driven organization backed by Playground Global; it operates no public developer API, SDK, or third-party technical platform, so this API Evangelist profile captures company identity, web properties, and domain-security posture rather than an API surface.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/outpace-bio.png
layout: provider
modified: '2026-07-20'
name: Outpace Bio
nav: Providers
network: true
overview: 'Outpace Bio is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Engineered Biology, Biotechnology, Cell Therapy, and Protein Design.


  Outpace Bio''s developer surface includes engineering blog, support, and 9 more developer resources.'
random_paper: 32
score:
  band: emerging
  composite: 11.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.76
      facet: regulatory
      mean: 15.1
      score: 10.0
      weight: 0.15
    base: 12.18
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 11.42
  coverage:
    artifact_dirs: 10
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
  previous_composite: 11.4
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 10.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/outpace-bio/outpace-bio-2026-10-11T192720.png
security:
- kind: domain-security
  name: Outpace Bio Domain Security
  slug: outpace-bio-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: outpace-bio
tags:
- Company
- Engineered Biology
- Biotechnology
- Cell Therapy
- Protein Design
- Oncology
- Immunotherapy
- Artificial Intelligence
website: https://www.outpacebio.com/
---
