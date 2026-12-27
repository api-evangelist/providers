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
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: false
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: signal
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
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
  score: 15.8
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: YABA provides budgeting and finance tracking services.
  name: YABA API
  slug: yaba-api
artifact_total: 2
common:
- group: operate
  href: https://artifacts.apis.io/yaba-day/changelog/yaba-day-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/yaba-day-changelog.yml
- group: agent
  href: https://artifacts.apis.io/yaba-day/llms/yaba-day-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/yaba-day-llms.txt
- group: agent
  href: https://artifacts.apis.io/yaba-day/well-known/yaba-day-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/yaba-day-well-known.yml
- group: other
  href: https://artifacts.apis.io/yaba-day/hosts/yaba-day-hosts.yml
  title: ''
  type: Hosts
  url: hosts/yaba-day-hosts.yml
- group: other
  href: https://artifacts.apis.io/yaba-day/vendors/yaba-day-vendors.yml
  title: ''
  type: Vendors
  url: vendors/yaba-day-vendors.yml
- group: operate
  title: ''
  type: ChangeLog
  url: https://yaba.day/changelog
- group: auth
  href: https://artifacts.apis.io/yaba-day/security/yaba-day-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/yaba-day-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://yaba.day/
coverage:
  checked: '2026-11-29'
  detail: The provider's website and API hosts return 404 for OpenAPI files and no machine‑readable spec was found.
  evidence:
  - status: 0
    url: https://api.yaba.day/openapi.json
  - status: 404
    url: https://yaba.day/openapi.json
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-28'
description: 'yaba-day is a company surfaced via the API Evangelist harvest backlog (source: mcp-registry) and added to the network as a stub for full-pipeline profiling.'
image: https://yaba.day/assets/screens/en/desktop-overview.jpg
layout: provider
modified: '2026-11-28'
name: YABA
nav: Providers
network: true
overview: 'YABA is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Budgeting, Expense Tracking, Open Banking, and AI Assistant.


  YABA''s developer surface includes changelog and 7 more developer resources.'
random_paper: 16
score:
  band: minimal
  composite: 4.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -2.11
      facet: regulatory
      mean: 20.4
      score: 6.3
      weight: 0.15
    base: 6.5
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 4.38
  coverage:
    artifact_dirs: 10
    catalog_earned: 22.0
    catalog_earned_first_party: 0.0
    catalog_gap: 93.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 0.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 46.4
    operational_transparency: 14.3
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 4.4
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Banking & Open Finance
    regime_id: banking_open_finance
    score: 6.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: YABA Domain Security
  slug: yaba-day-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: yaba-day
tags:
- Budgeting
- Expense Tracking
- Open Banking
- AI Assistant
website: https://yaba.day/
---
