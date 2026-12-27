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
  band_gated_from: agent-native
  dimensions:
    agent_card: conformant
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
    markdown_negotiation: true
    mcp_registry_listing: listed
    mcp_server: documented
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: paginated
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
  score: 60.3
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 6
  human_in_the_loop: 0
  name: Coherence Agentic Access
  operation_count: 21
  slug: getcoherence-io-agentic-access
  summary_line: 21 operations · 6 acting
api_count: 2
apis:
- baseURL: https://api.getcoherence.io/v1
  baseurl_source: declared
  description: Record / module / workspace activity feeds
  name: Coherence Activity API
  slug: getcoherence-io-activity-api
- baseURL: https://api.getcoherence.io/v1
  baseurl_source: declared
  description: Chat with a Coherence agent (Nash)
  name: Coherence Agents API
  slug: getcoherence-io-agents-api
- baseURL: https://api.getcoherence.io/v1
  baseurl_source: declared
  description: Confirm the workspace/user a key resolves to
  name: Coherence Identity API
  slug: getcoherence-io-identity-api
- baseURL: https://api.getcoherence.io/v1
  baseurl_source: declared
  description: API metadata (this document)
  name: Coherence Meta API
  slug: getcoherence-io-meta-api
- baseURL: https://api.getcoherence.io/v1
  baseurl_source: declared
  description: Module metadata and fields
  name: Coherence Modules API
  slug: getcoherence-io-modules-api
- baseURL: https://api.getcoherence.io/v1
  baseurl_source: declared
  description: CRUD over records in any module
  name: Coherence Records API
  slug: getcoherence-io-records-api
- baseURL: https://api.getcoherence.io/v1
  baseurl_source: declared
  description: Relationship (reference) reads
  name: Coherence References API
  slug: getcoherence-io-references-api
- baseURL: https://api.getcoherence.io/v1
  baseurl_source: declared
  description: Cross-module search
  name: Coherence Search API
  slug: getcoherence-io-search-api
artifact_total: 26
common:
- group: agent
  href: https://artifacts.apis.io/getcoherence-io/agentic-access/getcoherence-io-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/getcoherence-io-agentic-access.yml
- group: operate
  href: https://artifacts.apis.io/getcoherence-io/rate-limits/getcoherence-io-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/getcoherence-io-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/getcoherence-io/plans/getcoherence-io-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/getcoherence-io-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/getcoherence-io/rules/getcoherence-io-rules.yml
  title: ''
  type: Spectral
  url: rules/getcoherence-io-rules.yml
- group: design
  href: https://artifacts.apis.io/getcoherence-io/json-ld/getcoherence-io-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/getcoherence-io-context.jsonld
- group: design
  href: https://artifacts.apis.io/getcoherence-io/vocabulary/getcoherence-io-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/getcoherence-io-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/getcoherence-io/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/getcoherence-io/data-model/getcoherence-io-data-model.yml
  title: ''
  type: DataModel
  url: data-model/getcoherence-io-data-model.yml
- group: operate
  href: https://artifacts.apis.io/getcoherence-io/changelog/getcoherence-io-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/getcoherence-io-changelog.yml
- group: design
  href: https://artifacts.apis.io/getcoherence-io/conventions/getcoherence-io-conventions.yml
  title: ''
  type: Conventions
  url: conventions/getcoherence-io-conventions.yml
- group: operate
  title: ''
  type: Deprecation
  url: https://getcoherence.io/docs/api/versioning
- group: operate
  title: ''
  type: StatusPage
  url: https://status.getcoherence.io/
- group: design
  href: https://artifacts.apis.io/getcoherence-io/lifecycle/getcoherence-io-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/getcoherence-io-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/getcoherence-io/errors/getcoherence-io-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/getcoherence-io-problem-types.yml
- group: design
  href: https://artifacts.apis.io/getcoherence-io/conformance/getcoherence-io-conformance.yml
  title: ''
  type: Conformance
  url: conformance/getcoherence-io-conformance.yml
- group: other
  href: https://artifacts.apis.io/getcoherence-io/overlays/getcoherence-io-openapi-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/getcoherence-io-openapi-overlay.yaml
- group: agent
  href: https://artifacts.apis.io/getcoherence-io/llms/getcoherence-io-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/getcoherence-io-llms.txt
- group: other
  href: https://artifacts.apis.io/getcoherence-io/a2a/getcoherence-io-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/getcoherence-io-a2a.yml
- group: build
  href: https://artifacts.apis.io/getcoherence-io/mcp/getcoherence-io-tool-crosswalk.yml
  title: ''
  type: X-ToolCrosswalk
  url: mcp/getcoherence-io-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/getcoherence-io/mcp/getcoherence-io-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/getcoherence-io-mcp.yml
- group: auth
  href: https://artifacts.apis.io/getcoherence-io/well-known/getcoherence-io-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/getcoherence-io-security.txt
- group: agent
  href: https://artifacts.apis.io/getcoherence-io/well-known/getcoherence-io-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/getcoherence-io-well-known.yml
- group: other
  href: https://artifacts.apis.io/getcoherence-io/hosts/getcoherence-io-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/getcoherence-io-hosts.yml
- group: build
  href: https://artifacts.apis.io/getcoherence-io/integrations/getcoherence-io-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/getcoherence-io-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/getcoherence-io/vendors/getcoherence-io-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/getcoherence-io-vendors.yml
- group: build
  href: https://artifacts.apis.io/getcoherence-io/packages/getcoherence-io-packages.yml
  title: ''
  type: SDKs
  url: packages/getcoherence-io-packages.yml
- group: build
  href: https://artifacts.apis.io/getcoherence-io/packages/getcoherence-io-packages.yml
  title: ''
  type: Packages
  url: packages/getcoherence-io-packages.yml
- group: auth
  title: ''
  type: Security
  url: https://getcoherence.io/security
- group: auth
  href: https://artifacts.apis.io/getcoherence-io/authentication/getcoherence-io-authentication.yml
  title: ''
  type: Authentication
  url: authentication/getcoherence-io-authentication.yml
- group: auth
  href: https://artifacts.apis.io/getcoherence-io/security/getcoherence-io-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/getcoherence-io-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/getcoherence-io/security/getcoherence-io-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/getcoherence-io-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://getcoherence.io/
- group: docs
  title: ''
  type: Documentation
  url: https://getcoherence.io/docs
- group: docs
  title: ''
  type: APIReference
  url: https://getcoherence.io/openapi.json
- group: start
  title: ''
  type: GettingStarted
  url: https://getcoherence.io/docs/getting-started/start-guide
- group: company
  title: ''
  type: Blog
  url: https://getcoherence.io/blog
- group: operate
  title: ''
  type: ChangeLog
  url: https://getcoherence.io/changelog
- group: commercial
  title: ''
  type: Pricing
  url: https://getcoherence.io/pricing
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://getcoherence.io/privacy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://getcoherence.io/terms
- group: operate
  title: ''
  type: Roadmap
  url: https://getcoherence.io/roadmap
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/getcoherence
- group: operate
  title: ''
  type: Support
  url: https://getcoherence.io/contact
- group: start
  title: ''
  type: Login
  url: https://app.getcoherence.io
- group: operate
  title: ''
  type: Community
  url: https://community.getcoherence.io/
- group: other
  title: ''
  type: Subprocessors
  url: https://getcoherence.io/subprocessors
- group: other
  title: ''
  type: DataResidency
  url: https://getcoherence.io/subprocessors
- group: other
  title: ''
  type: DataSubjectRequest
  url: https://getcoherence.io/privacy
- group: operate
  title: ''
  type: IncidentNotification
  url: https://getcoherence.io/dpa
- group: other
  title: ''
  type: ExitAssistance
  url: https://getcoherence.io/terms
created: '2026-12-25'
description: Coherence is an agentic customer operations platform operated by Brightyard, Inc. that unifies CRM records, two-way email and calendar sync, custom no-code modules, campaigns, websites, workflows and governed AI agents (Nash) in one shared workspace. Developers reach it through a public, agent-facing REST API at api.getcoherence.io/v1 authenticated with scoped workspace API keys, an official TypeScript SDK (@coherenceos/sdk), and an official local stdio MCP server (@coherenceos/mcp-server) for Claude Desktop, Cursor and other MCP clients.
image: https://getcoherence.io/android-chrome-512x512.png
json_schemas:
- name: AgentResponse
  property_count: 5
  slug: getcoherence-io-agent-response
- name: Field
  property_count: 4
  slug: getcoherence-io-field
- name: Identity
  property_count: 6
  slug: getcoherence-io-identity
- name: Module
  property_count: 3
  slug: getcoherence-io-module
- name: RecordCreate
  property_count: 3
  slug: getcoherence-io-record-create
- name: Record
  property_count: 7
  slug: getcoherence-io-record
jsonld:
- class_count: 8
  name: Getcoherence Io Context
  property_count: 26
  slug: getcoherence-io-context
layout: provider
mcp_servers:
- description: MCP server requiring an API key; 13 tools listed.
  name: Coherence MCP Server
  slug: coherence-mcp-server
modified: '2026-12-25'
name: Coherence
nav: Providers
network: true
overview: 'Coherence publishes 2 API contracts, indexed on the [APIs.io](https://apis.io/) network as 8 APIs, including Activity API, Agents API, Identity API, and 5 more. Tagged areas include Company, CRM, XRM, Customer Operations, and AI Agents.


  The Coherence catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Coherence''s developer surface includes changelog, authentication, documentation, API reference, getting-started guide, engineering blog, pricing, and 43 more developer resources.'
plans:
- name: Coherence Plans Pricing
  plan_count: 4
  slug: getcoherence-io-plans-pricing
random_paper: 1
rate_limits:
- limit_count: 2
  name: Coherence Rate Limits
  slug: getcoherence-io-rate-limits
rules:
- authorship: generated
  effective_rule_count: 109
  extends:
  - spectral:oas
  name: Coherence API Rules
  rule_count: 68
  severity_counts:
    error: 63
    hint: 0
    info: 1
    warn: 4
  slug: getcoherence-io-rules
score:
  band: exemplar
  composite: 68.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 5.15
      facet: regulatory
      mean: 15.1
      score: 49.4
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 63.96
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 68.4
  coverage:
    artifact_dirs: 28
    catalog_earned: 82.8
    catalog_earned_first_party: 20.0
    catalog_gap: 32.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 61.7
    contract_governance: 22.0
    contract_quality: 80.7
    developer_ergonomics: 55.2
    discoverability: 81.7
    operational_transparency: 73.8
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 88.9
      total: 9
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 49.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: true
    score: 0.0
security:
- kind: authentication
  name: Coherence Authentication
  slug: getcoherence-io-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: Coherence Domain Security
  slug: getcoherence-io-domain-security
  summary_line: TLSv1.3 · DMARC
- kind: vulnerability-disclosure
  name: Coherence Vulnerability Disclosure
  slug: getcoherence-io-vulnerability-disclosure
  summary_line: security.txt · contact published
skill_count: 3
skills:
- name: delegate-to-nash
  slug: getcoherence-io-delegate-to-nash
  url: https://artifacts.apis.io/getcoherence-io/skills/getcoherence-io-delegate-to-nash.md
- name: manage-records
  slug: getcoherence-io-manage-records
  url: https://artifacts.apis.io/getcoherence-io/skills/getcoherence-io-manage-records.md
- name: search-workspace
  slug: getcoherence-io-search-workspace
  url: https://artifacts.apis.io/getcoherence-io/skills/getcoherence-io-search-workspace.md
slug: getcoherence-io
tags:
- Company
- CRM
- XRM
- Customer Operations
- AI Agents
- Email
- Calendar
- Workflow Automation
- MCP
- No-Code
website: https://getcoherence.io/
---
