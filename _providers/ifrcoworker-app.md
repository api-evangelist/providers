---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - authentication
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-ready
  band_gated_from: agent-native
  dimensions:
    agent_card: conformant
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
    mcp_server: documented
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 44.0
  scored_at: '2026-12-26'
api_count: 2
apis:
- description: API documentation is behind a sign‑in wall; only preview of standards is visible without authentication.
  name: ifrcoworker API
  slug: ifrcoworker-api
- description: 'ifrCoworker API as documented publicly: 5 operations. Contract generated from the documentation by API Evangelist (2026-11-12); not the provider''s own document.'
  name: ifrCoworker API
  slug: ifrcoworker-app-api
artifact_total: 7
common:
- group: other
  href: https://artifacts.apis.io/ifrcoworker-app/capabilities/ifrcoworker-app-capability-edges.yml
  title: ifrCoworker Business Capability Map
  type: CapabilityMap
  url: capabilities/ifrcoworker-app-capability-edges.yml
- group: design
  href: https://artifacts.apis.io/ifrcoworker-app/rules/ifrcoworker-app-rules.yml
  title: ''
  type: Spectral
  url: rules/ifrcoworker-app-rules.yml
- group: design
  href: https://artifacts.apis.io/ifrcoworker-app/vocabulary/ifrcoworker-app-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/ifrcoworker-app-vocabulary.yml
- group: auth
  title: ''
  type: Security
  url: https://ifrcoworker.app/terms
- group: auth
  href: https://artifacts.apis.io/ifrcoworker-app/authentication/ifrcoworker-app-authentication.yml
  title: ''
  type: Authentication
  url: authentication/ifrcoworker-app-authentication.yml
- group: design
  href: https://artifacts.apis.io/ifrcoworker-app/conformance/ifrcoworker-app-conformance.yml
  title: ''
  type: Conformance
  url: conformance/ifrcoworker-app-conformance.yml
- group: agent
  href: https://artifacts.apis.io/ifrcoworker-app/llms/ifrcoworker-app-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/ifrcoworker-app-llms.txt
- group: other
  href: https://artifacts.apis.io/ifrcoworker-app/a2a/ifrcoworker-app-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/ifrcoworker-app-a2a.yml
- group: agent
  href: https://artifacts.apis.io/ifrcoworker-app/mcp/ifrcoworker-app-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/ifrcoworker-app-mcp.yml
- group: auth
  href: https://artifacts.apis.io/ifrcoworker-app/well-known/ifrcoworker-app-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/ifrcoworker-app-security.txt
- group: auth
  href: https://artifacts.apis.io/ifrcoworker-app/well-known/ifrcoworker-app-mcp-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/ifrcoworker-app-mcp-security.txt
- group: agent
  href: https://artifacts.apis.io/ifrcoworker-app/well-known/ifrcoworker-app-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/ifrcoworker-app-well-known.yml
- group: other
  href: https://artifacts.apis.io/ifrcoworker-app/hosts/ifrcoworker-app-hosts.yml
  title: ''
  type: Hosts
  url: hosts/ifrcoworker-app-hosts.yml
- group: auth
  href: https://artifacts.apis.io/ifrcoworker-app/security/ifrcoworker-app-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/ifrcoworker-app-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/ifrcoworker-app/security/ifrcoworker-app-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/ifrcoworker-app-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://ifrcoworker.app/
- group: docs
  title: ''
  type: Documentation
  url: https://ifrcoworker.app/api-docs/ifrs/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://ifrcoworker.app/terms
coverage:
  checked: '2026-11-12'
  detail: Documentation requires sign‑in to view full OpenAPI spec, only preview is public.
  evidence:
  - status: 200
    url: https://ifrcoworker.app/api-docs/ifrs/
  reason: js-rendered-docs
  state: unreadable
created: '2026-11-12'
description: ifrCoworker provides a rule‑based accounting colleague for AI agents, offering real‑time financial reporting, automated journal entries, XBRL tagging, and disclosure checklists. It integrates via MCP, A2A, and REST APIs, supporting continuous, machine‑assisted accounting flows for enterprises. The platform includes 31 standards, 20 tools, and comprehensive documentation, enabling seamless AI‑driven financial operations.
image: https://ifrcoworker.app/s/ifrcoworker-og.png
layout: provider
mcp_servers:
- description: Remote MCP server at mcp.ifrcoworker.app.
  name: ifrCoworker MCP Server
  slug: ifrcoworker-app-mcp-yml
modified: '2026-11-12'
name: ifrCoworker
nav: Providers
network: true
overview: 'ifrCoworker is listed with 2 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Accounting, Artificial Intelligence, Financial Reporting, IFRS, and MCP.


  The ifrCoworker catalog on APIs.io includes 1 Spectral governance ruleset.


  ifrCoworker''s developer surface includes authentication, documentation, and 16 more developer resources.'
random_paper: 3
rules:
- authorship: generated
  effective_rule_count: 69
  extends:
  - spectral:oas
  name: ifrCoworker API Rules
  rule_count: 28
  severity_counts:
    error: 26
    hint: 0
    info: 1
    warn: 1
  slug: ifrcoworker-app-rules
score:
  band: emerging
  composite: 22.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.53
      facet: regulatory
      mean: 15.1
      score: 25.3
      weight: 0.15
    base: 20.43
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 21.96
  coverage:
    artifact_dirs: 17
    catalog_earned: 37.8
    catalog_earned_first_party: 0.0
    catalog_gap: 77.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 8.5
    contract_governance: 22.0
    contract_quality: 12.0
    developer_ergonomics: 20.9
    discoverability: 76.7
    operational_transparency: 9.5
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 22.0
  provenance:
    conformance: derived
    contracts:
      callable: 0.0
      derived: 1
      marker_coverage: 100.0
      total: 1
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 25.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/ifrcoworker-app/ifrcoworker-app-2026-12-08T215916.png
security:
- kind: authentication
  name: ifrCoworker Authentication
  slug: ifrcoworker-app-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: ifrCoworker Domain Security
  slug: ifrcoworker-app-domain-security
  summary_line: TLSv1.3 · HSTS
- kind: vulnerability-disclosure
  name: ifrCoworker Vulnerability Disclosure
  slug: ifrcoworker-app-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: ifrcoworker-app
tags:
- Accounting
- Artificial Intelligence
- Financial Reporting
- IFRS
- MCP
website: https://ifrcoworker.app/
---
