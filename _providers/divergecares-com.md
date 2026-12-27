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
  href: https://artifacts.apis.io/divergecares-com/hosts/divergecares-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/divergecares-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/divergecares-com/vendors/divergecares-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/divergecares-com-vendors.yml
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://divergehealth.org/privacy/
- group: company
  title: ''
  type: Newsroom
  url: https://divergehealth.org/news/
- group: auth
  href: https://artifacts.apis.io/divergecares-com/security/divergecares-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/divergecares-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://divergecares.com
- group: other
  href: https://artifacts.apis.io/divergecares-com/privacy/divergecares-com-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/divergecares-com-privacy-policy.yml
coverage:
  detail: the company publishes no developer documentation host and no machine-readable contract on its own domain
  evidence:
  - status: 200
    url: https://divergecares.com
  reason: no-developer-program
  state: none
created: '2026-10-25'
description: Diverge Health partners with primary care practices to strengthen care for underserved patients, embedding community health teams to close gaps, reduce costs, and improve outcomes. The company offers health coaching, patient support, and value‑based care solutions, aiming to enhance community health through integrated medical, social, and behavioral services.
image: https://divergehealth.org/wp-content/uploads/2026/05/health_coach_with_woman.webp
layout: provider
modified: '2026-10-25'
name: Diverge Health
nav: Providers
network: true
overview: Diverge Health is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Health, Community, Primary Care, and Underserved.
random_paper: 32
score:
  band: minimal
  composite: 6.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.1
      facet: regulatory
      mean: 12.1
      score: 4.8
      weight: 0.15
    base: 7.56
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 6.47
  coverage:
    artifact_dirs: 8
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
    developer_ergonomics: 0.0
    discoverability: 50.0
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 6.5
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 4.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/divergecares-com/divergecares-com-2026-11-03T130811.png
security:
- kind: domain-security
  name: Diverge Health Domain Security
  slug: divergecares-com-domain-security
  summary_line: TLSv1.3 · DMARC
slug: divergecares-com
tags:
- Company
- Health
- Community
- Primary Care
- Underserved
website: https://divergecares.com
---
