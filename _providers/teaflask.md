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
  - sandbox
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
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: verified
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
    pagination_ratio: partial
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 35.8
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 146
  human_in_the_loop: 8
  name: Teaflask Agentic Access
  operation_count: 251
  slug: teaflask-agentic-access
  summary_line: 251 operations · 146 acting · 8 human-in-the-loop
api_count: 2
apis:
- description: Remote HTTP MCP server that lets an AI tool such as Claude Code, Claude or ChatGPT work in a Teaflask organization as the signed-in member, with OAuth sign-in and per-group read or read-and-write tool
  name: Teaflask MCP Server
  slug: teaflask-mcp-server
- baseURL: https://api.teaflask.com
  baseurl_source: declared
  description: The authed API from Teaflask, for authed.
  name: Teaflask Authed API
  slug: teaflask-authed-api
- baseURL: https://api.teaflask.com
  baseurl_source: declared
  description: The public API from Teaflask, for public.
  name: Teaflask Public API
  slug: teaflask-public-api
- baseURL: https://api.teaflask.com
  baseurl_source: declared
  description: The webhooks API from Teaflask, for webhooks.
  name: Teaflask Webhooks API
  slug: teaflask-webhooks-api
artifact_total: 21
common:
- group: agent
  href: https://artifacts.apis.io/teaflask/mcp/teaflask-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/teaflask-mcp.yml
- group: agent
  href: https://artifacts.apis.io/teaflask/agentic-access/teaflask-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/teaflask-agentic-access.yml
- group: operate
  href: https://artifacts.apis.io/teaflask/rate-limits/teaflask-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/teaflask-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/teaflask/plans/teaflask-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/teaflask-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/teaflask/rules/teaflask-rules.yml
  title: ''
  type: Spectral
  url: rules/teaflask-rules.yml
- group: design
  href: https://artifacts.apis.io/teaflask/json-ld/teaflask-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/teaflask-context.jsonld
- group: design
  href: https://artifacts.apis.io/teaflask/vocabulary/teaflask-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/teaflask-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/teaflask/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/teaflask/data-model/teaflask-data-model.yml
  title: ''
  type: DataModel
  url: data-model/teaflask-data-model.yml
- group: design
  href: https://artifacts.apis.io/teaflask/components/teaflask-components.yml
  title: ''
  type: Components
  url: components/teaflask-components.yml
- group: operate
  href: https://artifacts.apis.io/teaflask/changelog/teaflask-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/teaflask-changelog.yml
- group: design
  href: https://artifacts.apis.io/teaflask/conventions/teaflask-conventions.yml
  title: ''
  type: Conventions
  url: conventions/teaflask-conventions.yml
- group: start
  href: https://artifacts.apis.io/teaflask/sandbox/teaflask-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/teaflask-sandbox.yml
- group: auth
  title: ''
  type: Compliance
  url: https://trust.teaflask.com/
- group: auth
  href: https://artifacts.apis.io/teaflask/security/teaflask-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/teaflask-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/teaflask/authentication/teaflask-authentication.yml
  title: ''
  type: Authentication
  url: authentication/teaflask-authentication.yml
- group: design
  href: https://artifacts.apis.io/teaflask/lifecycle/teaflask-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/teaflask-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/teaflask/errors/teaflask-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/teaflask-problem-types.yml
- group: design
  href: https://artifacts.apis.io/teaflask/conformance/teaflask-conformance.yml
  title: ''
  type: Conformance
  url: conformance/teaflask-conformance.yml
- group: agent
  href: https://artifacts.apis.io/teaflask/llms/teaflask-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/teaflask-llms.txt
- group: auth
  href: https://artifacts.apis.io/teaflask/well-known/teaflask-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/teaflask-security.txt
- group: agent
  href: https://artifacts.apis.io/teaflask/well-known/teaflask-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/teaflask-well-known.yml
- group: other
  href: https://artifacts.apis.io/teaflask/hosts/teaflask-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/teaflask-hosts.yml
- group: build
  href: https://artifacts.apis.io/teaflask/integrations/teaflask-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/teaflask-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/teaflask/vendors/teaflask-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/teaflask-vendors.yml
- group: build
  href: https://artifacts.apis.io/teaflask/packages/teaflask-packages.yml
  title: ''
  type: SDKs
  url: packages/teaflask-packages.yml
- group: build
  href: https://artifacts.apis.io/teaflask/packages/teaflask-packages.yml
  title: ''
  type: Packages
  url: packages/teaflask-packages.yml
- group: auth
  title: ''
  type: Security
  url: https://teaflask.com/security/
- group: auth
  href: https://artifacts.apis.io/teaflask/security/teaflask-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/teaflask-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/teaflask/security/teaflask-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/teaflask-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://teaflask.com
- group: docs
  title: ''
  type: Documentation
  url: https://docs.teaflask.com
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.teaflask.com/getting-started
- group: company
  title: ''
  type: Blog
  url: https://teaflask.com/blog/
- group: operate
  title: ''
  type: ChangeLog
  url: https://teaflask.com/changelog/
- group: commercial
  title: ''
  type: Pricing
  url: https://teaflask.com/pricing/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://teaflask.com/privacy/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://teaflask.com/terms/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/teaflask
- group: operate
  title: ''
  type: Support
  url: https://docs.teaflask.com/support
- group: start
  title: ''
  type: Login
  url: https://app.teaflask.com/
- group: other
  title: ''
  type: Subprocessors
  url: https://trust.teaflask.com/subprocessors
- group: other
  title: ''
  type: DataSubjectRequest
  url: https://teaflask.com/privacy/
- group: commercial
  title: ''
  type: GlobalPrivacyControl
  url: https://teaflask.com/privacy/
- group: other
  title: ''
  type: DataResidency
  url: https://teaflask.com/privacy/
- group: operate
  title: ''
  type: IncidentNotification
  url: https://teaflask.com/privacy/
created: '2026-12-24'
description: 'Teaflask (Waffer, Inc., doing business as Teaflask; Y Combinator-backed) is the AI layer for software products: it connects to a company''s code repository and documentation, writes and verifies hosted docs, and grows an embedded AI agent that answers users and acts on their behalf through the company''s own API as registered actions. It ships the @teaflask/assistant UI package, Steep for capturing user journeys, a Slack agent, and a remote OAuth-protected MCP server at api.teaflask.com/mcp that lets AI tools work inside a Teaflask organization.'
json_schemas:
- name: DocDetailResponse
  property_count: 19
  slug: teaflask-doc-detail-response
- name: OrgActionProposalSummaryResponse
  property_count: 20
  slug: teaflask-org-action-proposal-summary-response
- name: OrgActionResponse
  property_count: 27
  slug: teaflask-org-action-response
- name: SteepKeyResponse
  property_count: 22
  slug: teaflask-steep-key-response
- name: SteepSessionDetail
  property_count: 28
  slug: teaflask-steep-session-detail
- name: TestDetail
  property_count: 24
  slug: teaflask-test-detail
jsonld:
- class_count: 120
  name: Teaflask Context
  property_count: 256
  slug: teaflask-context
layout: provider
mcp_servers:
- description: Remote MCP server at api.teaflask.com requiring OAuth.
  name: Teaflask MCP Server
  slug: teaflask-mcp-server
modified: '2026-12-24'
name: Teaflask
nav: Providers
network: true
overview: 'Teaflask publishes 2 API contracts, indexed on the [APIs.io](https://apis.io/) network as 4 APIs, including Authed API, Public API, Webhooks API, and 1 more. Tagged areas include Company, AI Agents, Artificial Intelligence, Documentation, and Developer Tools.


  The Teaflask catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Teaflask''s developer surface includes changelog, sandbox, authentication, documentation, getting-started guide, engineering blog, pricing, and 39 more developer resources.'
plans:
- name: Teaflask Plans Pricing
  plan_count: 2
  slug: teaflask-plans-pricing
random_paper: 3
rate_limits:
- limit_count: 11
  name: Teaflask Rate Limits
  slug: teaflask-rate-limits
rules:
- authorship: generated
  effective_rule_count: 87
  extends:
  - spectral:oas
  name: Teaflask API Rules
  rule_count: 46
  severity_counts:
    error: 35
    hint: 0
    info: 2
    warn: 9
  slug: teaflask-rules
score:
  band: exemplar
  composite: 68.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 5.44
      facet: regulatory
      mean: 15.1
      score: 51.4
      weight: 0.15
    - against: peer mean
      contribution: 3.18
      facet: upsert
      mean: 7.06
      score: 38.9
      weight: 0.1
    base: 60.15
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 68.78
  coverage:
    artifact_dirs: 28
    catalog_earned: 80.8
    catalog_earned_first_party: 20.0
    catalog_gap: 34.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 66.0
    contract_governance: 22.0
    contract_quality: 70.7
    developer_ergonomics: 55.2
    discoverability: 81.7
    operational_transparency: 57.1
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 100.0
      total: 3
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 51.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: true
    score: 38.9
security:
- kind: authentication
  name: Teaflask Authentication
  slug: teaflask-authentication
  summary_line: 4 schemes
- kind: domain-security
  name: Teaflask Domain Security
  slug: teaflask-domain-security
  summary_line: TLSv1.3 · DMARC
- kind: vulnerability-disclosure
  name: Teaflask Vulnerability Disclosure
  slug: teaflask-vulnerability-disclosure
  summary_line: security.txt · contact published
- kind: trust-center
  name: Teaflask Trust Center
  slug: teaflask-trust-center
  summary_line: SOC 2 Type II
skill_count: 1
skills:
- name: teaflask-manage-organization-members
  slug: teaflask-manage-organization-members
  url: https://artifacts.apis.io/teaflask/skills/teaflask-manage-organization-members.md
slug: teaflask
tags:
- Company
- AI Agents
- Artificial Intelligence
- Documentation
- Developer Tools
- MCP
- Embedded Assistants
- Software-as-a-Service
website: https://teaflask.com
---
