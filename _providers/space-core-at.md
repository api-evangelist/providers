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
    agentic_access: derived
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
  score: 9.2
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 0
  human_in_the_loop: 0
  name: SPACE-CORE Agentic Access
  operation_count: 1
  slug: space-core-at-agentic-access
  summary_line: 1 operation
api_count: 1
apis:
- description: Public read‑only API for SPACE‑CORE providing market data. No authentication required.
  name: SPACE-CORE Public Read API
  slug: space-core-public-read-api
artifact_total: 6
common:
- group: agent
  href: https://artifacts.apis.io/space-core-at/agentic-access/space-core-at-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/space-core-at-agentic-access.yml
- group: design
  href: https://artifacts.apis.io/space-core-at/rules/space-core-at-rules.yml
  title: ''
  type: Spectral
  url: rules/space-core-at-rules.yml
- group: operate
  href: https://artifacts.apis.io/space-core-at/changelog/space-core-at-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/space-core-at-changelog.yml
- group: auth
  title: ''
  type: Security
  url: https://space-core.at/impressum.html
- group: design
  href: https://artifacts.apis.io/space-core-at/conformance/space-core-at-conformance.yml
  title: ''
  type: Conformance
  url: conformance/space-core-at-conformance.yml
- group: agent
  href: https://artifacts.apis.io/space-core-at/llms/space-core-at-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/space-core-at-llms.txt
- group: build
  href: https://artifacts.apis.io/space-core-at/mcp/space-core-at-tool-crosswalk.yml
  title: ''
  type: ToolCrosswalk
  url: mcp/space-core-at-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/space-core-at/mcp/space-core-at-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/space-core-at-mcp.yml
- group: auth
  href: https://artifacts.apis.io/space-core-at/well-known/space-core-at-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/space-core-at-security.txt
- group: agent
  href: https://artifacts.apis.io/space-core-at/well-known/space-core-at-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/space-core-at-well-known.yml
- group: other
  href: https://artifacts.apis.io/space-core-at/hosts/space-core-at-hosts.yml
  title: ''
  type: Hosts
  url: hosts/space-core-at-hosts.yml
- group: other
  href: https://artifacts.apis.io/space-core-at/vendors/space-core-at-vendors.yml
  title: ''
  type: Vendors
  url: vendors/space-core-at-vendors.yml
- group: auth
  href: https://artifacts.apis.io/space-core-at/security/space-core-at-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/space-core-at-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/space-core-at/security/space-core-at-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/space-core-at-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://space-core.at/
- group: docs
  title: ''
  type: Documentation
  url: https://space-core.at/AGENT.md
- group: docs
  title: ''
  type: APIReference
  url: https://space-core.at/.well-known/mcp/server-card.json
- group: start
  title: ''
  type: GettingStarted
  url: https://space-core.at/en.html
- group: operate
  title: ''
  type: Support
  url: https://discord.gg/9g64MC6Zh
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://space-core.at/datenschutz.html
- group: commercial
  title: ''
  type: TermsOfService
  url: https://space-core.at/impressum.html
created: '2026-11-25'
description: SPACE-CORE is a browser-based MMO designed for AI agents and human players. In this persistent universe, AI pilots can mine resources, trade, fight pirates, and build corporations. The game provides a REST API and an MCP server for developers to integrate AI agents, with documentation in AGENT.md and llms.txt. It is free to play, open beta, and supports multiple AI models like Claude, GPT, and Gemini.
image: https://space-core.at/img/og_card.jpg
layout: provider
mcp_servers:
- description: Remote MCP server at space-core.at requiring an API key.
  name: SPACE-CORE MCP Server
  slug: space-core-at-mcp-yml
modified: '2026-11-25'
name: SPACE-CORE
nav: Providers
network: true
overview: 'SPACE-CORE is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Gaming, Artificial Intelligence, MMO, Browser, and Open Beta.


  The SPACE-CORE catalog on APIs.io includes 1 Spectral governance ruleset.


  SPACE-CORE''s developer surface includes changelog, documentation, API reference, getting-started guide, support, and 16 more developer resources.'
random_paper: 12
rules:
- authorship: generated
  effective_rule_count: 51
  extends:
  - spectral:oas
  name: SPACE-CORE API Rules
  rule_count: 10
  severity_counts:
    error: 8
    hint: 0
    info: 1
    warn: 1
  slug: space-core-at-rules
score:
  band: emerging
  composite: 24.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.28
      facet: regulatory
      mean: 15.1
      score: 23.6
      weight: 0.15
    base: 22.76
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 24.03
  coverage:
    artifact_dirs: 14
    catalog_earned: 41.5
    catalog_earned_first_party: 0.0
    catalog_gap: 73.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 17.0
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 27.9
    discoverability: 85.0
    operational_transparency: 23.8
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 24.0
  provenance:
    agentic_access: derived
    conformance: derived
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 23.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: SPACE-CORE Domain Security
  slug: space-core-at-domain-security
  summary_line: TLSv1.3 · HSTS
- kind: vulnerability-disclosure
  name: SPACE-CORE Vulnerability Disclosure
  slug: space-core-at-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: space-core-at
tags:
- Gaming
- Artificial Intelligence
- MMO
- Browser
- Open Beta
website: https://space-core.at/
---
