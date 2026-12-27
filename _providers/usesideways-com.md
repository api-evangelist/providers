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
    auth_clarity: false
    cli: na
    consent_identity: signal
    delegated_identity: false
    dns_aid_index: true
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: false
    event_surface_described: false
    idempotency: false
    markdown_negotiation: true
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
  score: 5.9
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 1
common:
- group: agent
  href: https://artifacts.apis.io/usesideways-com/llms/usesideways-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/usesideways-com-llms.txt
- group: agent
  href: https://artifacts.apis.io/usesideways-com/well-known/usesideways-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/usesideways-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/usesideways-com/hosts/usesideways-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/usesideways-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/usesideways-com/vendors/usesideways-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/usesideways-com-vendors.yml
- group: auth
  href: https://artifacts.apis.io/usesideways-com/security/usesideways-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/usesideways-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://usesideways.com/
coverage:
  detail: the company publishes no developer documentation host and no machine-readable contract on its own domain
  evidence:
  - status: null
    url: https://usesideways.com/mcp
  - status: 200
    url: https://usesideways.com/
  reason: no-developer-program
  state: none
created: '2026-11-27'
description: Sideways is a creativity tool for AI that provides unexpected questions and lateral‑thinking prompts to help break through creative blocks. It offers categories like Reframe, Reduce, Expand, Disrupt, Embody, and Pause, letting users “use sideways” to shift perspective and unlock new ideas for tasks such as test‑suite performance, debugging, or brainstorming.
image: https://usesideways.com/img/og-image.png
layout: provider
modified: '2026-11-27'
name: Sideways
nav: Providers
network: true
overview: Sideways is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Artificial Intelligence, Creativity, Lateral Thinking, Prompt Engineering, and Tool.
random_paper: 10
score:
  band: minimal
  composite: 3.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -2.11
      facet: regulatory
      mean: 15.1
      score: 1.0
      weight: 0.15
    base: 5.54
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 3.43
  coverage:
    artifact_dirs: 8
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 0.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 55.4
    operational_transparency: 0.0
  previous_composite: 3.4
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 1.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Sideways Domain Security
  slug: usesideways-com-domain-security
  summary_line: TLSv1.3 · DNSSEC
slug: usesideways-com
tags:
- Artificial Intelligence
- Creativity
- Lateral Thinking
- Prompt Engineering
- Tool
website: https://usesideways.com/
---
