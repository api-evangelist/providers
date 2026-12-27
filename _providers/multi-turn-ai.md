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
    consent_identity: signal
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
  score: 1.1
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 1
common:
- group: agent
  href: https://artifacts.apis.io/multi-turn-ai/llms/multi-turn-ai-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/multi-turn-ai-llms.txt
- group: other
  href: https://artifacts.apis.io/multi-turn-ai/hosts/multi-turn-ai-hosts.yml
  title: ''
  type: Hosts
  url: hosts/multi-turn-ai-hosts.yml
- group: other
  href: https://artifacts.apis.io/multi-turn-ai/vendors/multi-turn-ai-vendors.yml
  title: ''
  type: Vendors
  url: vendors/multi-turn-ai-vendors.yml
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/multi-turn-inc
- group: auth
  href: https://artifacts.apis.io/multi-turn-ai/security/multi-turn-ai-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/multi-turn-ai-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.multi-turn.ai/
- group: docs
  title: ''
  type: APIReference
  url: https://api.multi-turn.ai/
- group: company
  title: ''
  type: Blog
  url: https://www.multi-turn.ai/blog
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.multi-turn.ai/privacy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.multi-turn.ai/terms
coverage:
  detail: the company publishes developer documentation but serves no machine-readable contract from it
  evidence:
  - status: 200
    url: https://www.multi-turn.ai/
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-18'
description: Multi-turn Inc. builds Forget, a long‑term memory model for AI that lives with people, enabling AI agents to retain context over months. Founded in 2025 in South Korea, the company offers a memory API and dashboard for developers to plug in, providing persistent, evidence‑backed recall while keeping original conversations untouched. Multi-turn serves enterprises building companion bots and personal assistants, emphasizing privacy, data ownership, and compliance with Korean regulations.
image: https://www.multi-turn.ai/og/home.png
layout: provider
modified: '2026-11-18'
name: Multi-turn Inc.
nav: Providers
network: true
overview: 'Multi-turn Inc. is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Artificial Intelligence, Memory, Long Term, South Korea, and Startups.


  Multi-turn Inc.''s developer surface includes API reference, engineering blog, and 8 more developer resources.'
random_paper: 24
score:
  band: minimal
  composite: 9.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.08
      facet: regulatory
      mean: 15.1
      score: 7.9
      weight: 0.15
    base: 10.72
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 9.64
  coverage:
    artifact_dirs: 10
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 17.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 5.8
    discoverability: 55.4
    operational_transparency: 4.8
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - south-korea
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - japan-korea
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 9.6
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 7.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Multi-turn Inc. Domain Security
  slug: multi-turn-ai-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: multi-turn-ai
tags:
- Artificial Intelligence
- Memory
- Long Term
- South Korea
- Startups
website: https://www.multi-turn.ai/
---
