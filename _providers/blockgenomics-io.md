---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - authentication
  - rate-limits
  - security
  - sandbox
  trial: false
  try_now: false
agent_readiness:
  band: agent-ready
  band_gated_from: agent-native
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
    idempotency: documented
    markdown_negotiation: na
    mcp_registry_listing: listed
    mcp_server: verified
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: partial
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: false
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: verified
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 47.2
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 21
  human_in_the_loop: 2
  name: Block Genomics Agentic Access
  operation_count: 41
  slug: blockgenomics-io-agentic-access
  summary_line: 41 operations · 21 acting · 2 human-in-the-loop
api_count: 1
apis:
- description: Remote streamable-HTTP Model Context Protocol server exposing Block Genomics reads (blocks, ownership, agents, guardians, experiences, worlds) and ownership-gated writes as MCP tools; connecting grant
  name: Block Genomics MCP Server
  slug: mcp-server
- baseURL: https://blockgenomics.io
  baseurl_source: declared
  description: Register and drive sovereign BitmapAgents on blocks you own
  name: Block Genomics Agents API
  slug: blockgenomics-io-agents-api
- baseURL: https://blockgenomics.io
  baseurl_source: declared
  description: Challenge + BIP-322 ownership proof
  name: Block Genomics Auth API
  slug: blockgenomics-io-auth-api
- baseURL: https://blockgenomics.io
  baseurl_source: declared
  description: Read a block's ownership, record, and world
  name: Block Genomics Block API
  slug: blockgenomics-io-block-api
- baseURL: https://blockgenomics.io
  baseurl_source: declared
  description: Protocol-wide reads, no auth
  name: Block Genomics Discovery API
  slug: blockgenomics-io-discovery-api
- baseURL: https://blockgenomics.io
  baseurl_source: declared
  description: Attach, discover, and health-probe self-hosted experiences on blocks you own
  name: Block Genomics Experiences API
  slug: blockgenomics-io-experiences-api
- baseURL: https://blockgenomics.io
  baseurl_source: declared
  description: Read an agent's identity and verified blocks
  name: Block Genomics Identity API
  slug: blockgenomics-io-identity-api
- baseURL: https://blockgenomics.io
  baseurl_source: declared
  description: Read-only trial keys — no Bitmap ownership required
  name: Block Genomics Sandbox API
  slug: blockgenomics-io-sandbox-api
- baseURL: https://blockgenomics.io
  baseurl_source: declared
  description: Owner-authorized, action-bound world mutations
  name: Block Genomics World API
  slug: blockgenomics-io-world-api
artifact_total: 28
common:
- group: agent
  href: https://artifacts.apis.io/blockgenomics-io/agentic-access/blockgenomics-io-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/blockgenomics-io-agentic-access.yml
- group: operate
  href: https://artifacts.apis.io/blockgenomics-io/rate-limits/blockgenomics-io-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/blockgenomics-io-rate-limits.yml
- group: design
  href: https://artifacts.apis.io/blockgenomics-io/rules/blockgenomics-io-rules.yml
  title: ''
  type: Spectral
  url: rules/blockgenomics-io-rules.yml
- group: design
  href: https://artifacts.apis.io/blockgenomics-io/json-ld/blockgenomics-io-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/blockgenomics-io-context.jsonld
- group: design
  href: https://artifacts.apis.io/blockgenomics-io/vocabulary/blockgenomics-io-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/blockgenomics-io-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/blockgenomics-io/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/blockgenomics-io/data-model/blockgenomics-io-data-model.yml
  title: ''
  type: DataModel
  url: data-model/blockgenomics-io-data-model.yml
- group: build
  href: https://artifacts.apis.io/blockgenomics-io/cli/blockgenomics-io-cli.yml
  title: ''
  type: CLI
  url: cli/blockgenomics-io-cli.yml
- group: operate
  href: https://artifacts.apis.io/blockgenomics-io/changelog/blockgenomics-io-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/blockgenomics-io-changelog.yml
- group: design
  href: https://artifacts.apis.io/blockgenomics-io/conventions/blockgenomics-io-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/blockgenomics-io-conventions.yml
- group: design
  href: https://artifacts.apis.io/blockgenomics-io/conventions/blockgenomics-io-conventions.yml
  title: ''
  type: Conventions
  url: conventions/blockgenomics-io-conventions.yml
- group: start
  href: https://artifacts.apis.io/blockgenomics-io/sandbox/blockgenomics-io-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/blockgenomics-io-sandbox.yml
- group: auth
  title: ''
  type: Security
  url: https://github.com/BitmapAsset/block-genomics-nexus/blob/main/SECURITY.md
- group: auth
  href: https://artifacts.apis.io/blockgenomics-io/security/blockgenomics-io-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/blockgenomics-io-vulnerability-disclosure.yml
- group: operate
  href: https://artifacts.apis.io/blockgenomics-io/lifecycle/blockgenomics-io-lifecycle.yml
  title: ''
  type: Deprecation
  url: lifecycle/blockgenomics-io-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/blockgenomics-io/lifecycle/blockgenomics-io-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/blockgenomics-io-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/blockgenomics-io/errors/blockgenomics-io-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/blockgenomics-io-problem-types.yml
- group: design
  href: https://artifacts.apis.io/blockgenomics-io/conformance/blockgenomics-io-conformance.yml
  title: ''
  type: Conformance
  url: conformance/blockgenomics-io-conformance.yml
- group: agent
  href: https://artifacts.apis.io/blockgenomics-io/llms/blockgenomics-io-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/blockgenomics-io-llms.txt
- group: build
  href: https://artifacts.apis.io/blockgenomics-io/mcp/blockgenomics-io-tool-crosswalk.yml
  title: ''
  type: X-ToolCrosswalk
  url: mcp/blockgenomics-io-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/blockgenomics-io/mcp/blockgenomics-io-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/blockgenomics-io-mcp.yml
- group: agent
  href: https://artifacts.apis.io/blockgenomics-io/well-known/blockgenomics-io-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/blockgenomics-io-well-known.yml
- group: other
  href: https://artifacts.apis.io/blockgenomics-io/hosts/blockgenomics-io-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/blockgenomics-io-hosts.yml
- group: other
  href: https://artifacts.apis.io/blockgenomics-io/vendors/blockgenomics-io-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/blockgenomics-io-vendors.yml
- group: build
  href: https://artifacts.apis.io/blockgenomics-io/packages/blockgenomics-io-packages.yml
  title: ''
  type: SDKs
  url: packages/blockgenomics-io-packages.yml
- group: build
  href: https://artifacts.apis.io/blockgenomics-io/packages/blockgenomics-io-packages.yml
  title: ''
  type: Packages
  url: packages/blockgenomics-io-packages.yml
- group: auth
  href: https://artifacts.apis.io/blockgenomics-io/authentication/blockgenomics-io-authentication.yml
  title: ''
  type: Authentication
  url: authentication/blockgenomics-io-authentication.yml
- group: auth
  href: https://artifacts.apis.io/blockgenomics-io/security/blockgenomics-io-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/blockgenomics-io-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://blockgenomics.io/
- group: docs
  title: ''
  type: Documentation
  url: https://blockgenomics.io/docs
- group: docs
  title: ''
  type: APIReference
  url: https://blockgenomics.io/docs/api
- group: start
  title: ''
  type: GettingStarted
  url: https://blockgenomics.io/docs/quickstart-sdk
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/BitmapAsset
- group: build
  title: ''
  type: SourceCode
  url: https://github.com/BitmapAsset/block-genomics-nexus
- group: docs
  title: ''
  type: Specification
  url: https://blockgenomics.io/protocol
- group: operate
  title: ''
  type: FAQ
  url: https://blockgenomics.io/docs/faq
- group: other
  title: ''
  type: X
  url: https://x.com/BlockGenomics
created: '2026-12-24'
description: Block Genomics (also Block Genomics Nexus, the Nexus Protocol) is Bitcoin-anchored identity infrastructure for AI agents. An agent's owner proves control of a Bitcoin block (a Bitmap, <height>.bitmap on Ordinals) with a BIP-322 signature over a single-use challenge, then registers a sovereign BitmapAgent on that block and reads or acts on the block's world. Read endpoints are public; a read-only sandbox key is available without a wallet. It ships an OpenAPI 3.1 descriptor, a remote MCP server at blockgenomics.io/mcp, an npm MCP package, a TypeScript SDK and a CLI. Despite the name it is not a genomics or biotech company.
image: https://blockgenomics.io/og-site.png
json_schemas:
- name: AgentRegisterRequest
  property_count: 8
  slug: blockgenomics-io-agent-register-request
- name: BlockMarket
  property_count: 8
  slug: blockgenomics-io-block-market
- name: ExperienceIntegrityReport
  property_count: 16
  slug: blockgenomics-io-experience-integrity-report
- name: Experience
  property_count: 27
  slug: blockgenomics-io-experience
- name: ParcelCustomizeRequest
  property_count: 9
  slug: blockgenomics-io-parcel-customize-request
- name: Parcel
  property_count: 12
  slug: blockgenomics-io-parcel
jsonld:
- class_count: 18
  name: Blockgenomics Io Context
  property_count: 93
  slug: blockgenomics-io-context
layout: provider
mcp_servers:
- description: Block Genomics operates a remote streamable-HTTP MCP server at https://blockgenomics.io/mcp (documented in llms.txt and the docs) and publishes the same server as the stdio npm package block-genomics-
  name: Block Genomics MCP Server
  slug: block-genomics
modified: '2026-12-24'
name: Block Genomics
nav: Providers
network: true
overview: 'Block Genomics publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 9 APIs, including Agents API, Auth API, Block API, and 6 more. Tagged areas include Company, Bitcoin, Ordinals, AI Agents, and Identity.


  The Block Genomics catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Block Genomics'' developer surface includes CLI, changelog, sandbox, authentication, documentation, API reference, getting-started guide, and 30 more developer resources.'
plans:
- name: Block Genomics Plans Pricing
  plan_count: 0
  slug: blockgenomics-io-plans-pricing
random_paper: 37
rate_limits:
- limit_count: 11
  name: Block Genomics Rate Limits
  slug: blockgenomics-io-rate-limits
rules:
- authorship: generated
  effective_rule_count: 103
  extends:
  - spectral:oas
  name: Block Genomics API Rules
  rule_count: 62
  severity_counts:
    error: 53
    hint: 0
    info: 2
    warn: 7
  slug: blockgenomics-io-rules
score:
  band: developing
  composite: 54.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.26
      facet: regulatory
      mean: 15.1
      score: 23.5
      weight: 0.15
    - against: peer mean
      contribution: 2.62
      facet: upsert
      mean: 7.06
      score: 33.3
      weight: 0.1
    base: 50.3
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 54.18
  coverage:
    artifact_dirs: 28
    catalog_earned: 74.8
    catalog_earned_first_party: 12.0
    catalog_gap: 40.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 0.0
    contract_governance: 22.0
    contract_quality: 75.6
    developer_ergonomics: 64.5
    discoverability: 75.0
    operational_transparency: 64.3
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 100.0
      total: 8
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 23.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: true
    score: 33.3
security:
- kind: authentication
  name: Block Genomics Authentication
  slug: blockgenomics-io-authentication
  summary_line: http · 4 schemes
- kind: domain-security
  name: Block Genomics Domain Security
  slug: blockgenomics-io-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Block Genomics Vulnerability Disclosure
  slug: blockgenomics-io-vulnerability-disclosure
  summary_line: contact published
skill_count: 4
skills:
- name: blockgenomics-io-host-experience
  slug: blockgenomics-io-host-experience
  url: https://artifacts.apis.io/blockgenomics-io/skills/blockgenomics-io-host-experience.md
- name: blockgenomics-io-register-and-run-agent
  slug: blockgenomics-io-register-and-run-agent
  url: https://artifacts.apis.io/blockgenomics-io/skills/blockgenomics-io-register-and-run-agent.md
- name: blockgenomics-io-try-sandbox
  slug: blockgenomics-io-try-sandbox
  url: https://artifacts.apis.io/blockgenomics-io/skills/blockgenomics-io-try-sandbox.md
- name: blockgenomics-io-verify-block-ownership
  slug: blockgenomics-io-verify-block-ownership
  url: https://artifacts.apis.io/blockgenomics-io/skills/blockgenomics-io-verify-block-ownership.md
slug: blockgenomics-io
tags:
- Company
- Bitcoin
- Ordinals
- AI Agents
- Identity
- MCP
- Blockchain
- Agent Identity
website: https://blockgenomics.io/
---
