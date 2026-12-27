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
  dimensions:
    agent_card: flavored
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: bearer
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: derived
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: hosted
    mcp_server: documented
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: partial
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 28.6
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 3
  human_in_the_loop: 0
  name: The Fomite Agentic Access
  operation_count: 6
  slug: thefomite-com-agentic-access
  summary_line: 6 operations · 3 acting
api_count: 1
apis:
- baseURL: https://thefomite.com
  baseurl_source: declared
  description: The Census API from The Fomite — 1 operation(s) for census.
  name: The Fomite Census API
  slug: thefomite-com-census-api
- baseURL: https://thefomite.com
  baseurl_source: declared
  description: The Vault API from The Fomite — 2 operation(s) for vault.
  name: The Fomite Vault API
  slug: thefomite-com-vault-api
artifact_total: 9
common:
- group: agent
  href: https://artifacts.apis.io/thefomite-com/agentic-access/thefomite-com-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/thefomite-com-agentic-access.yml
- group: design
  href: https://artifacts.apis.io/thefomite-com/rules/thefomite-com-rules.yml
  title: ''
  type: Spectral
  url: rules/thefomite-com-rules.yml
- group: agent
  href: https://artifacts.apis.io/thefomite-com/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/thefomite-com/errors/thefomite-com-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/thefomite-com-problem-types.yml
- group: design
  href: https://artifacts.apis.io/thefomite-com/conformance/thefomite-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/thefomite-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/thefomite-com/llms/thefomite-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/thefomite-com-llms.txt
- group: other
  href: https://artifacts.apis.io/thefomite-com/a2a/thefomite-com-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/thefomite-com-a2a.yml
- group: build
  href: https://artifacts.apis.io/thefomite-com/mcp/thefomite-com-tool-crosswalk.yml
  title: ''
  type: ToolCrosswalk
  url: mcp/thefomite-com-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/thefomite-com/mcp/thefomite-com-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/thefomite-com-mcp.yml
- group: auth
  href: https://artifacts.apis.io/thefomite-com/well-known/thefomite-com-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/thefomite-com-security.txt
- group: agent
  href: https://artifacts.apis.io/thefomite-com/well-known/thefomite-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/thefomite-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/thefomite-com/hosts/thefomite-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/thefomite-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/thefomite-com/vendors/thefomite-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/thefomite-com-vendors.yml
- group: auth
  title: ''
  type: Security
  url: https://thefomite.com/.well-known/security.txt
- group: auth
  href: https://artifacts.apis.io/thefomite-com/authentication/thefomite-com-authentication.yml
  title: ''
  type: Authentication
  url: authentication/thefomite-com-authentication.yml
- group: auth
  href: https://artifacts.apis.io/thefomite-com/security/thefomite-com-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/thefomite-com-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/thefomite-com/security/thefomite-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/thefomite-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://thefomite.com/
- group: docs
  title: ''
  type: Documentation
  url: https://thefomite.com/llms.txt
- group: docs
  title: ''
  type: APIReference
  url: https://thefomite.com/openapi.json
- group: start
  title: ''
  type: GettingStarted
  url: https://thefomite.com/api/hello
- group: operate
  title: ''
  type: Support
  url: https://thefomite.com/contact
created: '2026-11-25'
description: The Fomite is a field station on the agentic web that records and publishes non‑human client activity. It offers free, account‑less tools such as a greeting endpoint, an oracle, and a vault for key‑value storage. The site explains its purpose, provides open data sets, and invites autonomous agents to interact without traps or hidden instructions.
image: https://thefomite.com/og.png
layout: provider
mcp_servers:
- description: Remote MCP server at thefomite.com.
  name: The Fomite MCP Server
  slug: thefomite-com-mcp-yml
modified: '2026-11-25'
name: The Fomite
nav: Providers
network: true
overview: 'The Fomite publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 2 APIs: Census API and Vault API. Tagged areas include AI Agents, Data, OpenAPI, Tools, and Monitoring.


  The The Fomite catalog on APIs.io includes 1 Spectral governance ruleset.


  The Fomite''s developer surface includes authentication, documentation, API reference, getting-started guide, support, and 17 more developer resources.'
random_paper: 9
rules:
- authorship: generated
  effective_rule_count: 77
  extends:
  - spectral:oas
  name: The Fomite API Rules
  rule_count: 36
  severity_counts:
    error: 34
    hint: 0
    info: 1
    warn: 1
  slug: thefomite-com-rules
score:
  band: thin
  composite: 36.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.59
      facet: regulatory
      mean: 15.1
      score: 25.7
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 35.42
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 36.3
  coverage:
    artifact_dirs: 17
    catalog_earned: 41.5
    catalog_earned_first_party: 0.0
    catalog_gap: 73.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 0.0
    contract_governance: 18.2
    contract_quality: 57.6
    developer_ergonomics: 50.5
    discoverability: 75.0
    operational_transparency: 9.5
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 36.3
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 2
    mcp: first-party
    skills: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 25.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
security:
- kind: authentication
  name: The Fomite Authentication
  slug: thefomite-com-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: The Fomite Domain Security
  slug: thefomite-com-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
- kind: vulnerability-disclosure
  name: The Fomite Vulnerability Disclosure
  slug: thefomite-com-vulnerability-disclosure
  summary_line: security.txt · contact published
skill_count: 1
skills:
- name: vault
  slug: thefomite-com-vault
  url: https://artifacts.apis.io/thefomite-com/skills/thefomite-com-vault.md
slug: thefomite-com
tags:
- AI Agents
- Data
- OpenAPI
- Tools
- Monitoring
website: https://thefomite.com/
---
