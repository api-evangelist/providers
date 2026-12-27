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
    agent_card: flavored
    agent_skills: false
    agentic_access: derived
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
  score: 11.7
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 1
  human_in_the_loop: 0
  name: objekts Agentic Access
  operation_count: 4
  slug: objekts-ai-agentic-access
  summary_line: 4 operations · 1 acting
api_count: 1
apis:
- description: Public API for objekts Production Desk
  name: Production Desk
  slug: production-desk
artifact_total: 5
common:
- group: agent
  href: https://artifacts.apis.io/objekts-ai/agentic-access/objekts-ai-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/objekts-ai-agentic-access.yml
- group: design
  href: https://artifacts.apis.io/objekts-ai/rules/objekts-ai-rules.yml
  title: ''
  type: Spectral
  url: rules/objekts-ai-rules.yml
- group: design
  href: https://artifacts.apis.io/objekts-ai/conformance/objekts-ai-conformance.yml
  title: ''
  type: Conformance
  url: conformance/objekts-ai-conformance.yml
- group: agent
  href: https://artifacts.apis.io/objekts-ai/llms/objekts-ai-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/objekts-ai-llms.txt
- group: other
  href: https://artifacts.apis.io/objekts-ai/a2a/objekts-ai-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/objekts-ai-a2a.yml
- group: agent
  href: https://artifacts.apis.io/objekts-ai/mcp/objekts-ai-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/objekts-ai-mcp.yml
- group: auth
  href: https://artifacts.apis.io/objekts-ai/well-known/objekts-ai-mcp-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/objekts-ai-mcp-security.txt
- group: agent
  href: https://artifacts.apis.io/objekts-ai/well-known/objekts-ai-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/objekts-ai-well-known.yml
- group: other
  href: https://artifacts.apis.io/objekts-ai/hosts/objekts-ai-hosts.yml
  title: ''
  type: Hosts
  url: hosts/objekts-ai-hosts.yml
- group: other
  href: https://artifacts.apis.io/objekts-ai/vendors/objekts-ai-vendors.yml
  title: ''
  type: Vendors
  url: vendors/objekts-ai-vendors.yml
- group: company
  title: ''
  type: Newsroom
  url: https://objekts.ai/media/approved/presentations/objekts_ru.pdf
- group: auth
  href: https://artifacts.apis.io/objekts-ai/security/objekts-ai-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/objekts-ai-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://objekts.ai/
created: '2026-11-19'
description: Objekts is a visual solutions studio offering creative production services, including advertising films, visual effects, animation, and screen video. They work with agencies and brands worldwide, providing live‑action, computer‑graphics, generative imagery, and hybrid productions. Their team covers direction, production, editing, colour, sound, and rights management, delivering tailored visual content for campaigns and projects.
image: https://objekts.ai/media/approved/og-cover-v36.png
layout: provider
mcp_servers:
- description: Remote MCP server at mcp.objekts.ai.
  name: objekts MCP Server
  slug: objekts-ai-mcp-yml
modified: '2026-11-19'
name: objekts
nav: Providers
network: true
overview: 'objekts is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Visual, Production, Advertising, Animation, and VFX.


  The objekts catalog on APIs.io includes 1 Spectral governance ruleset.'
random_paper: 1
rules:
- authorship: generated
  effective_rule_count: 65
  extends:
  - spectral:oas
  name: objekts API Rules
  rule_count: 24
  severity_counts:
    error: 22
    hint: 0
    info: 1
    warn: 1
  slug: objekts-ai-rules
score:
  band: emerging
  composite: 11.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.57
      facet: regulatory
      mean: 15.1
      score: 11.3
      weight: 0.15
    base: 12.09
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 11.52
  coverage:
    artifact_dirs: 13
    catalog_earned: 41.5
    catalog_earned_first_party: 0.0
    catalog_gap: 73.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 0.0
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 86.7
    operational_transparency: 9.5
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 11.5
  provenance:
    agentic_access: derived
    conformance: derived
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 11.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: objekts Domain Security
  slug: objekts-ai-domain-security
  summary_line: TLSv1.3 · HSTS
slug: objekts-ai
tags:
- Visual
- Production
- Advertising
- Animation
- VFX
website: https://objekts.ai/
---
