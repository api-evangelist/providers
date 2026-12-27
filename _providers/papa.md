---
access_model:
  confidence: low
  gated: private
  gated_source:
  - tag:No Public API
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
artifact_total: 2
common:
- group: auth
  href: https://artifacts.apis.io/papa/security/papa-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/papa-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/papa/security/papa-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/papa-domain-security.yml
- group: company
  title: ''
  type: Blog
  url: https://www.papa.com/blog
- group: company
  title: ''
  type: Website
  url: https://www.papa.com
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/papainc
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/joinpapa
- group: start
  title: ''
  type: SignUp
  url: https://www.papa.com/health-plans
- group: other
  href: https://artifacts.apis.io/papa/compliance/papa-compliance.yml
  title: ''
  type: Attestations
  url: compliance/papa-compliance.yml
created: '2026-07-03'
description: Papa is a companion care company that pairs older adults and families with vetted, trained companions called Papa Pals for social support, errands, transportation, technology help, check-ins, and everyday assistance. Papa sells to Medicare Advantage, Medicaid, Special Needs, and commercial health plans and to employers as a tech-enabled social care benefit, serving millions of members across roughly 70-100 health plan and employer partners. Members are enrolled by phone or, for employer members, online, and use the Papa Care app to request and schedule visits; Papa Pals use the Papa Pal app to accept and complete visits. Papa does not publish a public or self-serve developer API. Health plan integration is handled through business agreements - eligibility file exchange to identify and onboard eligible members, and recurring reporting dashboards covering utilization, gaps, referrals, satisfaction, and outcomes - rather than through a documented public REST API, developer portal,
  or API keys.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/papa.png
layout: provider
modified: '2026-07-03'
name: Papa
nav: Providers
network: true
overview: 'Papa is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Healthcare, Social Care, Companion Care, Older Adults, and Medicare Advantage.


  Papa''s developer surface includes engineering blog, signup flow, and 6 more developer resources.'
random_paper: 18
score:
  band: minimal
  composite: 9.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.72
      facet: regulatory
      mean: 12.1
      score: 7.3
      weight: 0.15
    base: 10.16
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 9.44
  coverage:
    artifact_dirs: 6
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 21.3
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 2.3
    discoverability: 48.2
    operational_transparency: 4.8
  previous_composite: 9.4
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
screenshot: https://apis.io/screenshots/papa/papa-2026-08-07T191339.png
security:
- kind: domain-security
  name: Papa Domain Security
  slug: papa-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: trust-center
  name: Papa Trust Center
  slug: papa-trust-center
  summary_line: SOC 2, HIPAA
slug: papa
tags:
- Healthcare
- Social Care
- Companion Care
- Older Adults
- Medicare Advantage
- Medicaid
- Health Plans
- Aging
website: https://www.papa.com
---
