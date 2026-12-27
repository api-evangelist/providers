---
access_model:
  confidence: high
  label: Paid
  onboarding: unknown
  pricing: paid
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
  band_gated_from: agent-native
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: verified
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: hosted
    mcp_server: documented
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 53.9
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 2
  human_in_the_loop: 0
  name: Nethermind Agentic Access
  operation_count: 5
  slug: nethermind-io-agentic-access
  summary_line: 5 operations · 2 acting
api_count: 1
apis:
- description: Remote streamable-HTTP MCP server that lets Claude Code, Cursor and other MCP clients quote, launch and read AuditAgent scans. Protected by OAuth (browser consent, with an account or pay-by-card witho
  name: AuditAgent MCP Server
  slug: auditagent-mcp
- description: Endpoints under /api/v1/scanner/ci that the generated GitHub Actions and GitLab CI workflows call to keep a repository memory baseline current and to scan each pull request diff. Documented in prose o
  name: AuditAgent CI API
  slug: auditagent-ci-api
- description: Backend that audit agents deployed to the AgentArena marketplace call to fetch task details and repositories and to submit findings for a security task.
  name: AgentArena API
  slug: agentarena-api
- description: JSON-RPC 2.0 interface of the self-hosted Nethermind Ethereum execution client over HTTP, WebSocket and IPC, with eth, debug, trace, txpool, admin and other namespaces plus the Engine API for consensu
  name: Nethermind Client JSON-RPC API
  slug: nethermind-json-rpc
- baseURL: https://api.auditagent.nethermind.io
  baseurl_source: declared
  description: Start scans and retrieve results.
  name: Nethermind Scans API
  slug: nethermind-io-scans-api
artifact_total: 21
common:
- group: agent
  href: https://artifacts.apis.io/nethermind-io/agentic-access/nethermind-io-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/nethermind-io-agentic-access.yml
- group: operate
  href: https://artifacts.apis.io/nethermind-io/rate-limits/nethermind-io-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/nethermind-io-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/nethermind-io/plans/nethermind-io-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/nethermind-io-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/nethermind-io/rules/nethermind-io-rules.yml
  title: ''
  type: Spectral
  url: rules/nethermind-io-rules.yml
- group: design
  href: https://artifacts.apis.io/nethermind-io/json-ld/nethermind-io-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/nethermind-io-context.jsonld
- group: design
  href: https://artifacts.apis.io/nethermind-io/vocabulary/nethermind-io-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/nethermind-io-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/nethermind-io/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/nethermind-io/data-model/nethermind-io-data-model.yml
  title: ''
  type: DataModel
  url: data-model/nethermind-io-data-model.yml
- group: design
  href: https://artifacts.apis.io/nethermind-io/conventions/nethermind-io-conventions.yml
  title: ''
  type: Conventions
  url: conventions/nethermind-io-conventions.yml
- group: operate
  href: https://artifacts.apis.io/nethermind-io/lifecycle/nethermind-io-lifecycle.yml
  title: ''
  type: Deprecation
  url: lifecycle/nethermind-io-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/nethermind-io/lifecycle/nethermind-io-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/nethermind-io-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/nethermind-io/errors/nethermind-io-error-codes.yml
  title: ''
  type: ErrorCatalog
  url: errors/nethermind-io-error-codes.yml
- group: design
  href: https://artifacts.apis.io/nethermind-io/errors/nethermind-io-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/nethermind-io-problem-types.yml
- group: design
  href: https://artifacts.apis.io/nethermind-io/conformance/nethermind-io-conformance.yml
  title: ''
  type: Conformance
  url: conformance/nethermind-io-conformance.yml
- group: agent
  href: https://artifacts.apis.io/nethermind-io/llms/nethermind-io-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/nethermind-io-llms.txt
- group: build
  href: https://artifacts.apis.io/nethermind-io/mcp/nethermind-io-tool-crosswalk.yml
  title: ''
  type: X-ToolCrosswalk
  url: mcp/nethermind-io-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/nethermind-io/mcp/nethermind-io-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/nethermind-io-mcp.yml
- group: auth
  href: https://artifacts.apis.io/nethermind-io/well-known/nethermind-io-auditagent-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/nethermind-io-auditagent-security.txt
- group: agent
  href: https://artifacts.apis.io/nethermind-io/well-known/nethermind-io-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/nethermind-io-well-known.yml
- group: other
  href: https://artifacts.apis.io/nethermind-io/hosts/nethermind-io-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/nethermind-io-hosts.yml
- group: build
  href: https://artifacts.apis.io/nethermind-io/integrations/nethermind-io-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/nethermind-io-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/nethermind-io/vendors/nethermind-io-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/nethermind-io-vendors.yml
- group: build
  href: https://artifacts.apis.io/nethermind-io/packages/nethermind-io-packages.yml
  title: ''
  type: SDKs
  url: packages/nethermind-io-packages.yml
- group: build
  href: https://artifacts.apis.io/nethermind-io/packages/nethermind-io-packages.yml
  title: ''
  type: Packages
  url: packages/nethermind-io-packages.yml
- group: auth
  href: https://artifacts.apis.io/nethermind-io/authentication/nethermind-io-authentication.yml
  title: ''
  type: Authentication
  url: authentication/nethermind-io-authentication.yml
- group: auth
  href: https://artifacts.apis.io/nethermind-io/security/nethermind-io-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/nethermind-io-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://nethermind.io/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.nethermind.io/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.auditagent.nethermind.io/
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.auditagent.nethermind.io/getting-started
- group: company
  title: ''
  type: Blog
  url: https://www.nethermind.io/blog
- group: company
  title: ''
  type: Blog
  url: https://auditagent.nethermind.io/blog-posts
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/NethermindEth
- group: commercial
  title: ''
  type: Pricing
  url: https://docs.auditagent.nethermind.io/pricing/subscription-plans
- group: commercial
  title: ''
  type: TermsOfService
  url: https://auditagent.nethermind.io/terms-of-use
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.nethermind.io/legal
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://auditagent.nethermind.io/privacy-policy
- group: operate
  title: ''
  type: Support
  url: https://auditagent.nethermind.io/contact-us
- group: start
  title: ''
  type: Login
  url: https://app.auditagent.nethermind.io/
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/nethermind/
- group: other
  title: ''
  type: X
  url: https://x.com/Nethermind
- group: learn
  title: ''
  type: YouTube
  url: https://www.youtube.com/@nethermindeth
- group: operate
  title: ''
  type: Discord
  url: https://discord.com/invite/PaCMRFdvWT
- group: other
  title: ''
  type: DataSubjectRequest
  url: https://auditagent.nethermind.io/privacy-policy
created: '2026-12-25'
description: Nethermind is an Ethereum infrastructure and blockchain research company, headquartered in London, that builds the open-source Nethermind Ethereum execution client and runs smart-contract security services. Its AuditAgent product is an AI smart-contract security scanner for Solidity, Cairo and Rust that exposes a REST API (API-key authenticated scan triggers, status polling and JSON/PDF results), a CI integration for GitHub Actions and GitLab, and a remote OAuth-protected MCP server listed in the official MCP registry. AgentArena is its marketplace where audit agents compete on security tasks.
image: https://cdn.prod.website-files.com/63bcd69729ab7f3ec1ad210a/6599d39d59675bce21331ea2_4b0c08b7e03c0115af6521e5de298ede_Nethermind.png
json_schemas:
- name: Body_scanRepoZip
  property_count: 2
  slug: nethermind-io-body-scan-repo-zip
- name: ErrorResponse
  property_count: 5
  slug: nethermind-io-error-response
- name: ScanOnchainRequest
  property_count: 5
  slug: nethermind-io-scan-onchain-request
- name: SuccessResponse[BaseInitiateResponse]
  property_count: 2
  slug: nethermind-io-success-response-base-initiate-response
- name: SuccessResponse[PublicReportData]
  property_count: 2
  slug: nethermind-io-success-response-public-report-data
- name: SuccessResponse[ScanStatusPublic]
  property_count: 2
  slug: nethermind-io-success-response-scan-status-public
jsonld:
- class_count: 24
  name: Nethermind Io Context
  property_count: 61
  slug: nethermind-io-context
layout: provider
mcp_servers:
- description: Remote MCP server at api.auditagent.nethermind.io over streamable HTTP requiring OAuth; 8 tools listed.
  name: AuditAgent MCP Server
  slug: io-github-nethermindeth-auditagent
modified: '2026-12-25'
name: Nethermind
nav: Providers
network: true
overview: 'Nethermind publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 5 APIs, including Scans API, and 4 more. Tagged areas include Company, Ethereum, Blockchain, Smart Contracts, and Security.


  The Nethermind catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Nethermind''s developer surface includes authentication, documentation, getting-started guide, engineering blog, pricing, support, YouTube channel, and 37 more developer resources.'
plans:
- name: Nethermind Plans Pricing
  plan_count: 3
  slug: nethermind-io-plans-pricing
random_paper: 11
rate_limits:
- limit_count: 1
  name: Nethermind Rate Limits
  slug: nethermind-io-rate-limits
rules:
- authorship: generated
  effective_rule_count: 99
  extends:
  - spectral:oas
  name: Nethermind API Rules
  rule_count: 58
  severity_counts:
    error: 55
    hint: 0
    info: 1
    warn: 2
  slug: nethermind-io-rules
score:
  band: strong
  composite: 61.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.95
      facet: regulatory
      mean: 15.1
      score: 28.1
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 60.01
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 61.25
  coverage:
    artifact_dirs: 25
    catalog_earned: 82.8
    catalog_earned_first_party: 20.0
    catalog_gap: 32.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 61.7
    contract_governance: 22.0
    contract_quality: 80.9
    developer_ergonomics: 55.2
    discoverability: 85.0
    operational_transparency: 40.5
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 100.0
      total: 1
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 28.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: true
    score: 0.0
security:
- kind: authentication
  name: Nethermind Authentication
  slug: nethermind-io-authentication
  summary_line: apiKey · 1 scheme
- kind: domain-security
  name: Nethermind Domain Security
  slug: nethermind-io-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 2
skills:
- name: nethermind-io-scan-onchain-contract
  slug: nethermind-io-scan-onchain-contract
  url: https://artifacts.apis.io/nethermind-io/skills/nethermind-io-scan-onchain-contract.md
- name: nethermind-io-scan-repository-zip
  slug: nethermind-io-scan-repository-zip
  url: https://artifacts.apis.io/nethermind-io/skills/nethermind-io-scan-repository-zip.md
slug: nethermind-io
tags:
- Company
- Ethereum
- Blockchain
- Smart Contracts
- Security
- Auditing
- Artificial Intelligence
- MCP
website: https://nethermind.io/
---
