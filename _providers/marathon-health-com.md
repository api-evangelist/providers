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
- group: other
  href: https://artifacts.apis.io/marathon-health-com/hosts/marathon-health-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/marathon-health-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/marathon-health-com/vendors/marathon-health-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/marathon-health-com-vendors.yml
- group: auth
  title: ''
  type: TrustCenter
  url: https://trust.marathon-health.com/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://marathon.health/privacy-policy-center
- group: company
  title: ''
  type: Newsroom
  url: https://marathon.health/resources/news
- group: company
  title: ''
  type: Blog
  url: https://marathon.health/resources/blog
- group: auth
  href: https://artifacts.apis.io/marathon-health-com/security/marathon-health-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/marathon-health-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.marathon-health.com
- group: other
  href: https://artifacts.apis.io/marathon-health-com/privacy/marathon-health-com-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/marathon-health-com-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/marathon-health-com/compliance/marathon-health-com-compliance.yml
  title: ''
  type: Attestations
  url: compliance/marathon-health-com-compliance.yml
coverage:
  detail: the company publishes no developer documentation host and no machine-readable contract on its own domain
  evidence:
  - status: 403
    url: https://www.marathon-health.com/mcp
  - status: 403
    url: https://trust.marathon-health.com/mcp
  - status: 200
    url: https://www.marathon-health.com
  reason: no-developer-program
  state: none
created: '2026-10-22'
description: Marathon Health provides advanced primary care services for organizations, offering onsite, nearsite, and virtual health centers to lower healthcare costs and improve employee health outcomes. The company focuses on value‑based care, chronic condition management, mental health, and wellness programs for employers across the United States.
image: https://marathon.health/hubfs/Home_Open%20Graph.png
layout: provider
modified: '2026-10-22'
name: Marathon Health
nav: Providers
network: true
overview: 'Marathon Health is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Healthcare, Primary Care, Employer Benefits, and Value-Based Care.


  Marathon Health''s developer surface includes engineering blog and 9 more developer resources.'
random_paper: 17
score:
  band: minimal
  composite: 9.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.4
      facet: regulatory
      mean: 12.1
      score: 9.4
      weight: 0.15
    base: 10.14
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 9.74
  coverage:
    artifact_dirs: 12
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 23.4
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 2.3
    discoverability: 50.0
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 9.7
  provenance:
    conformance: unknown
    mcp: unknown
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 9.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/marathon-health-com/marathon-health-com-2026-11-03T135330.png
security:
- kind: domain-security
  name: Marathon Health Domain Security
  slug: marathon-health-com-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: marathon-health-com
tags:
- Company
- Healthcare
- Primary Care
- Employer Benefits
- Value-Based Care
website: https://www.marathon-health.com
---
