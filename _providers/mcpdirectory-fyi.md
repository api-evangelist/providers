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
    agent_skills: platform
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
  score: 12.1
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 0
  human_in_the_loop: 0
  name: MCPDirectory Agentic Access
  operation_count: 1
  slug: mcpdirectory-fyi-agentic-access
  summary_line: 1 operation
api_count: 1
apis:
- description: Read‑only free API for searching MCP server listings. No API key required.
  name: MCPDirectory API
  slug: mcpdirectory-api
artifact_total: 5
common:
- group: agent
  href: https://artifacts.apis.io/mcpdirectory-fyi/agentic-access/mcpdirectory-fyi-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/mcpdirectory-fyi-agentic-access.yml
- group: design
  href: https://artifacts.apis.io/mcpdirectory-fyi/rules/mcpdirectory-fyi-rules.yml
  title: ''
  type: Spectral
  url: rules/mcpdirectory-fyi-rules.yml
- group: agent
  href: https://artifacts.apis.io/mcpdirectory-fyi/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/mcpdirectory-fyi/conformance/mcpdirectory-fyi-conformance.yml
  title: ''
  type: Conformance
  url: conformance/mcpdirectory-fyi-conformance.yml
- group: agent
  href: https://artifacts.apis.io/mcpdirectory-fyi/llms/mcpdirectory-fyi-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/mcpdirectory-fyi-llms.txt
- group: other
  href: https://artifacts.apis.io/mcpdirectory-fyi/a2a/mcpdirectory-fyi-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/mcpdirectory-fyi-a2a.yml
- group: auth
  href: https://artifacts.apis.io/mcpdirectory-fyi/well-known/mcpdirectory-fyi-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/mcpdirectory-fyi-security.txt
- group: agent
  href: https://artifacts.apis.io/mcpdirectory-fyi/well-known/mcpdirectory-fyi-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/mcpdirectory-fyi-well-known.yml
- group: other
  href: https://artifacts.apis.io/mcpdirectory-fyi/hosts/mcpdirectory-fyi-hosts.yml
  title: ''
  type: Hosts
  url: hosts/mcpdirectory-fyi-hosts.yml
- group: other
  href: https://artifacts.apis.io/mcpdirectory-fyi/vendors/mcpdirectory-fyi-vendors.yml
  title: ''
  type: Vendors
  url: vendors/mcpdirectory-fyi-vendors.yml
- group: auth
  title: ''
  type: Security
  url: https://mcpdirectory.fyi/category/security
- group: company
  title: ''
  type: Newsroom
  url: https://mcpdirectory.fyi/news
- group: auth
  href: https://artifacts.apis.io/mcpdirectory-fyi/security/mcpdirectory-fyi-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/mcpdirectory-fyi-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/mcpdirectory-fyi/security/mcpdirectory-fyi-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/mcpdirectory-fyi-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://mcpdirectory.fyi
- group: docs
  title: ''
  type: Documentation
  url: https://mcpdirectory.fyi/developers
- group: docs
  title: ''
  type: APIReference
  url: https://mcpdirectory.fyi/api/v1/openapi.json
- group: start
  title: ''
  type: GettingStarted
  url: https://mcpdirectory.fyi/guides/start-with-an-mcp-server
- group: operate
  title: ''
  type: Support
  url: https://mcpdirectory.fyi/support
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://mcpdirectory.fyi/privacy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://mcpdirectory.fyi/terms
- group: commercial
  title: ''
  type: Pricing
  url: https://mcpdirectory.fyi/guides/mcp-server-pricing
coverage:
  detail: the company publishes developer documentation but serves no machine-readable contract from it
  evidence:
  - status: null
    url: https://mcpdirectory.fyi/mcp
  - status: 200
    url: https://mcpdirectory.fyi
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-16'
description: MCPDirectory is a directory of Model Context Protocol (MCP) servers, providing a searchable catalog of tools and data connections for AI assistants and developers. It aggregates listings from various sources, offers free, no‑key API access, and publishes guides, pricing information, and support resources to help users find and evaluate MCP servers.
image: https://mcpdirectory.fyi/og
layout: provider
modified: '2026-11-16'
name: MCPDirectory
nav: Providers
network: true
overview: 'MCPDirectory is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Directory, MCP, Open Data, and Tools.


  The MCPDirectory catalog on APIs.io includes 1 Spectral governance ruleset.


  MCPDirectory''s developer surface includes documentation, API reference, getting-started guide, support, pricing, and 17 more developer resources.'
random_paper: 34
rules:
- authorship: generated
  effective_rule_count: 69
  extends:
  - spectral:oas
  name: MCPDirectory API Rules
  rule_count: 28
  severity_counts:
    error: 26
    hint: 0
    info: 1
    warn: 1
  slug: mcpdirectory-fyi-rules
score:
  band: thin
  composite: 27.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.98
      facet: regulatory
      mean: 13.3
      score: 26.5
      weight: 0.15
    base: 25.59
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 27.57
  coverage:
    artifact_dirs: 16
    catalog_earned: 36.5
    catalog_earned_first_party: 0.0
    catalog_gap: 78.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 25.5
    contract_governance: 31.8
    contract_quality: 0.0
    developer_ergonomics: 38.8
    discoverability: 76.8
    operational_transparency: 9.5
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 27.6
  provenance:
    agentic_access: derived
    conformance: first-party
    mcp: derived
    skills: unknown
  regulatory:
    applies: true
    matched_via: tags
    regime: Government & Public Sector
    regime_id: government
    score: 26.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/mcpdirectory-fyi/mcpdirectory-fyi-2026-12-08T230436.png
security:
- kind: domain-security
  name: MCPDirectory Domain Security
  slug: mcpdirectory-fyi-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: MCPDirectory Vulnerability Disclosure
  slug: mcpdirectory-fyi-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: mcpdirectory-fyi
tags:
- Directory
- MCP
- Open Data
- Tools
website: https://mcpdirectory.fyi
---
