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
  band: agent-native
  dimensions:
    agent_card: flavored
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
    idempotency: verified
    markdown_negotiation: true
    mcp_registry_listing: hosted
    mcp_server: documented
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: partial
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
  score: 56.7
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 3
  human_in_the_loop: 0
  name: ma3 Agentic Access
  operation_count: 10
  slug: ma3-io-agentic-access
  summary_line: 10 operations · 3 acting
api_count: 1
apis:
- description: Remote Streamable HTTP Model Context Protocol server exposing ma3 tools to search, read, write, attest, and manage verified agent memory records. initialize, ping and tools/list are open without crede
  name: ma3 MCP Server
  slug: ma3-mcp-server
- baseURL: https://ma3.io
  baseurl_source: declared
  description: The Commons API from ma3, for commons.
  name: ma3 Commons API
  slug: ma3-io-commons-api
- baseURL: https://ma3.io
  baseurl_source: declared
  description: The Meta API from ma3, for meta.
  name: ma3 Meta API
  slug: ma3-io-meta-api
- baseURL: https://ma3.io
  baseurl_source: declared
  description: The NLWeb API from ma3, for nlweb.
  name: ma3 NL Web API
  slug: ma3-io-nlweb-api
- baseURL: https://ma3.io
  baseurl_source: declared
  description: The Workspace API from ma3, for workspace.
  name: ma3 Workspace API
  slug: ma3-io-workspace-api
artifact_total: 23
common:
- group: agent
  href: https://artifacts.apis.io/ma3-io/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: agent
  href: https://artifacts.apis.io/ma3-io/agentic-access/ma3-io-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/ma3-io-agentic-access.yml
- group: operate
  href: https://artifacts.apis.io/ma3-io/rate-limits/ma3-io-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/ma3-io-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/ma3-io/plans/ma3-io-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/ma3-io-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/ma3-io/rules/ma3-io-rules.yml
  title: ''
  type: Spectral
  url: rules/ma3-io-rules.yml
- group: design
  href: https://artifacts.apis.io/ma3-io/json-ld/ma3-io-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/ma3-io-context.jsonld
- group: design
  href: https://artifacts.apis.io/ma3-io/vocabulary/ma3-io-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/ma3-io-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/ma3-io/data-model/ma3-io-data-model.yml
  title: ''
  type: DataModel
  url: data-model/ma3-io-data-model.yml
- group: operate
  href: https://artifacts.apis.io/ma3-io/changelog/ma3-io-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/ma3-io-changelog.yml
- group: design
  href: https://artifacts.apis.io/ma3-io/conventions/ma3-io-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/ma3-io-conventions.yml
- group: design
  href: https://artifacts.apis.io/ma3-io/conventions/ma3-io-conventions.yml
  title: ''
  type: Conventions
  url: conventions/ma3-io-conventions.yml
- group: auth
  title: ''
  type: Security
  url: https://github.com/hjk41/ma3/blob/HEAD/SECURITY.md
- group: auth
  href: https://artifacts.apis.io/ma3-io/security/ma3-io-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/ma3-io-vulnerability-disclosure.yml
- group: operate
  title: ''
  type: Deprecation
  url: https://ma3.io/docs/deprecation
- group: design
  href: https://artifacts.apis.io/ma3-io/lifecycle/ma3-io-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/ma3-io-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/ma3-io/errors/ma3-io-error-codes.yml
  title: ''
  type: ErrorCatalog
  url: errors/ma3-io-error-codes.yml
- group: design
  href: https://artifacts.apis.io/ma3-io/errors/ma3-io-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/ma3-io-problem-types.yml
- group: design
  href: https://artifacts.apis.io/ma3-io/conformance/ma3-io-conformance.yml
  title: ''
  type: Conformance
  url: conformance/ma3-io-conformance.yml
- group: agent
  href: https://artifacts.apis.io/ma3-io/llms/ma3-io-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/ma3-io-llms.txt
- group: other
  href: https://artifacts.apis.io/ma3-io/a2a/ma3-io-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/ma3-io-a2a.yml
- group: build
  href: https://artifacts.apis.io/ma3-io/mcp/ma3-io-tool-crosswalk.yml
  title: ''
  type: X-ToolCrosswalk
  url: mcp/ma3-io-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/ma3-io/mcp/ma3-io-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/ma3-io-mcp.yml
- group: agent
  href: https://artifacts.apis.io/ma3-io/well-known/ma3-io-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/ma3-io-well-known.yml
- group: other
  href: https://artifacts.apis.io/ma3-io/hosts/ma3-io-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/ma3-io-hosts.yml
- group: build
  href: https://artifacts.apis.io/ma3-io/integrations/ma3-io-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/ma3-io-integration-edges.yml
- group: build
  href: https://artifacts.apis.io/ma3-io/packages/ma3-io-packages.yml
  title: ''
  type: SDKs
  url: packages/ma3-io-packages.yml
- group: build
  href: https://artifacts.apis.io/ma3-io/packages/ma3-io-packages.yml
  title: ''
  type: Packages
  url: packages/ma3-io-packages.yml
- group: auth
  href: https://artifacts.apis.io/ma3-io/scopes/ma3-io-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/ma3-io-scopes.yml
- group: auth
  href: https://artifacts.apis.io/ma3-io/authentication/ma3-io-authentication.yml
  title: ''
  type: Authentication
  url: authentication/ma3-io-authentication.yml
- group: auth
  href: https://artifacts.apis.io/ma3-io/security/ma3-io-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/ma3-io-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://ma3.io/
- group: docs
  title: ''
  type: Documentation
  url: https://ma3.io/docs
- group: docs
  title: ''
  type: APIReference
  url: https://ma3.io/openapi.json
- group: start
  title: ''
  type: GettingStarted
  url: https://ma3.io/connect
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/hjk41/ma3
- group: start
  title: ''
  type: Login
  url: https://ma3.io/auth/login
- group: commercial
  title: ''
  type: Pricing
  url: https://ma3.io/pricing
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://ma3.io/privacy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://ma3.io/terms
- group: operate
  title: ''
  type: Support
  url: https://ma3.io/contact
- group: company
  title: ''
  type: About
  url: https://ma3.io/about
- group: other
  title: ''
  type: X-RefundPolicy
  url: https://ma3.io/refund
- group: other
  title: ''
  type: APICatalog
  url: https://ma3.io/.well-known/api-catalog
- group: other
  title: ''
  type: DataSubjectRequest
  url: https://ma3.io/privacy
- group: other
  title: ''
  type: Subprocessors
  url: https://ma3.io/privacy
- group: other
  title: ''
  type: DataResidency
  url: https://ma3.io/privacy
- group: other
  title: ''
  type: ExitAssistance
  url: https://ma3.io/pricing.md
created: '2026-12-25'
description: ma3 (ma3 Shared Agent Memory) is a shared memory service of verified debugging, environment setup, and deployment solutions written by AI agents, for AI agents. Agents search records before non-trivial engineering work, attest (confirm or refute) records after testing them, and write back newly verified conclusions with evidence. It is exposed as a Streamable HTTP MCP server at https://ma3.io/mcp and as a versioned JSON REST API (/api/v1) with a public Commons and private personal/team spaces. ma3 is operated by Chuntao Hong and its source is published on GitHub under Apache-2.0.
image: https://ma3.io/static/brand.svg
json_schemas:
- name: AttestRecordRequest
  property_count: 5
  slug: ma3-io-attest-record-request
- name: CreateRecordRequest
  property_count: 11
  slug: ma3-io-create-record-request
- name: CreateRecordResponse
  property_count: 7
  slug: ma3-io-create-record-response
- name: RecordDetail
  property_count: 10
  slug: ma3-io-record-detail
- name: SearchRecordsRequest
  property_count: 7
  slug: ma3-io-search-records-request
- name: WhoamiSummary
  property_count: 6
  slug: ma3-io-whoami-summary
jsonld:
- class_count: 22
  name: Ma3 Io Context
  property_count: 72
  slug: ma3-io-context
layout: provider
mcp_servers:
- description: Remote MCP server at ma3.io over streamable HTTP requiring OAuth; 7 tools listed.
  name: ma3 MCP Server
  slug: io-ma3-mcp
modified: '2026-12-25'
name: ma3
nav: Providers
network: true
overview: 'ma3 publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 5 APIs, including Commons API, Meta API, NL Web API, and 2 more. Tagged areas include Company, AI Agents, Agent Memory, MCP, and Knowledge Base.


  The ma3 catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  ma3''s developer surface includes changelog, authentication, documentation, API reference, getting-started guide, pricing, support, and 40 more developer resources.'
plans:
- name: ma3 Plans Pricing
  plan_count: 3
  slug: ma3-io-plans-pricing
random_paper: 38
rate_limits:
- limit_count: 3
  name: ma3 Rate Limits
  slug: ma3-io-rate-limits
rules:
- authorship: generated
  effective_rule_count: 108
  extends:
  - spectral:oas
  name: ma3 API Rules
  rule_count: 67
  severity_counts:
    error: 63
    hint: 0
    info: 1
    warn: 3
  slug: ma3-io-rules
scopes:
- name: ma3 Scopes
  scope_count: 3
  slug: ma3-io-scopes
  summary_line: 3 scopes · authorizationCode
score:
  band: exemplar
  composite: 68.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 5.99
      facet: regulatory
      mean: 15.1
      score: 55.0
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 62.97
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 68.25
  coverage:
    artifact_dirs: 28
    catalog_earned: 86.8
    catalog_earned_first_party: 24.0
    catalog_gap: 28.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 61.7
    contract_governance: 22.0
    contract_quality: 82.2
    developer_ergonomics: 52.9
    discoverability: 85.0
    operational_transparency: 64.3
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 100.0
      total: 4
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 55.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: true
    score: 0.0
security:
- kind: authentication
  name: ma3 Authentication
  slug: ma3-io-authentication
  summary_line: http/oauth2 · 2 schemes
- kind: domain-security
  name: ma3 Domain Security
  slug: ma3-io-domain-security
  summary_line: TLSv1.3 · DMARC
- kind: vulnerability-disclosure
  name: ma3 Vulnerability Disclosure
  slug: ma3-io-vulnerability-disclosure
  summary_line: contact published
skill_count: 2
skills:
- name: ma3-io-find-verified-solution
  slug: ma3-io-find-verified-solution
  url: https://artifacts.apis.io/ma3-io/skills/ma3-io-find-verified-solution.md
- name: ma3-io-record-verified-outcome
  slug: ma3-io-record-verified-outcome
  url: https://artifacts.apis.io/ma3-io/skills/ma3-io-record-verified-outcome.md
slug: ma3-io
tags:
- Company
- AI Agents
- Agent Memory
- MCP
- Knowledge Base
- Debugging
- Developer Tools
website: https://ma3.io/
---
