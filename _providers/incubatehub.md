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
api_count: 1
apis:
- description: IncubateHub provides an open‑innovation platform connecting enterprises with startups. No public machine‑readable API specification is available.
  name: IncubateHub API
  slug: incubatehub-api
artifact_total: 2
common:
- group: agent
  href: https://artifacts.apis.io/incubatehub/llms/incubatehub-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/incubatehub-llms.txt
- group: other
  href: https://artifacts.apis.io/incubatehub/hosts/incubatehub-hosts.yml
  title: ''
  type: Hosts
  url: hosts/incubatehub-hosts.yml
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://incubatehub.com/privacy-policy
- group: start
  title: ''
  type: Login
  url: https://incubatehub.com/login
- group: company
  title: ''
  type: Blog
  url: https://incubatehub.com/blog
- group: auth
  href: https://artifacts.apis.io/incubatehub/security/incubatehub-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/incubatehub-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://incubatehub.com/
coverage:
  checked: '2026-12-04'
  detail: The provider's website offers no machine‑readable API specification or documentation.
  evidence:
  - status: 200
    url: https://incubatehub.com/
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-12-04'
description: IncubateHub is an open‑innovation and corporate venturing platform that connects enterprises with startup solutions. Founded in 2016, it operates across India, Singapore, ANZ and APAC, helping Fortune 1000 companies run innovation programs, paid pilots and scouting initiatives. The platform hosts a community of over 120,000 startups and has delivered more than 986 paid pilots worth over $14 million, enabling enterprises to accelerate product development, market entry and digital transformation.
image: https://incubatehub.com/images/hub/banner.png
layout: provider
modified: '2026-12-04'
name: IncubateHub
nav: Providers
network: true
overview: 'IncubateHub is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Open Innovation, Corporate Venturing, Startup Community, and Asia Pacific.


  IncubateHub''s developer surface includes engineering blog and 6 more developer resources.'
random_paper: 2
score:
  band: minimal
  composite: 8.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.38
      facet: regulatory
      mean: 15.1
      score: 5.9
      weight: 0.15
    base: 9.82
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 8.44
  coverage:
    artifact_dirs: 10
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 19.1
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 2.3
    discoverability: 55.4
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 8.4
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 5.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/incubatehub/incubatehub-2026-12-08T220325.png
security:
- kind: domain-security
  name: IncubateHub Domain Security
  slug: incubatehub-domain-security
  summary_line: TLSv1.2 · HSTS · DMARC
slug: incubatehub
tags:
- Open Innovation
- Corporate Venturing
- Startup Community
- Asia Pacific
website: https://incubatehub.com/
---
