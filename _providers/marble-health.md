---
access_model:
  confidence: low
  label: Requires approval
  onboarding: approval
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
  type: Blog
  url: https://marblehealth.com/blog
- group: auth
  href: https://artifacts.apis.io/marble-health/security/marble-health-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/marble-health-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://marblehealth.com
- group: start
  title: ''
  type: SignUp
  url: https://app.marblehealth.com/refer
- group: start
  title: ''
  type: Login
  url: https://app.marblehealth.com/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://app.marblehealth.com/info-pdfs/Notice_of_Privacy_Practices.pdf
- group: other
  href: https://artifacts.apis.io/marble-health/privacy/marble-health-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/marble-health-privacy-policy.yml
created: '2026-07-17'
description: Marble Health is a virtual mental-health company providing personalized therapy for K-12 students, delivered through partnerships with schools and school districts and directly to families. Licensed therapists meet with students over video, typically within a few days and with no waitlists, and the service accepts most insurance plans including Medicaid. The platform at app.marblehealth.com handles referrals and intake for school counselors and parents, and Marble Health also runs parent workshops and professional-development training for educators. The company is backed by Costanoa Ventures. As of this enrichment pass Marble Health exposes no public API, developer portal, or machine-readable discovery surface (no .well-known documents and no llms.txt); it is a consumer/patient-facing healthtech service rather than an API provider.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/marble-health.png
layout: provider
modified: '2026-10-06'
name: Marble Health
nav: Providers
network: true
overview: 'Marble Health is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Health Tech, Mental Health, Telehealth, and Therapy.


  Marble Health''s developer surface includes engineering blog, signup flow, and 5 more developer resources.'
random_paper: 22
score:
  band: minimal
  composite: 6.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.54
      facet: regulatory
      mean: 18.4
      score: 8.1
      weight: 0.15
    base: 7.84
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 6.3
  coverage:
    artifact_dirs: 5
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 12.8
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 2.3
    discoverability: 48.2
    operational_transparency: 0.0
  previous_composite: 6.3
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Education & Research
    regime_id: education
    score: 8.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/marble-health/marble-health-2026-07-25T230131.png
security:
- kind: domain-security
  name: Marble Health Domain Security
  slug: marble-health-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
slug: marble-health
tags:
- Company
- Health Tech
- Mental Health
- Telehealth
- Therapy
- Education
- Students
website: https://marblehealth.com
---
