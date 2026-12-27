---
access_model:
  confidence: high
  gated: none
  gated_source:
  - onboarding
  label: Freemium · Self-serve signup
  onboarding: self-serve
  pricing: freemium
  public: false
  source:
  - plans
  - authentication
  - rate-limits
  - security
  trial: false
  try_now: true
agent_readiness:
  band: agent-ready
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: bearer
    cli: full
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: verified
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: listed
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
    well_known_catalog: false
  schema_version: '0.2'
  score: 34.1
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 17
  human_in_the_loop: 0
  name: Arcaeon Agentic Access
  operation_count: 21
  slug: arcaeon-io-agentic-access
  summary_line: 21 operations · 17 acting
api_count: 1
apis:
- description: 'The hosted witness at witness.arcaeon.io records ledger heads (namespace, rows, chain) in a public GitHub commit history anchored daily with OpenTimestamps. Documented routes include GET /api/health, '
  name: Arcaeon Hosted Witness API
  slug: arcaeon-hosted-witness-api
- description: 'Local MCP servers over stdio: `arcaeon mcp` from the arcaeon PyPI package (ledger, vet, witness, deal, mandate, second-read and evidence-pack tools; registry name io.arcaeon/arcaeon), and the desktop '
  name: Arcaeon MCP Server
  slug: arcaeon-mcp-server
- baseURL: http://127.0.0.1:8787
  baseurl_source: declared
  description: The Arcaeon Serve API from Arcaeon, for arcaeon serve.
  name: Arcaeon Arcaeon Serve API
  slug: arcaeon-io-arcaeon-serve-api
- baseURL: http://127.0.0.1:8787
  baseurl_source: declared
  description: The Audit API from Arcaeon, for audit.
  name: Arcaeon Audit API
  slug: arcaeon-io-audit-api
- baseURL: http://127.0.0.1:8787
  baseurl_source: declared
  description: The Evidence Pack API from Arcaeon, for evidence pack.
  name: Arcaeon Evidence Pack API
  slug: arcaeon-io-evidence-pack-api
- baseURL: http://127.0.0.1:8787
  baseurl_source: declared
  description: The Export API from Arcaeon, for export.
  name: Arcaeon Export API
  slug: arcaeon-io-export-api
- baseURL: http://127.0.0.1:8787
  baseurl_source: declared
  description: The Handshake API from Arcaeon, for handshake.
  name: Arcaeon Handshake API
  slug: arcaeon-io-handshake-api
- baseURL: http://127.0.0.1:8787
  baseurl_source: declared
  description: The Health API from Arcaeon, for health.
  name: Arcaeon Health API
  slug: arcaeon-io-health-api
- baseURL: http://127.0.0.1:8787
  baseurl_source: declared
  description: The Log API from Arcaeon, for log.
  name: Arcaeon Log API
  slug: arcaeon-io-log-api
- baseURL: http://127.0.0.1:8787
  baseurl_source: declared
  description: The Mandate API from Arcaeon, for mandate.
  name: Arcaeon Mandate API
  slug: arcaeon-io-mandate-api
- baseURL: http://127.0.0.1:8787
  baseurl_source: declared
  description: The Openapi.json API from Arcaeon, for openapi.json.
  name: Arcaeon Openapi.json API
  slug: arcaeon-io-openapi-json-api
- baseURL: http://127.0.0.1:8787
  baseurl_source: declared
  description: The Pin API from Arcaeon, for pin.
  name: Arcaeon Pin API
  slug: arcaeon-io-pin-api
- baseURL: http://127.0.0.1:8787
  baseurl_source: declared
  description: The Readings API from Arcaeon, for readings.
  name: Arcaeon Readings API
  slug: arcaeon-io-readings-api
- baseURL: http://127.0.0.1:8787
  baseurl_source: declared
  description: The Receipt API from Arcaeon, for receipt.
  name: Arcaeon Receipt API
  slug: arcaeon-io-receipt-api
- baseURL: http://127.0.0.1:8787
  baseurl_source: declared
  description: The Reconcile API from Arcaeon, for reconcile.
  name: Arcaeon Reconcile API
  slug: arcaeon-io-reconcile-api
- baseURL: http://127.0.0.1:8787
  baseurl_source: declared
  description: The Seal API from Arcaeon, for seal.
  name: Arcaeon Seal API
  slug: arcaeon-io-seal-api
- baseURL: http://127.0.0.1:8787
  baseurl_source: declared
  description: The Second Read API from Arcaeon, for second read.
  name: Arcaeon Second Read API
  slug: arcaeon-io-second-read-api
- baseURL: http://127.0.0.1:8787
  baseurl_source: declared
  description: The Status API from Arcaeon, for status.
  name: Arcaeon Status API
  slug: arcaeon-io-status-api
- baseURL: http://127.0.0.1:8787
  baseurl_source: declared
  description: The Verify API from Arcaeon, for verify.
  name: Arcaeon Verify API
  slug: arcaeon-io-verify-api
artifact_total: 37
common:
- group: agent
  href: https://artifacts.apis.io/arcaeon-io/agentic-access/arcaeon-io-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/arcaeon-io-agentic-access.yml
- group: operate
  href: https://artifacts.apis.io/arcaeon-io/rate-limits/arcaeon-io-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/arcaeon-io-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/arcaeon-io/plans/arcaeon-io-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/arcaeon-io-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/arcaeon-io/rules/arcaeon-io-rules.yml
  title: ''
  type: Spectral
  url: rules/arcaeon-io-rules.yml
- group: design
  href: https://artifacts.apis.io/arcaeon-io/json-ld/arcaeon-io-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/arcaeon-io-context.jsonld
- group: design
  href: https://artifacts.apis.io/arcaeon-io/vocabulary/arcaeon-io-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/arcaeon-io-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/arcaeon-io/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/arcaeon-io/data-model/arcaeon-io-data-model.yml
  title: ''
  type: DataModel
  url: data-model/arcaeon-io-data-model.yml
- group: build
  href: https://artifacts.apis.io/arcaeon-io/cli/arcaeon-io-cli.yml
  title: ''
  type: CLI
  url: cli/arcaeon-io-cli.yml
- group: operate
  href: https://artifacts.apis.io/arcaeon-io/changelog/arcaeon-io-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/arcaeon-io-changelog.yml
- group: design
  href: https://artifacts.apis.io/arcaeon-io/conventions/arcaeon-io-conventions.yml
  title: ''
  type: Conventions
  url: conventions/arcaeon-io-conventions.yml
- group: auth
  href: https://artifacts.apis.io/arcaeon-io/security/arcaeon-io-vulnerability-disclosure.yml
  title: ''
  type: Security
  url: security/arcaeon-io-vulnerability-disclosure.yml
- group: operate
  title: ''
  type: Deprecation
  url: https://arcaeon.io/migrate
- group: operate
  title: ''
  type: StatusPage
  url: https://witness.arcaeon.io/status
- group: design
  href: https://artifacts.apis.io/arcaeon-io/lifecycle/arcaeon-io-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/arcaeon-io-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/arcaeon-io/errors/arcaeon-io-error-codes.yml
  title: ''
  type: ErrorCatalog
  url: errors/arcaeon-io-error-codes.yml
- group: design
  href: https://artifacts.apis.io/arcaeon-io/errors/arcaeon-io-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/arcaeon-io-problem-types.yml
- group: design
  href: https://artifacts.apis.io/arcaeon-io/conformance/arcaeon-io-conformance.yml
  title: ''
  type: Conformance
  url: conformance/arcaeon-io-conformance.yml
- group: agent
  href: https://artifacts.apis.io/arcaeon-io/llms/arcaeon-io-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/arcaeon-io-llms.txt
- group: build
  href: https://artifacts.apis.io/arcaeon-io/mcp/arcaeon-io-tool-crosswalk.yml
  title: ''
  type: X-ToolCrosswalk
  url: mcp/arcaeon-io-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/arcaeon-io/mcp/arcaeon-io-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/arcaeon-io-mcp.yml
- group: auth
  href: https://artifacts.apis.io/arcaeon-io/well-known/arcaeon-io-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/arcaeon-io-security.txt
- group: agent
  href: https://artifacts.apis.io/arcaeon-io/well-known/arcaeon-io-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/arcaeon-io-well-known.yml
- group: other
  href: https://artifacts.apis.io/arcaeon-io/hosts/arcaeon-io-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/arcaeon-io-hosts.yml
- group: build
  href: https://artifacts.apis.io/arcaeon-io/integrations/arcaeon-io-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/arcaeon-io-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/arcaeon-io/vendors/arcaeon-io-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/arcaeon-io-vendors.yml
- group: build
  href: https://artifacts.apis.io/arcaeon-io/packages/arcaeon-io-packages.yml
  title: ''
  type: SDKs
  url: packages/arcaeon-io-packages.yml
- group: build
  href: https://artifacts.apis.io/arcaeon-io/packages/arcaeon-io-packages.yml
  title: ''
  type: Packages
  url: packages/arcaeon-io-packages.yml
- group: auth
  href: https://artifacts.apis.io/arcaeon-io/authentication/arcaeon-io-authentication.yml
  title: ''
  type: Authentication
  url: authentication/arcaeon-io-authentication.yml
- group: auth
  href: https://artifacts.apis.io/arcaeon-io/security/arcaeon-io-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/arcaeon-io-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/arcaeon-io/security/arcaeon-io-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/arcaeon-io-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://arcaeon.io/
- group: docs
  title: ''
  type: Documentation
  url: https://arcaeon.io/how-it-works
- group: start
  title: ''
  type: GettingStarted
  url: https://arcaeon.io/get
- group: commercial
  title: ''
  type: Pricing
  url: https://arcaeon.io/pricing
- group: start
  title: ''
  type: Login
  url: https://arcaeon.io/account
- group: operate
  title: ''
  type: Support
  url: https://arcaeon.io/contact
- group: commercial
  title: ''
  type: TermsOfService
  url: https://arcaeon.io/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://arcaeon.io/privacy
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/Arcaeon-io
- group: other
  title: ''
  type: DataSubjectRequest
  url: https://arcaeon.io/privacy
created: '2026-12-24'
description: 'Arcaeon (Arcaeon™, a sole proprietorship of Daniel Hill doing business as Arcaeon) builds tamper-evident record tooling for AI agents: a desktop app that watches the folder where an AI keeps its memory and flags changes the person did not approve, the `arcaeon` Python package and CLI that keeps a hash-chained ledger of what an agent did and lets anyone verify it, a local MCP server (`arcaeon mcp`, stdio) and a loopback HTTP API (`arcaeon serve`) exposing the same checks, and a hosted Witness at witness.arcaeon.io that pins ledger heads to a public commit history anchored daily to Bitcoin via OpenTimestamps. Checking is free; pins on the hosted witness are sold as packs or a membership. Previously listed from the MCP registry as Arcaeon Adapter (io.arcaeon/adapter), a package since merged into arcaeon.'
json_schemas:
- name: evidence_pack_request
  property_count: 18
  slug: arcaeon-io-evidence-pack-request
- name: evidence_pack_verify_request
  property_count: 4
  slug: arcaeon-io-evidence-pack-verify-request
- name: readings_request
  property_count: 13
  slug: arcaeon-io-readings-request
- name: reconcile_request
  property_count: 8
  slug: arcaeon-io-reconcile-request
- name: second_read_compare_request
  property_count: 6
  slug: arcaeon-io-second-read-compare-request
- name: verify_request
  property_count: 6
  slug: arcaeon-io-verify-request
jsonld:
- class_count: 38
  name: Arcaeon Io Context
  property_count: 65
  slug: arcaeon-io-context
layout: provider
mcp_servers:
- description: MCP server requiring an API key; 19 tools listed.
  name: Arcaeon MCP Server
  slug: io-arcaeon-arcaeon
modified: '2026-12-24'
name: Arcaeon
nav: Providers
network: true
overview: 'Arcaeon publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 19 APIs, including Arcaeon Serve API, Audit API, Evidence Pack API, and 16 more. Tagged areas include Company, AI Agents, Audit Logging, Tamper Evidence, and MCP.


  The Arcaeon catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Arcaeon''s developer surface includes CLI, changelog, authentication, documentation, getting-started guide, pricing, support, and 34 more developer resources.'
plans:
- name: Arcaeon Plans Pricing
  plan_count: 5
  slug: arcaeon-io-plans-pricing
random_paper: 30
rate_limits:
- limit_count: 2
  name: Arcaeon Rate Limits
  slug: arcaeon-io-rate-limits
rules:
- authorship: generated
  effective_rule_count: 83
  extends:
  - spectral:oas
  name: Arcaeon API Rules
  rule_count: 42
  severity_counts:
    error: 32
    hint: 0
    info: 1
    warn: 9
  slug: arcaeon-io-rules
score:
  band: strong
  composite: 60.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.93
      facet: regulatory
      mean: 15.1
      score: 34.6
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 58.62
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 60.84
  coverage:
    artifact_dirs: 27
    catalog_earned: 80.8
    catalog_earned_first_party: 20.0
    catalog_gap: 34.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 61.7
    contract_governance: 22.0
    contract_quality: 63.2
    developer_ergonomics: 55.2
    discoverability: 78.3
    operational_transparency: 69.0
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 0.0
      derived: 0
      marker_coverage: 0.0
      total: 17
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 34.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: true
    score: 0.0
security:
- kind: authentication
  name: Arcaeon Authentication
  slug: arcaeon-io-authentication
  summary_line: http · 2 schemes
- kind: domain-security
  name: Arcaeon Domain Security
  slug: arcaeon-io-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Arcaeon Vulnerability Disclosure
  slug: arcaeon-io-vulnerability-disclosure
  summary_line: security.txt · contact published
skill_count: 3
skills:
- name: arcaeon-io-build-and-verify-evidence-pack
  slug: arcaeon-io-build-and-verify-evidence-pack
  url: https://artifacts.apis.io/arcaeon-io/skills/arcaeon-io-build-and-verify-evidence-pack.md
- name: arcaeon-io-pin-ledger-head
  slug: arcaeon-io-pin-ledger-head
  url: https://artifacts.apis.io/arcaeon-io/skills/arcaeon-io-pin-ledger-head.md
- name: arcaeon-io-record-and-verify-ledger
  slug: arcaeon-io-record-and-verify-ledger
  url: https://artifacts.apis.io/arcaeon-io/skills/arcaeon-io-record-and-verify-ledger.md
slug: arcaeon-io
tags:
- Company
- AI Agents
- Audit Logging
- Tamper Evidence
- MCP
- Verification
- Timestamping
- Developer Tools
website: https://arcaeon.io/
---
