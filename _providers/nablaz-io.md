---
access_model:
  confidence: high
  label: Free
  onboarding: unknown
  pricing: free
  public: false
  source:
  - plans
  - authentication
  - rate-limits
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-ready
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: false
    agentic_commerce: false
    auth_clarity: open
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: documented
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: hosted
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
    protected_resource_metadata: false
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 33.9
  scored_at: '2026-12-26'
api_count: 2
apis:
- baseURL: https://read.nablaz.io
  baseurl_source: declared
  description: Keyless, read-only HTTP reader over the NablaZ open record. GET /read/:chainId/:address returns every indexed permission, payment and record-entry fact about an address or a 32-byte record id on Arbit
  name: NablaZ Reader API
  slug: nablaz-reader-api
- description: 'Remote Streamable HTTP MCP server (io.nablaz/reader) at https://read.nablaz.io/mcp exposing the read_subject tool, which returns the GET /read body byte for byte. Keyless and read-only, with no write '
  name: NablaZ Reader MCP Server
  slug: nablaz-reader-mcp
artifact_total: 15
common:
- group: operate
  href: https://artifacts.apis.io/nablaz-io/rate-limits/nablaz-io-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/nablaz-io-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/nablaz-io/plans/nablaz-io-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/nablaz-io-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/nablaz-io/rules/nablaz-io-rules.yml
  title: ''
  type: Spectral
  url: rules/nablaz-io-rules.yml
- group: design
  href: https://artifacts.apis.io/nablaz-io/json-ld/nablaz-io-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/nablaz-io-context.jsonld
- group: design
  href: https://artifacts.apis.io/nablaz-io/vocabulary/nablaz-io-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/nablaz-io-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/nablaz-io/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/nablaz-io/data-model/nablaz-io-data-model.yml
  title: ''
  type: DataModel
  url: data-model/nablaz-io-data-model.yml
- group: design
  href: https://artifacts.apis.io/nablaz-io/conventions/nablaz-io-conventions.yml
  title: ''
  type: Conventions
  url: conventions/nablaz-io-conventions.yml
- group: auth
  href: https://artifacts.apis.io/nablaz-io/security/nablaz-io-vulnerability-disclosure.yml
  title: ''
  type: Security
  url: security/nablaz-io-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/nablaz-io/authentication/nablaz-io-authentication.yml
  title: ''
  type: Authentication
  url: authentication/nablaz-io-authentication.yml
- group: design
  href: https://artifacts.apis.io/nablaz-io/errors/nablaz-io-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/nablaz-io-problem-types.yml
- group: design
  href: https://artifacts.apis.io/nablaz-io/conformance/nablaz-io-conformance.yml
  title: ''
  type: Conformance
  url: conformance/nablaz-io-conformance.yml
- group: agent
  href: https://artifacts.apis.io/nablaz-io/llms/nablaz-io-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/nablaz-io-llms.txt
- group: build
  href: https://artifacts.apis.io/nablaz-io/mcp/nablaz-io-tool-crosswalk.yml
  title: ''
  type: X-ToolCrosswalk
  url: mcp/nablaz-io-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/nablaz-io/mcp/nablaz-io-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/nablaz-io-mcp.yml
- group: agent
  href: https://artifacts.apis.io/nablaz-io/well-known/nablaz-io-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/nablaz-io-well-known.yml
- group: other
  href: https://artifacts.apis.io/nablaz-io/hosts/nablaz-io-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/nablaz-io-hosts.yml
- group: build
  href: https://artifacts.apis.io/nablaz-io/integrations/nablaz-io-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/nablaz-io-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/nablaz-io/vendors/nablaz-io-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/nablaz-io-vendors.yml
- group: build
  href: https://artifacts.apis.io/nablaz-io/packages/nablaz-io-packages.yml
  title: ''
  type: SDKs
  url: packages/nablaz-io-packages.yml
- group: build
  href: https://artifacts.apis.io/nablaz-io/packages/nablaz-io-packages.yml
  title: ''
  type: Packages
  url: packages/nablaz-io-packages.yml
- group: auth
  href: https://artifacts.apis.io/nablaz-io/security/nablaz-io-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/nablaz-io-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/nablaz-io/security/nablaz-io-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/nablaz-io-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://nablaz.io/
- group: docs
  title: ''
  type: Documentation
  url: https://nablaz.io/read
- group: docs
  title: ''
  type: APIReference
  url: https://nablaz.io/read.md
- group: commercial
  title: ''
  type: TermsOfService
  url: https://nablaz.io/legal
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://nablaz.io/legal#privacy
- group: build
  title: ''
  type: GitHubRepository
  url: https://github.com/cyninzf/nablaz-sdk
- group: operate
  title: ''
  type: Support
  url: mailto:support@nablaz.io
- group: other
  title: ''
  type: DataSubjectRequest
  url: https://nablaz.io/legal
created: '2026-12-25'
description: 'NablaZ, built by NablaZ Labs, Inc. (a Delaware corporation), is an open record for the AI agent economy: it records the permissions AI agents act under and the actions they take (payments and permissions from Coinbase Spend Permissions, MetaMask Delegation and NablaZ Record) on a public blockchain, and serves that record through a keyless, read-only reader API (GET /read on read.nablaz.io) and a remote Streamable HTTP MCP server, with every fact cited to the on-chain log that is its evidence.'
image: https://nablaz.io/press-kit/nablaz-og-card.png?v=2
json_schemas:
- name: GetCountResponse
  property_count: 1
  slug: nablaz-io-get-count-response
- name: GetFeedResponse
  property_count: 1
  slug: nablaz-io-get-feed-response
- name: GetReadChainidTxTxhashResponse
  property_count: 1
  slug: nablaz-io-get-read-chainid-tx-txhash-response
- name: GetReadyResponse
  property_count: 1
  slug: nablaz-io-get-ready-response
jsonld:
- class_count: 8
  name: Nablaz Io Context
  property_count: 19
  slug: nablaz-io-context
layout: provider
mcp_servers:
- description: Remote MCP server at read.nablaz.io over streamable HTTP; 1 tool listed.
  name: NablaZ Reader MCP Server
  slug: io-nablaz-reader
modified: '2026-12-25'
name: NablaZ
nav: Providers
network: true
overview: 'NablaZ is listed with 2 APIs on the [APIs.io](https://apis.io/) network, including Reader API, and 1 more. Tagged areas include Company, AI Agents, Agent Permissions, Blockchain, and Audit Trail.


  The NablaZ catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  NablaZ''s developer surface includes authentication, documentation, API reference, support, and 27 more developer resources.'
plans:
- name: NablaZ Plans Pricing
  plan_count: 2
  slug: nablaz-io-plans-pricing
random_paper: 13
rate_limits:
- limit_count: 2
  name: NablaZ Rate Limits
  slug: nablaz-io-rate-limits
rules:
- authorship: generated
  effective_rule_count: 78
  extends:
  - spectral:oas
  name: NablaZ API Rules
  rule_count: 37
  severity_counts:
    error: 35
    hint: 0
    info: 1
    warn: 1
  slug: nablaz-io-rules
score:
  band: thin
  composite: 38.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.98
      facet: regulatory
      mean: 19.5
      score: 32.7
      weight: 0.15
    base: 36.28
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 38.26
  coverage:
    artifact_dirs: 23
    catalog_earned: 78.8
    catalog_earned_first_party: 16.0
    catalog_gap: 36.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 34.0
    contract_governance: 22.0
    contract_quality: 27.0
    developer_ergonomics: 41.3
    discoverability: 75.0
    operational_transparency: 33.3
  provenance:
    conformance: derived
    contracts:
      callable: 100.0
      derived: 1
      marker_coverage: 100.0
      total: 1
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Payments
    regime_id: payments
    score: 32.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: NablaZ Authentication
  slug: nablaz-io-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: NablaZ Domain Security
  slug: nablaz-io-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: NablaZ Vulnerability Disclosure
  slug: nablaz-io-vulnerability-disclosure
  summary_line: no policy recorded
skill_count: 1
skills:
- name: read-a-subject-record
  slug: nablaz-io-read-a-subject-record
  url: https://artifacts.apis.io/nablaz-io/skills/nablaz-io-read-a-subject-record.md
slug: nablaz-io
tags:
- Company
- AI Agents
- Agent Permissions
- Blockchain
- Audit Trail
- MCP
- Payments
- x402
- ERC-8004
website: https://nablaz.io/
---
