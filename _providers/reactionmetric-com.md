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
    mcp_server: documented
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
  score: 0.8
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Provides reaction time benchmark endpoints as documented.
  name: ReactionMetric API
  slug: reactionmetric-api
artifact_total: 3
common:
- group: agent
  href: https://artifacts.apis.io/reactionmetric-com/llms/reactionmetric-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/reactionmetric-com-llms.txt
- group: agent
  href: https://artifacts.apis.io/reactionmetric-com/mcp/reactionmetric-com-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/reactionmetric-com-mcp.yml
- group: other
  href: https://artifacts.apis.io/reactionmetric-com/hosts/reactionmetric-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/reactionmetric-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/reactionmetric-com/vendors/reactionmetric-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/reactionmetric-com-vendors.yml
- group: docs
  title: ''
  type: Documentation
  url: https://reactionmetric.com/guides/reaction-time-by-age/
- group: auth
  href: https://artifacts.apis.io/reactionmetric-com/security/reactionmetric-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/reactionmetric-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://reactionmetric.com/
- group: company
  title: ''
  type: About
  url: https://reactionmetric.com/about/
- group: other
  title: ''
  type: Methodology
  url: https://reactionmetric.com/methodology/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://reactionmetric.com/privacy/
coverage:
  checked: '2026-11-22'
  detail: Documentation is public but no machine‑readable OpenAPI, GraphQL, AsyncAPI, gRPC or WSDL spec was found.
  evidence:
  - status: 200
    url: https://reactionmetric.com/
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-22'
description: ReactionMetric provides a suite of browser‑based reaction time and performance benchmarks, offering visual, auditory, and motor tests such as simple reaction time, reflex, CPS, F1‑style starts, sound, keyboard, and double‑click diagnostics. The platform emphasizes transparent methodology, local personal history, shareable challenges, and opt‑in first‑party benchmarking to help users understand their performance across devices and browsers. Contact privacy@reactionmetric.com for data requests.
image: https://reactionmetric.com/assets/brand/og-default.png
layout: provider
mcp_servers:
- description: Remote MCP server at reactionmetric.com.
  name: ReactionMetric MCP Server
  slug: reactionmetric-com-mcp-yml
modified: '2026-11-22'
name: ReactionMetric
nav: Providers
network: true
overview: 'ReactionMetric is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Reaction Time, Browser Benchmark, Performance Test, Visual Test, and Auditory Test.


  ReactionMetric''s developer surface includes documentation and 9 more developer resources.'
random_paper: 21
score:
  band: minimal
  composite: 8.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.38
      facet: regulatory
      mean: 15.1
      score: 5.9
      weight: 0.15
    base: 10.23
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 8.85
  coverage:
    artifact_dirs: 7
    catalog_earned: 32.0
    catalog_earned_first_party: 0.0
    catalog_gap: 83.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 8.5
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 9.3
    discoverability: 66.7
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 8.9
  provenance:
    mcp: derived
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
security:
- kind: domain-security
  name: ReactionMetric Domain Security
  slug: reactionmetric-com-domain-security
  summary_line: TLSv1.3 · DMARC
slug: reactionmetric-com
tags:
- Reaction Time
- Browser Benchmark
- Performance Test
- Visual Test
- Auditory Test
- Keyboard Test
- Mouse Diagnostic
website: https://reactionmetric.com/
---
