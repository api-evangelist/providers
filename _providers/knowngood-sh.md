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
    agent_card: conformant
    agent_skills: partial
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: signal
    delegated_identity: false
    dns_aid_index: true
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
    protected_resource_metadata: verified
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 26.0
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 0
  human_in_the_loop: 0
  name: Known Good Agentic Access
  operation_count: 1
  slug: knowngood-sh-agentic-access
  summary_line: 1 operation
api_count: 1
apis:
- description: Search API for agent‑ready websites
  name: Known Good API
  slug: known-good
artifact_total: 6
common:
- group: agent
  href: https://artifacts.apis.io/knowngood-sh/agentic-access/knowngood-sh-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/knowngood-sh-agentic-access.yml
- group: design
  href: https://artifacts.apis.io/knowngood-sh/rules/knowngood-sh-rules.yml
  title: ''
  type: Spectral
  url: rules/knowngood-sh-rules.yml
- group: auth
  href: https://artifacts.apis.io/knowngood-sh/security/knowngood-sh-vulnerability-disclosure.yml
  title: ''
  type: Security
  url: security/knowngood-sh-vulnerability-disclosure.yml
- group: design
  href: https://artifacts.apis.io/knowngood-sh/conformance/knowngood-sh-conformance.yml
  title: ''
  type: Conformance
  url: conformance/knowngood-sh-conformance.yml
- group: agent
  href: https://artifacts.apis.io/knowngood-sh/llms/knowngood-sh-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/knowngood-sh-llms.txt
- group: other
  href: https://artifacts.apis.io/knowngood-sh/a2a/knowngood-sh-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/knowngood-sh-a2a.yml
- group: build
  href: https://artifacts.apis.io/knowngood-sh/mcp/knowngood-sh-tool-crosswalk.yml
  title: ''
  type: ToolCrosswalk
  url: mcp/knowngood-sh-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/knowngood-sh/mcp/knowngood-sh-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/knowngood-sh-mcp.yml
- group: auth
  href: https://artifacts.apis.io/knowngood-sh/well-known/knowngood-sh-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/knowngood-sh-security.txt
- group: agent
  href: https://artifacts.apis.io/knowngood-sh/well-known/knowngood-sh-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/knowngood-sh-well-known.yml
- group: other
  href: https://artifacts.apis.io/knowngood-sh/hosts/knowngood-sh-hosts.yml
  title: ''
  type: Hosts
  url: hosts/knowngood-sh-hosts.yml
- group: other
  href: https://artifacts.apis.io/knowngood-sh/vendors/knowngood-sh-vendors.yml
  title: ''
  type: Vendors
  url: vendors/knowngood-sh-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://knowngood.sh/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://knowngood.sh/privacy
- group: company
  title: ''
  type: Newsroom
  url: https://knowngood.sh/type/media
- group: docs
  title: ''
  type: Documentation
  url: https://knowngood.sh/type/documentation
- group: company
  title: ''
  type: Blog
  url: https://knowngood.sh/type/blog
- group: docs
  title: ''
  type: APIReference
  url: https://knowngood.sh/.well-known/api-catalog
- group: auth
  href: https://artifacts.apis.io/knowngood-sh/security/knowngood-sh-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/knowngood-sh-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/knowngood-sh/security/knowngood-sh-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/knowngood-sh-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://knowngood.sh/
- group: agent
  title: Agent Skills Index
  type: AgentSkills
  url: https://knowngood.sh/.well-known/agent-skills/index.json
- group: agent
  title: Agent Skills Index
  type: AgentSkills
  url: https://knowngood.sh/.well-known/skills/index.json
created: '2026-11-13'
description: Known Good provides an index of agent‑ready websites, offering markdown versions of pages, llms.txt listings, an OpenAPI catalog, and MCP server endpoints. It enables AI agents to read, act on, and integrate web content safely, with transparent probing, privacy policies, and open tools for developers.
layout: provider
mcp_servers:
- description: Remote MCP server at knowngood.sh.
  name: Known Good MCP Server
  slug: knowngood-sh-mcp-yml
modified: '2026-11-13'
name: Known Good
nav: Providers
network: true
overview: 'Known Good is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Artificial Intelligence, Index, Web, and Open Source.


  The Known Good catalog on APIs.io includes 1 Spectral governance ruleset.


  Known Good''s developer surface includes documentation, engineering blog, API reference, and 20 more developer resources.'
random_paper: 6
rules:
- authorship: generated
  effective_rule_count: 74
  extends:
  - spectral:oas
  name: Known Good API Rules
  rule_count: 33
  severity_counts:
    error: 31
    hint: 0
    info: 1
    warn: 1
  slug: knowngood-sh-rules
score:
  band: emerging
  composite: 21.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.21
      facet: regulatory
      mean: 15.1
      score: 29.8
      weight: 0.15
    base: 19.3
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 21.5
  coverage:
    artifact_dirs: 16
    catalog_earned: 34.5
    catalog_earned_first_party: 0.0
    catalog_gap: 80.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 17.0
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 24.9
    discoverability: 75.0
    operational_transparency: 9.5
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 21.5
  provenance:
    agentic_access: derived
    conformance: derived
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 29.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/knowngood-sh/knowngood-sh-2026-12-08T223142.png
security:
- kind: domain-security
  name: Known Good Domain Security
  slug: knowngood-sh-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC
- kind: vulnerability-disclosure
  name: Known Good Vulnerability Disclosure
  slug: knowngood-sh-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: knowngood-sh
tags:
- Artificial Intelligence
- Index
- Web
- Open Source
website: https://knowngood.sh/
---
