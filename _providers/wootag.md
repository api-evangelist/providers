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
- group: agent
  href: https://artifacts.apis.io/wootag/llms/wootag-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/wootag-llms.txt
- group: other
  href: https://artifacts.apis.io/wootag/hosts/wootag-hosts.yml
  title: ''
  type: Hosts
  url: hosts/wootag-hosts.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.wootag.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.wootag.com/privacy-policy
- group: start
  title: ''
  type: Login
  url: https://www.wootag.com/signin/
- group: company
  title: ''
  type: Blog
  url: https://www.wootag.com/blog/
- group: auth
  href: https://artifacts.apis.io/wootag/security/wootag-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/wootag-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.wootag.com
coverage:
  checked: '2026-12-17'
  detail: No OpenAPI, AsyncAPI, GraphQL, or other machine‑readable contract found on api.wootag.com despite probing common spec endpoints.
  evidence:
  - status: 404
    url: https://api.wootag.com/openapi.json
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-12-17'
description: Wootag provides a signal orchestration platform that turns live data from sports, markets, weather, news and other real‑time events into automated, contextual marketing campaigns across social, programmatic, push and messaging channels. Brands use Wootag to capture unclaimed moments, personalize creative, and deliver real‑time engagement at scale, supporting sectors such as finance, sports, consumer goods, travel and B2B.
image: https://cdn.wootag.com/generic/images/og-moments.png
layout: provider
modified: '2026-12-17'
name: Wootag
nav: Providers
network: true
overview: 'Wootag is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Marketing, Real-Time, Signal-Orchestration, and B2B.


  Wootag''s developer surface includes engineering blog and 7 more developer resources.'
random_paper: 17
score:
  band: minimal
  composite: 10.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.94
      facet: regulatory
      mean: 15.1
      score: 8.8
      weight: 0.15
    base: 11.54
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 10.6
  coverage:
    artifact_dirs: 9
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 27.7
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
  previous_composite: 10.6
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 8.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Wootag Domain Security
  slug: wootag-domain-security
  summary_line: TLSv1.2 · DMARC
slug: wootag
tags:
- Company
- Marketing
- Real-Time
- Signal-Orchestration
- B2B
website: https://www.wootag.com
---
