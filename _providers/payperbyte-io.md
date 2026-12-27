---
access_model:
  confidence: high
  gated: none
  gated_source:
  - onboarding
  label: Paid · Open access
  onboarding: open
  pricing: paid
  public: true
  source:
  - plans
  - authentication
  - security
  - sandbox
  trial: false
  try_now: false
agent_readiness:
  band: agent-ready
  dimensions:
    agent_card: flavored
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: self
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
    per_operation_cost_declared: full
    protected_resource_metadata: false
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 31.2
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 11
  human_in_the_loop: 0
  name: PayPerByte Agentic Access
  operation_count: 17
  slug: payperbyte-io-agentic-access
  summary_line: 17 operations · 11 acting
api_count: 1
apis:
- description: Free JSON discovery endpoint describing the BYTE protocol publisher catalog, payment network, settlement asset and EIP-712 attestation domain used by PayPerByte feeds.
  name: PayPerByte Discovery API
  slug: discovery-api
- description: 'Streamable-HTTP MCP server (byte-protocol) exposing PayPerByte discovery, purchase, subscription and verify-before-act tools to agents, also distributed as the open-source byte-mcp-server npm package '
  name: PayPerByte MCP Server
  slug: mcp-server
- baseURL: https://x402.payperbyte.io
  baseurl_source: declared
  description: The Discovery API from PayPerByte, for discovery.
  name: PayPerByte Discovery API
  slug: payperbyte-io-discovery-api
- baseURL: https://x402.payperbyte.io
  baseurl_source: declared
  description: The Feeds API from PayPerByte, for feeds.
  name: PayPerByte Feeds API
  slug: payperbyte-io-feeds-api
artifact_total: 14
common:
- group: agent
  href: https://artifacts.apis.io/payperbyte-io/agentic-access/payperbyte-io-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/payperbyte-io-agentic-access.yml
- group: commercial
  href: https://artifacts.apis.io/payperbyte-io/plans/payperbyte-io-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/payperbyte-io-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/payperbyte-io/rules/payperbyte-io-rules.yml
  title: ''
  type: Spectral
  url: rules/payperbyte-io-rules.yml
- group: design
  href: https://artifacts.apis.io/payperbyte-io/json-ld/payperbyte-io-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/payperbyte-io-context.jsonld
- group: design
  href: https://artifacts.apis.io/payperbyte-io/vocabulary/payperbyte-io-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/payperbyte-io-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/payperbyte-io/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/payperbyte-io/data-model/payperbyte-io-data-model.yml
  title: ''
  type: DataModel
  url: data-model/payperbyte-io-data-model.yml
- group: operate
  href: https://artifacts.apis.io/payperbyte-io/changelog/payperbyte-io-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/payperbyte-io-changelog.yml
- group: design
  href: https://artifacts.apis.io/payperbyte-io/conventions/payperbyte-io-conventions.yml
  title: ''
  type: Conventions
  url: conventions/payperbyte-io-conventions.yml
- group: start
  href: https://artifacts.apis.io/payperbyte-io/sandbox/payperbyte-io-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/payperbyte-io-sandbox.yml
- group: design
  href: https://artifacts.apis.io/payperbyte-io/errors/payperbyte-io-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/payperbyte-io-problem-types.yml
- group: design
  href: https://artifacts.apis.io/payperbyte-io/conformance/payperbyte-io-conformance.yml
  title: ''
  type: Conformance
  url: conformance/payperbyte-io-conformance.yml
- group: agent
  href: https://artifacts.apis.io/payperbyte-io/llms/payperbyte-io-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/payperbyte-io-llms.txt
- group: other
  href: https://artifacts.apis.io/payperbyte-io/a2a/payperbyte-io-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/payperbyte-io-a2a.yml
- group: build
  href: https://artifacts.apis.io/payperbyte-io/mcp/payperbyte-io-tool-crosswalk.yml
  title: ''
  type: X-ToolCrosswalk
  url: mcp/payperbyte-io-tool-crosswalk.yml
- group: other
  href: https://artifacts.apis.io/payperbyte-io/hosts/payperbyte-io-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/payperbyte-io-hosts.yml
- group: other
  href: https://artifacts.apis.io/payperbyte-io/vendors/payperbyte-io-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/payperbyte-io-vendors.yml
- group: build
  href: https://artifacts.apis.io/payperbyte-io/packages/payperbyte-io-packages.yml
  title: ''
  type: SDKs
  url: packages/payperbyte-io-packages.yml
- group: build
  href: https://artifacts.apis.io/payperbyte-io/packages/payperbyte-io-packages.yml
  title: ''
  type: Packages
  url: packages/payperbyte-io-packages.yml
- group: docs
  title: ''
  type: APIReference
  url: https://x402.payperbyte.io/openapi.json
- group: auth
  href: https://artifacts.apis.io/payperbyte-io/authentication/payperbyte-io-authentication.yml
  title: ''
  type: Authentication
  url: authentication/payperbyte-io-authentication.yml
- group: auth
  href: https://artifacts.apis.io/payperbyte-io/security/payperbyte-io-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/payperbyte-io-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.payperbyte.io/
- group: docs
  title: ''
  type: Documentation
  url: https://www.payperbyte.io/docs/quickstart
- group: start
  title: ''
  type: GettingStarted
  url: https://www.payperbyte.io/docs/quickstart
- group: commercial
  title: ''
  type: Pricing
  url: https://www.payperbyte.io/pricing
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/0rkz
- group: build
  title: ''
  type: SourceCode
  url: https://github.com/0rkz/byte-mcp-server
created: '2026-12-25'
description: PayPerByte, operated by BYTEDev, Inc., is a verified, provenance-first data layer for AI agents. Agents discover and pay per call over keyless x402 (USDC settled on Base mainnet via an EIP-3009 transferWithAuthorization, no API key or signup) for first-party data feeds and oracles such as address reputation, sanctions screening, package and reasoning verdicts, exchange positioning, threat intel, runtime end-of-life, weather and earthquakes. Every paid response carries a signed EIP-712 attestation in the X-BYTE-Attestation header so an agent can verify the bytes before acting, and the platform ships a hosted MCP server plus an open-source npm MCP server.
image: https://payperbyte.io/opengraph-image?0e5df69afcdcf523
jsonld:
- class_count: 16
  name: Payperbyte Io Context
  property_count: 13
  slug: payperbyte-io-context
layout: provider
mcp_servers:
- description: Remote MCP server at mcp.payperbyte.io; 15 tools listed.
  name: PayPerByte MCP Server
  slug: payperbyte-mcp-server
modified: '2026-12-25'
name: PayPerByte
nav: Providers
network: true
overview: 'PayPerByte publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 4 APIs, including Discovery API, Feeds API, and 2 more. Tagged areas include Company, AI Agents, Data Feed, Oracle, and x402.


  The PayPerByte catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  PayPerByte''s developer surface includes changelog, sandbox, API reference, authentication, documentation, getting-started guide, pricing, and 21 more developer resources.'
plans:
- name: PayPerByte Plans Pricing
  plan_count: 14
  slug: payperbyte-io-plans-pricing
random_paper: 34
rate_limits:
- limit_count: 0
  name: PayPerByte Rate Limits
  slug: payperbyte-io-rate-limits
rules:
- authorship: generated
  effective_rule_count: 88
  extends:
  - spectral:oas
  name: PayPerByte API Rules
  rule_count: 47
  severity_counts:
    error: 44
    hint: 0
    info: 2
    warn: 1
  slug: payperbyte-io-rules
score:
  band: developing
  composite: 44.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.4
      facet: regulatory
      mean: 15.1
      score: 12.4
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 45.97
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 44.86
  coverage:
    artifact_dirs: 26
    catalog_earned: 65.8
    catalog_earned_first_party: 12.0
    catalog_gap: 49.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 34.0
    contract_governance: 22.0
    contract_quality: 62.1
    developer_ergonomics: 55.2
    discoverability: 75.0
    operational_transparency: 19.0
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 2
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 12.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: true
    score: 0.0
security:
- kind: authentication
  name: PayPerByte Authentication
  slug: payperbyte-io-authentication
  summary_line: apiKey · 1 scheme
- kind: domain-security
  name: PayPerByte Domain Security
  slug: payperbyte-io-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 2
skills:
- name: payperbyte-io-package-install-gate
  slug: payperbyte-io-package-install-gate
  url: https://artifacts.apis.io/payperbyte-io/skills/payperbyte-io-package-install-gate.md
- name: payperbyte-io-verify-before-payment
  slug: payperbyte-io-verify-before-payment
  url: https://artifacts.apis.io/payperbyte-io/skills/payperbyte-io-verify-before-payment.md
slug: payperbyte-io
tags:
- Company
- AI Agents
- Data Feed
- Oracle
- x402
- Micropayments
- Cryptocurrency
- USDC
- MCP
- Attestation
website: https://www.payperbyte.io/
---
