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
    agent_skills: documented
    agentic_access: false
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: false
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
    protected_resource_metadata: verified
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 19.6
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 1
common:
- group: agent
  href: https://artifacts.apis.io/ucai-net/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: agent
  href: https://artifacts.apis.io/ucai-net/well-known/ucai-net-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/ucai-net-well-known.yml
- group: other
  href: https://artifacts.apis.io/ucai-net/hosts/ucai-net-hosts.yml
  title: ''
  type: Hosts
  url: hosts/ucai-net-hosts.yml
- group: operate
  title: ''
  type: Support
  url: https://www.ucai.net/help/library?lang=zh
- group: auth
  href: https://artifacts.apis.io/ucai-net/security/ucai-net-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/ucai-net-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://ucai.net/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://www.ucai.net/help?lang=zh
- group: docs
  title: ''
  type: Documentation
  url: https://www.ucai.net/help?lang=zh
- group: company
  title: ''
  type: Blog
  url: https://www.ucai.net/blog?lang=zh
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.ucai.net/privacy.html
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.ucai.net/terms.html
coverage:
  checked: '2026-11-27'
  detail: No machine‑readable API specification was found despite the presence of a developer portal.
  evidence:
  - status: 404
    url: https://api.ucai.net/openapi.json
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-27'
description: ABS (AI Business System) is an independent product offering AI‑enhanced learning and lean management tools based on the Danaher Business System. It provides a knowledge‑engine, tool‑maps, AI agents, and workflow support for enterprises to improve processes, capture data, and drive continuous improvement across operations, leadership, and growth.
image: https://www.ucai.net/site-assets/img/og.jpg?v=538ae2535e
layout: provider
modified: '2026-11-27'
name: ABS
nav: Providers
network: true
overview: 'ABS is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Artificial Intelligence, Business, Lean Management, Learning, and Knowledge Engine.


  ABS''s developer surface includes support, documentation, engineering blog, and 8 more developer resources.'
random_paper: 30
score:
  band: minimal
  composite: 10.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.3
      facet: regulatory
      mean: 15.1
      score: 13.1
      weight: 0.15
    base: 10.88
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 10.58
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
    developer_ergonomics: 13.3
    discoverability: 48.2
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
    skills: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 13.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: ABS Domain Security
  slug: ucai-net-domain-security
  summary_line: TLSv1.3 · DMARC
slug: ucai-net
tags:
- Artificial Intelligence
- Business
- Lean Management
- Learning
- Knowledge Engine
website: https://ucai.net/
---
