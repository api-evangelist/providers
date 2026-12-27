---
access_model:
  confidence: high
  gated: none
  gated_source:
  - onboarding
  label: Free · Open access
  onboarding: open
  pricing: free
  public: true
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
    agent_card: conformant
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: open
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: verified
    event_surface_described: false
    idempotency: verified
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
    pagination_ratio: partial
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: verified
    ratelimit_headers_declared: full
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 56.0
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 7
  human_in_the_loop: 0
  name: Vibe Shipped Agentic Access
  operation_count: 29
  slug: vibeshipped-io-agentic-access
  summary_line: 29 operations · 7 acting
api_count: 1
apis:
- baseURL: https://vibeshipped.io
  baseurl_source: declared
  description: Search and read sourced apps built with AI coding tools, with build tool, category, source link and stated revenue, and download the whole open dataset.
  name: Vibe Shipped Apps API
  slug: vibeshipped-io-apps-api
- baseURL: https://vibeshipped.io
  baseurl_source: declared
  description: List dated additions and updates to apps, AI build tools, agent toolbox entries and harnesses, newest first, filtered by date and type.
  name: Vibe Shipped Changes API
  slug: vibeshipped-io-changes-api
- baseURL: https://vibeshipped.io
  baseurl_source: declared
  description: Browse AI agents, MCP servers and skills with verification status, read one entry with install snippets, and get nightly reliability trends and the MCP context token cost benchmark.
  name: Vibe Shipped Directory API
  slug: vibeshipped-io-directory-api
- baseURL: https://vibeshipped.io
  baseurl_source: declared
  description: 'Agent Registry endpoints following the ARD discovery draft: search, facet and list MCP servers, agents and skills.'
  name: Vibe Shipped Agent discovery API
  slug: vibeshipped-io-agent-discovery-api
- baseURL: https://vibeshipped.io
  baseurl_source: declared
  description: Audit an mcp.json or server list for estimated context tokens, sign-in needs, failing servers and schema drift, with an A-F grade and lighter alternatives.
  name: Vibe Shipped Audit API
  slug: vibeshipped-io-audit-api
- baseURL: https://vibeshipped.io
  baseurl_source: declared
  description: Service health with the latest nightly probe times, public site statistics, and agent trend findings.
  name: Vibe Shipped Operations API
  slug: vibeshipped-io-operations-api
- baseURL: https://vibeshipped.io
  baseurl_source: declared
  description: Natural-language keyword search across apps, harnesses and tools, and verified MCP servers, agents or skills for a stated task.
  name: Vibe Shipped Search API
  slug: vibeshipped-io-search-api
- baseURL: https://vibeshipped.io
  baseurl_source: declared
  description: Create, update or withdraw a pending app submission and claim a directory listing. Every submission is reviewed by a person.
  name: Vibe Shipped Submissions API
  slug: vibeshipped-io-submissions-api
- baseURL: https://vibeshipped.io
  baseurl_source: declared
  description: AI build tools, coding-agent harnesses and agentic tools with licence, GitHub stars, documented features and official pricing.
  name: Vibe Shipped Tools & harnesses API
  slug: vibeshipped-io-tools-harnesses-api
artifact_total: 26
common:
- group: operate
  href: https://artifacts.apis.io/vibeshipped-io/rate-limits/vibeshipped-io-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/vibeshipped-io-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/vibeshipped-io/plans/vibeshipped-io-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/vibeshipped-io-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/vibeshipped-io/conventions/vibeshipped-io-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/vibeshipped-io-conventions.yml
- group: design
  href: https://artifacts.apis.io/vibeshipped-io/conventions/vibeshipped-io-conventions.yml
  title: ''
  type: Conventions
  url: conventions/vibeshipped-io-conventions.yml
- group: design
  href: https://artifacts.apis.io/vibeshipped-io/lifecycle/vibeshipped-io-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/vibeshipped-io-lifecycle.yml
- group: other
  href: https://artifacts.apis.io/vibeshipped-io/overlays/vibeshipped-io-directory-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/vibeshipped-io-directory-overlay.yaml
- group: auth
  href: https://artifacts.apis.io/vibeshipped-io/well-known/vibeshipped-io-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/vibeshipped-io-security.txt
- group: build
  href: https://artifacts.apis.io/vibeshipped-io/integrations/vibeshipped-io-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/vibeshipped-io-integration-edges.yml
- group: auth
  href: https://artifacts.apis.io/vibeshipped-io/security/vibeshipped-io-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/vibeshipped-io-vulnerability-disclosure.yml
- group: other
  href: https://artifacts.apis.io/vibeshipped-io/capabilities/vibeshipped-io-capability-edges.yml
  title: Vibe Shipped Business Capability Map
  type: X-CapabilityMap
  url: capabilities/vibeshipped-io-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/vibeshipped-io/agentic-access/vibeshipped-io-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/vibeshipped-io-agentic-access.yml
- group: design
  href: https://artifacts.apis.io/vibeshipped-io/rules/vibeshipped-io-rules.yml
  title: ''
  type: Spectral
  url: rules/vibeshipped-io-rules.yml
- group: design
  href: https://artifacts.apis.io/vibeshipped-io/json-ld/vibeshipped-io-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/vibeshipped-io-context.jsonld
- group: design
  href: https://artifacts.apis.io/vibeshipped-io/vocabulary/vibeshipped-io-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/vibeshipped-io-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/vibeshipped-io/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/vibeshipped-io/data-model/vibeshipped-io-data-model.yml
  title: ''
  type: DataModel
  url: data-model/vibeshipped-io-data-model.yml
- group: operate
  href: https://artifacts.apis.io/vibeshipped-io/changelog/vibeshipped-io-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/vibeshipped-io-changelog.yml
- group: auth
  href: https://artifacts.apis.io/vibeshipped-io/authentication/vibeshipped-io-authentication.yml
  title: ''
  type: Authentication
  url: authentication/vibeshipped-io-authentication.yml
- group: design
  href: https://artifacts.apis.io/vibeshipped-io/errors/vibeshipped-io-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/vibeshipped-io-problem-types.yml
- group: design
  href: https://artifacts.apis.io/vibeshipped-io/conformance/vibeshipped-io-conformance.yml
  title: ''
  type: Conformance
  url: conformance/vibeshipped-io-conformance.yml
- group: agent
  href: https://artifacts.apis.io/vibeshipped-io/llms/vibeshipped-io-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/vibeshipped-io-llms.txt
- group: other
  href: https://artifacts.apis.io/vibeshipped-io/a2a/vibeshipped-io-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/vibeshipped-io-a2a.yml
- group: build
  href: https://artifacts.apis.io/vibeshipped-io/mcp/vibeshipped-io-tool-crosswalk.yml
  title: ''
  type: X-ToolCrosswalk
  url: mcp/vibeshipped-io-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/vibeshipped-io/mcp/vibeshipped-io-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/vibeshipped-io-mcp.yml
- group: agent
  href: https://artifacts.apis.io/vibeshipped-io/well-known/vibeshipped-io-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/vibeshipped-io-well-known.yml
- group: other
  href: https://artifacts.apis.io/vibeshipped-io/hosts/vibeshipped-io-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/vibeshipped-io-hosts.yml
- group: other
  href: https://artifacts.apis.io/vibeshipped-io/vendors/vibeshipped-io-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/vibeshipped-io-vendors.yml
- group: start
  title: ''
  type: GettingStarted
  url: https://vibeshipped.io/developers#api
- group: auth
  href: https://artifacts.apis.io/vibeshipped-io/security/vibeshipped-io-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/vibeshipped-io-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://vibeshipped.io/
- group: docs
  title: ''
  type: Documentation
  url: https://vibeshipped.io/developers
- group: docs
  title: ''
  type: APIReference
  url: https://vibeshipped.io/openapi.json
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://vibeshipped.io/privacy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://vibeshipped.io/terms
- group: operate
  title: ''
  type: Contact
  url: https://vibeshipped.io/contact
- group: start
  title: ''
  type: DeveloperPortal
  url: https://vibeshipped.io/developers
- group: commercial
  title: ''
  type: Pricing
  url: https://vibeshipped.io/pricing
- group: operate
  title: ''
  type: Support
  url: https://vibeshipped.io/contact
- group: operate
  title: ''
  type: StatusPage
  url: https://vibeshipped.io/status
- group: operate
  title: ''
  type: Deprecation
  url: https://vibeshipped.io/developers#versioning
- group: operate
  title: What's new
  type: ChangeLog
  url: https://vibeshipped.io/changes
- group: auth
  title: ''
  type: Security
  url: https://vibeshipped.io/.well-known/security.txt
- group: other
  title: ''
  type: DataSubjectRequest
  url: https://vibeshipped.io/privacy
- group: other
  title: APIs.json (provider-hosted)
  type: APIsJSON
  url: https://vibeshipped.io/.well-known/apis.json
- group: commercial
  title: Plans (provider-hosted)
  type: Plans
  url: https://vibeshipped.io/plans.json
- group: operate
  title: Rate limits (provider-hosted)
  type: RateLimits
  url: https://vibeshipped.io/rate-limits.json
- group: build
  title: ''
  type: GitHubRepository
  url: https://github.com/sorindecu/vibeshipped-agent
created: '2026-11-28'
description: Vibe Shipped is a sourced directory of real apps built with AI coding tools, together with the build tools, coding-agent harnesses, AI agents, MCP servers and skills behind them. Listed remote MCP servers are probed nightly for availability, sign-in and context token cost. A public REST API, a remote MCP server and a CC BY 4.0 open dataset are free, with no API key, account or registration.
image: https://vibeshipped.io/opengraph-image.png?8b04844a071617db
json_schemas:
- name: App
  property_count: 18
  slug: vibeshipped-io-app
- name: Change
  property_count: 9
  slug: vibeshipped-io-change
- name: Harness
  property_count: 24
  slug: vibeshipped-io-harness
- name: Tool
  property_count: 15
  slug: vibeshipped-io-tool
jsonld:
- class_count: 5
  name: Vibeshipped Io Context
  property_count: 59
  slug: vibeshipped-io-context
layout: provider
mcp_servers:
- description: Remote MCP server at vibeshipped.io over streamable HTTP; 10 tools listed.
  name: Vibe Shipped MCP Server
  slug: io-github-sorindecu-vibeshipped
modified: '2026-12-25'
name: Vibe Shipped
nav: Providers
network: true
overview: 'Vibe Shipped publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 9 APIs, including Apps API, Changes API, Directory API, and 6 more. Tagged areas include Artificial Intelligence, Directory, Data, Marketplace, and OpenAPI.


  The Vibe Shipped catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Vibe Shipped''s developer surface includes changelog, authentication, getting-started guide, documentation, API reference, pricing, support, and 40 more developer resources.'
plans:
- name: Vibe Shipped Plans Pricing
  plan_count: 1
  slug: vibeshipped-io-plans-pricing
random_paper: 32
rate_limits:
- limit_count: 1
  name: Vibe Shipped Rate Limits
  slug: vibeshipped-io-rate-limits
rules:
- authorship: generated
  effective_rule_count: 102
  extends:
  - spectral:oas
  name: Vibe Shipped API Rules
  rule_count: 61
  severity_counts:
    error: 52
    hint: 0
    info: 3
    warn: 6
  slug: vibeshipped-io-rules
score:
  band: exemplar
  composite: 66.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.42
      facet: regulatory
      mean: 15.1
      score: 31.2
      weight: 0.15
    - against: peer mean
      contribution: 5.4
      facet: upsert
      mean: 7.06
      score: 61.1
      weight: 0.1
    base: 58.93
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 66.74
  coverage:
    artifact_dirs: 29
    catalog_earned: 78.8
    catalog_earned_first_party: 16.0
    catalog_gap: 36.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 22.0
  facets:
    access_clarity: 42.6
    contract_governance: 22.0
    contract_quality: 70.1
    developer_ergonomics: 60.5
    discoverability: 91.7
    operational_transparency: 69.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 44.7
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 100.0
      total: 9
    mcp: first-party
    skills: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 31.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: rising
  upsert:
    applies: true
    score: 61.1
security:
- kind: authentication
  name: Vibe Shipped Authentication
  slug: vibeshipped-io-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: Vibe Shipped Domain Security
  slug: vibeshipped-io-domain-security
  summary_line: TLSv1.3 · HSTS
- kind: vulnerability-disclosure
  name: Vibe Shipped Vulnerability Disclosure
  slug: vibeshipped-io-vulnerability-disclosure
  summary_line: security.txt · contact published
skill_count: 4
skills:
- name: vibeshipped-io-audit-mcp-config
  slug: vibeshipped-io-audit-mcp-config
  url: https://artifacts.apis.io/vibeshipped-io/skills/vibeshipped-io-audit-mcp-config.md
- name: vibeshipped-io-find-verified-tool
  slug: vibeshipped-io-find-verified-tool
  url: https://artifacts.apis.io/vibeshipped-io/skills/vibeshipped-io-find-verified-tool.md
- name: vibeshipped-io-research-ai-coding-tools
  slug: vibeshipped-io-research-ai-coding-tools
  url: https://artifacts.apis.io/vibeshipped-io/skills/vibeshipped-io-research-ai-coding-tools.md
- name: vibeshipped-io-submit-and-withdraw-app
  slug: vibeshipped-io-submit-and-withdraw-app
  url: https://artifacts.apis.io/vibeshipped-io/skills/vibeshipped-io-submit-and-withdraw-app.md
slug: vibeshipped-io
tags:
- Artificial Intelligence
- Directory
- Data
- Marketplace
- OpenAPI
- MCP
website: https://vibeshipped.io/
---
