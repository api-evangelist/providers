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
  score: 18.3
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 1
common:
- group: agent
  href: https://artifacts.apis.io/llm-bus-com/well-known/llm-bus-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/llm-bus-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/llm-bus-com/hosts/llm-bus-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/llm-bus-com-hosts.yml
- group: auth
  href: https://artifacts.apis.io/llm-bus-com/security/llm-bus-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/llm-bus-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://llm-bus.com/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://llm-bus.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://llm-bus.com/privacy
- group: commercial
  title: ''
  type: Pricing
  url: https://llm-bus.com/#pricing
coverage:
  checked: '2026-11-17'
  detail: No OpenAPI, AsyncAPI, GraphQL, or other machine‑readable contract was found despite probing common spec endpoints on api.llm-bus.com.
  evidence:
  - status: 0
    url: https://api.llm-bus.com/openapi.json
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-17'
description: LLM Bus provides a collaborative platform where teams and AI agents work together in a shared space. Users can coordinate tasks, decisions, and project workflows, allowing AI agents to hand off work to human teammates seamlessly. The service offers free beta access, integrates with tools like Claude, Cursor, and GitHub, and aims to introduce usage‑based pricing in the future. It emphasizes no‑card sign‑up, real‑time decision making, and a unified board for both people and AI agents.
layout: provider
modified: '2026-11-17'
name: LLM Bus
nav: Providers
network: true
overview: 'LLM Bus is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Collaboration, Artificial Intelligence, Productivity, Free Beta, and Teamwork.


  LLM Bus'' developer surface includes pricing and 6 more developer resources.'
random_paper: 24
score:
  band: minimal
  composite: 8.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.25
      facet: regulatory
      mean: 15.1
      score: 13.4
      weight: 0.15
    base: 8.72
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 8.47
  coverage:
    artifact_dirs: 9
    catalog_earned: 25.0
    catalog_earned_first_party: 0.0
    catalog_gap: 90.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 21.3
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 44.6
    operational_transparency: 0.0
  previous_composite: 8.5
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 13.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/llm-bus-com/llm-bus-com-2026-12-08T225032.png
security:
- kind: domain-security
  name: LLM Bus Domain Security
  slug: llm-bus-com-domain-security
  summary_line: TLSv1.3 · DMARC
slug: llm-bus-com
tags:
- Collaboration
- Artificial Intelligence
- Productivity
- Free Beta
- Teamwork
website: https://llm-bus.com/
---
