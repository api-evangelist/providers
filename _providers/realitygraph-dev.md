---
access_model:
  confidence: low
  label: Freemium
  onboarding: unknown
  pricing: freemium
  public: false
  source:
  - plans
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
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: false
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: hosted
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
    well_known_catalog: true
  schema_version: '0.2'
  score: 7.5
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 5
common:
- group: commercial
  href: https://artifacts.apis.io/realitygraph-dev/plans/realitygraph-dev-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/realitygraph-dev-plans-pricing.yml
- group: auth
  title: ''
  type: Compliance
  url: https://realitygraph.dev/trust
- group: agent
  href: https://artifacts.apis.io/realitygraph-dev/llms/realitygraph-dev-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/realitygraph-dev-llms.txt
- group: agent
  href: https://artifacts.apis.io/realitygraph-dev/mcp/realitygraph-dev-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/realitygraph-dev-mcp.yml
- group: auth
  href: https://artifacts.apis.io/realitygraph-dev/well-known/realitygraph-dev-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/realitygraph-dev-security.txt
- group: agent
  href: https://artifacts.apis.io/realitygraph-dev/well-known/realitygraph-dev-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/realitygraph-dev-well-known.yml
- group: other
  href: https://artifacts.apis.io/realitygraph-dev/hosts/realitygraph-dev-hosts.yml
  title: ''
  type: Hosts
  url: hosts/realitygraph-dev-hosts.yml
- group: auth
  title: ''
  type: Security
  url: https://realitygraph.dev/security
- group: operate
  title: ''
  type: Roadmap
  url: https://realitygraph.dev/features/roadmap
- group: company
  title: ''
  type: Newsroom
  url: https://realitygraph.dev/media/reality-graph-explainer.mp4
- group: auth
  href: https://artifacts.apis.io/realitygraph-dev/security/realitygraph-dev-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/realitygraph-dev-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/realitygraph-dev/security/realitygraph-dev-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/realitygraph-dev-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/realitygraph-dev/security/realitygraph-dev-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/realitygraph-dev-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://realitygraph.dev/
- group: commercial
  title: ''
  type: Pricing
  url: https://realitygraph.dev/pricing
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://realitygraph.dev/privacy
coverage:
  checked: '2026-11-22'
  detail: The provider's website serves only JavaScript‑rendered HTML with no machine‑readable API specifications.
  evidence:
  - status: 200
    url: https://realitygraph.dev/
  reason: js-rendered-docs
  state: unreadable
created: '2026-11-22'
description: Reality Graph provides a context layer for AI‑assisted coding workflows. It offers tools that capture, validate, and evidence code changes, enabling developers to run automated checks and human reviews together. The platform runs alongside popular coding assistants such as OpenAI Codex, Claude, Cursor, GitHub Copilot and terminal agents, focusing on local‑first data handling, verification debt measurement, and compliance with the EU AI Act. It is currently in closed beta, with solo, team, and enterprise pricing plans.
image: https://realitygraph.dev/opengraph-image
layout: provider
mcp_servers:
- description: Remote MCP server at realitygraph.dev.
  name: Reality Graph MCP Server
  slug: realitygraph-dev-mcp-yml
modified: '2026-11-22'
name: Reality Graph
nav: Providers
network: true
overview: 'Reality Graph is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Artificial Intelligence, Coding, Verification, Context, and Beta.


  Reality Graph''s developer surface includes pricing and 15 more developer resources.'
plans:
- name: Reality Graph Plans Pricing
  plan_count: 3
  slug: realitygraph-dev-plans-pricing
random_paper: 16
score:
  band: emerging
  composite: 16.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.06
      facet: regulatory
      mean: 15.1
      score: 15.5
      weight: 0.15
    base: 16.64
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 16.7
  coverage:
    artifact_dirs: 10
    catalog_earned: 39.0
    catalog_earned_first_party: 12.0
    catalog_gap: 76.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 43.6
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 70.0
    operational_transparency: 7.1
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 16.7
  provenance:
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 15.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Reality Graph Domain Security
  slug: realitygraph-dev-domain-security
  summary_line: DMARC
- kind: vulnerability-disclosure
  name: Reality Graph Vulnerability Disclosure
  slug: realitygraph-dev-vulnerability-disclosure
  summary_line: security.txt · contact published
- kind: trust-center
  name: Reality Graph Trust Center
  slug: realitygraph-dev-trust-center
  summary_line: SOC 2, ISO 27001, GDPR
slug: realitygraph-dev
tags:
- Artificial Intelligence
- Coding
- Verification
- Context
- Beta
website: https://realitygraph.dev/
---
