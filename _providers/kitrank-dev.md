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
    agent_card: flavored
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
    well_known_catalog: true
  schema_version: '0.2'
  score: 4.2
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 1
common:
- group: agent
  href: https://artifacts.apis.io/kitrank-dev/llms/kitrank-dev-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/kitrank-dev-llms.txt
- group: other
  href: https://artifacts.apis.io/kitrank-dev/a2a/kitrank-dev-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/kitrank-dev-a2a.yml
- group: agent
  href: https://artifacts.apis.io/kitrank-dev/well-known/kitrank-dev-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/kitrank-dev-well-known.yml
- group: other
  href: https://artifacts.apis.io/kitrank-dev/hosts/kitrank-dev-hosts.yml
  title: ''
  type: Hosts
  url: hosts/kitrank-dev-hosts.yml
- group: other
  href: https://artifacts.apis.io/kitrank-dev/vendors/kitrank-dev-vendors.yml
  title: ''
  type: Vendors
  url: vendors/kitrank-dev-vendors.yml
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://kitrank.dev/privacy.html
- group: auth
  href: https://artifacts.apis.io/kitrank-dev/security/kitrank-dev-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/kitrank-dev-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://kitrank.dev/
coverage:
  checked: '2026-11-13'
  detail: No OpenAPI, AsyncAPI, GraphQL, or other machine‑readable contract was found despite probing the API host and docs page.
  evidence:
  - status: 200
    url: https://kitrank.dev/
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-13'
description: KitRank provides a curated collection of real AI use cases, complete with source references, cost estimates, setup prompts, and difficulty ratings. It aggregates 1965 use cases from creators, builders, and operators, offering searchable, copy‑ready prompts to help developers quickly implement AI agents in various domains such as productivity, finance, health, and entertainment.
image: https://kitrank.dev/og.jpg
layout: provider
modified: '2026-11-13'
name: KitRank
nav: Providers
network: true
overview: KitRank is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Artificial Intelligence, Use Cases, Prompt Engineering, Productivity, and Finance.
random_paper: 0
score:
  band: minimal
  composite: 5.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.44
      facet: regulatory
      mean: 15.1
      score: 5.5
      weight: 0.15
    base: 7.24
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 5.8
  coverage:
    artifact_dirs: 10
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 8.5
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 55.4
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 5.8
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 5.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/kitrank-dev/kitrank-dev-2026-12-08T222920.png
security:
- kind: domain-security
  name: KitRank Domain Security
  slug: kitrank-dev-domain-security
  summary_line: TLSv1.3 · HSTS
slug: kitrank-dev
tags:
- Artificial Intelligence
- Use Cases
- Prompt Engineering
- Productivity
- Finance
- Entertainment
website: https://kitrank.dev/
---
