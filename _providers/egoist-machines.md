---
access_model:
  confidence: high
  gated: none
  gated_source:
  - onboarding
  label: Paid (free trial) · Self-serve signup
  onboarding: self-serve
  pricing: paid
  public: false
  source:
  - plans
  - authentication
  - scopes
  - rate-limits
  - security
  trial: true
  try_now: true
agent_readiness:
  band: agent-native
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
    event_surface_described: verified
    idempotency: verified
    markdown_negotiation: true
    mcp_registry_listing: na
    mcp_server: verified
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: partial
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: paginated
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: verified
    ratelimit_headers_declared: na
    reversibility_documented: verified
    spec_presence: true
    unattended_agent_grants: served
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 71.6
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 25
  human_in_the_loop: 0
  name: Egoist Machines Agentic Access
  operation_count: 37
  slug: egoist-machines-agentic-access
  summary_line: 37 operations · 25 acting
api_count: 2
apis:
- baseURL: https://ink.ego.ist
  baseurl_source: declared
  description: The Academic API from Egoist Machines, for academic.
  name: Egoist Machines Academic API
  slug: egoist-machines-academic-api
- baseURL: https://ink.ego.ist
  baseurl_source: declared
  description: The Agent API from Egoist Machines, for agent.
  name: Egoist Machines Agent API
  slug: egoist-machines-agent-api
- baseURL: https://ink.ego.ist
  baseurl_source: declared
  description: The Models API from Egoist Machines, for models.
  name: Egoist Machines Models API
  slug: egoist-machines-models-api
- baseURL: https://passport.ego.ist
  baseurl_source: declared
  description: The Partner API from Egoist Machines, for partner.
  name: Egoist Machines Partner API
  slug: egoist-machines-partner-api
- baseURL: https://ink.ego.ist
  baseurl_source: declared
  description: The Rewrites API from Egoist Machines, for rewrites.
  name: Egoist Machines Rewrites API
  slug: egoist-machines-rewrites-api
- baseURL: https://ink.ego.ist
  baseurl_source: declared
  description: The Writes API from Egoist Machines, for writes.
  name: Egoist Machines Writes API
  slug: egoist-machines-writes-api
artifact_total: 35
asyncapis:
- description: ''
  name: Egoist Machines Webhooks
  slug: egoist-machines-webhooks
common:
- group: agent
  href: https://artifacts.apis.io/egoist-machines/agentic-access/egoist-machines-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/egoist-machines-agentic-access.yml
- group: operate
  href: https://artifacts.apis.io/egoist-machines/rate-limits/egoist-machines-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/egoist-machines-rate-limits.yml
- group: operate
  href: https://artifacts.apis.io/egoist-machines/rate-limits/egoist-machines-passport-partner-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/egoist-machines-passport-partner-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/egoist-machines/plans/egoist-machines-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/egoist-machines-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/egoist-machines/rules/egoist-machines-rules.yml
  title: ''
  type: Spectral
  url: rules/egoist-machines-rules.yml
- group: design
  href: https://artifacts.apis.io/egoist-machines/json-ld/egoist-machines-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/egoist-machines-context.jsonld
- group: design
  href: https://artifacts.apis.io/egoist-machines/vocabulary/egoist-machines-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/egoist-machines-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/egoist-machines/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/egoist-machines/asyncapi/egoist-machines-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/egoist-machines-webhooks.yml
- group: design
  href: https://artifacts.apis.io/egoist-machines/data-model/egoist-machines-data-model.yml
  title: ''
  type: DataModel
  url: data-model/egoist-machines-data-model.yml
- group: operate
  href: https://artifacts.apis.io/egoist-machines/changelog/egoist-machines-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/egoist-machines-changelog.yml
- group: design
  href: https://artifacts.apis.io/egoist-machines/conventions/egoist-machines-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/egoist-machines-conventions.yml
- group: design
  href: https://artifacts.apis.io/egoist-machines/conventions/egoist-machines-conventions.yml
  title: ''
  type: Conventions
  url: conventions/egoist-machines-conventions.yml
- group: auth
  href: https://artifacts.apis.io/egoist-machines/scopes/egoist-machines-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/egoist-machines-scopes.yml
- group: operate
  href: https://artifacts.apis.io/egoist-machines/lifecycle/egoist-machines-lifecycle.yml
  title: ''
  type: Deprecation
  url: lifecycle/egoist-machines-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/egoist-machines/lifecycle/egoist-machines-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/egoist-machines-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/egoist-machines/errors/egoist-machines-error-codes.yml
  title: ''
  type: ErrorCatalog
  url: errors/egoist-machines-error-codes.yml
- group: design
  href: https://artifacts.apis.io/egoist-machines/errors/egoist-machines-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/egoist-machines-problem-types.yml
- group: design
  href: https://artifacts.apis.io/egoist-machines/conformance/egoist-machines-conformance.yml
  title: ''
  type: Conformance
  url: conformance/egoist-machines-conformance.yml
- group: other
  href: https://artifacts.apis.io/egoist-machines/overlays/egoist-machines-ink-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/egoist-machines-ink-overlay.yaml
- group: agent
  href: https://artifacts.apis.io/egoist-machines/llms/egoist-machines-passport-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/egoist-machines-passport-llms.txt
- group: agent
  href: https://artifacts.apis.io/egoist-machines/llms/egoist-machines-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/egoist-machines-llms.txt
- group: build
  href: https://artifacts.apis.io/egoist-machines/mcp/egoist-machines-tool-crosswalk.yml
  title: ''
  type: ToolCrosswalk
  url: mcp/egoist-machines-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/egoist-machines/mcp/egoist-machines-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/egoist-machines-mcp.yml
- group: agent
  href: https://artifacts.apis.io/egoist-machines/well-known/egoist-machines-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/egoist-machines-well-known.yml
- group: other
  href: https://artifacts.apis.io/egoist-machines/hosts/egoist-machines-hosts.yml
  title: ''
  type: Hosts
  url: hosts/egoist-machines-hosts.yml
- group: build
  href: https://artifacts.apis.io/egoist-machines/integrations/egoist-machines-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/egoist-machines-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/egoist-machines/vendors/egoist-machines-vendors.yml
  title: ''
  type: Vendors
  url: vendors/egoist-machines-vendors.yml
- group: build
  href: https://artifacts.apis.io/egoist-machines/packages/egoist-machines-packages.yml
  title: ''
  type: SDKs
  url: packages/egoist-machines-packages.yml
- group: build
  href: https://artifacts.apis.io/egoist-machines/packages/egoist-machines-packages.yml
  title: ''
  type: Packages
  url: packages/egoist-machines-packages.yml
- group: start
  title: ''
  type: GettingStarted
  url: https://ink.ego.ist/docs/integrations
- group: auth
  href: https://artifacts.apis.io/egoist-machines/authentication/egoist-machines-authentication.yml
  title: ''
  type: Authentication
  url: authentication/egoist-machines-authentication.yml
- group: auth
  href: https://artifacts.apis.io/egoist-machines/security/egoist-machines-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/egoist-machines-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://ego.ist/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://ego.ist/developer
- group: docs
  title: ''
  type: Documentation
  url: https://ink.ego.ist/docs
- group: docs
  title: ''
  type: Documentation
  url: https://ego.ist/docs
- group: docs
  title: ''
  type: APIReference
  url: https://ink.ego.ist/docs/api
- group: commercial
  title: ''
  type: Pricing
  url: https://ink.ego.ist/plans
- group: operate
  title: ''
  type: Support
  url: https://ink.ego.ist/support
- group: company
  title: ''
  type: Blog
  url: https://ego.ist/notes
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/Egoist-Machines
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/egoistmachines/
- group: start
  title: ''
  type: Login
  url: https://ink.ego.ist/signin
- group: commercial
  title: ''
  type: TermsOfService
  url: https://ego.ist/terms-of-use
- group: commercial
  title: ''
  type: TermsOfService
  url: https://ink.ego.ist/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://ego.ist/privacy-policy
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://ink.ego.ist/privacy
created: '2026-12-15'
description: Egoist Machines, Inc. (Egoist) is a Y Combinator-backed company building personal AI products. Egoist AI Passport is a personal context layer that carries a user's preferences, history and identity across the AI apps they use, with a developer program for apps that want to read that context. Ink by Egoist is an AI writing and rewriting tool that humanizes AI drafts while checking facts and preserving meaning, and it is exposed to developers and agents through a documented REST API (with an OpenAPI description), a remote MCP server with Ink OAuth, and an agent signup handoff.
image: https://ego.ist/homepage/media/egoist-social.png
json_schemas:
- name: AcademicCreateRequest
  property_count: 6
  slug: egoist-machines-academic-create-request
- name: AcademicDocument
  property_count: 21
  slug: egoist-machines-academic-document
- name: EventPollRequest
  property_count: 3
  slug: egoist-machines-event-poll-request
- name: Job
  property_count: 16
  slug: egoist-machines-job
- name: LinkTicketRequest
  property_count: 4
  slug: egoist-machines-link-ticket-request
- name: PartnerActivitySamplesResponse
  property_count: 7
  slug: egoist-machines-partner-activity-samples-response
- name: PartnerMetadata
  property_count: 5
  slug: egoist-machines-partner-metadata
- name: ProvisionRequest
  property_count: 4
  slug: egoist-machines-provision-request
- name: RewriteJob
  property_count: 16
  slug: egoist-machines-rewrite-job
- name: RewriteRequest
  property_count: 7
  slug: egoist-machines-rewrite-request
- name: StructuredRecallRequest
  property_count: 5
  slug: egoist-machines-structured-recall-request
- name: WriteJob
  property_count: 16
  slug: egoist-machines-write-job
jsonld:
- class_count: 60
  name: Egoist Machines Context
  property_count: 162
  slug: egoist-machines-context
layout: provider
mcp_servers:
- description: Remote MCP server at ink.ego.ist over streamable HTTP requiring OAuth; 8 tools listed.
  name: Ink by Egoist MCP server
  slug: ink
modified: '2026-12-15'
name: Egoist Machines
nav: Providers
network: true
overview: 'Egoist Machines publishes 2 API contracts, indexed on the [APIs.io](https://apis.io/) network as 6 APIs, including Academic API, Agent API, Models API, and 3 more. Tagged areas include Company, Artificial Intelligence, AI Writing, Personal-Context, and MCP.


  The Egoist Machines catalog on APIs.io includes 1 event-driven AsyncAPI specification, 1 JSON-LD context, and 1 Spectral governance ruleset.


  Egoist Machines'' developer surface includes changelog, getting-started guide, authentication, documentation, API reference, pricing, support, and 41 more developer resources.'
plans:
- name: Egoist Machines Plans Pricing
  plan_count: 4
  slug: egoist-machines-plans-pricing
random_paper: 16
rate_limits:
- limit_count: 15
  name: Egoist Machines Passport Partner Rate Limits
  slug: egoist-machines-passport-partner-rate-limits
- limit_count: 5
  name: Egoist Machines Rate Limits
  slug: egoist-machines-rate-limits
rules:
- authorship: generated
  effective_rule_count: 92
  extends:
  - spectral:oas
  name: Egoist Machines API Rules
  rule_count: 51
  severity_counts:
    error: 38
    hint: 0
    info: 2
    warn: 11
  slug: egoist-machines-rules
scopes:
- name: Egoist Machines Scopes
  scope_count: 5
  slug: egoist-machines-scopes
  summary_line: 5 scopes
score:
  band: exemplar
  composite: 68.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.88
      facet: regulatory
      mean: 15.1
      score: 27.6
      weight: 0.15
    - against: peer mean
      contribution: 3.18
      facet: upsert
      mean: 7.06
      score: 38.9
      weight: 0.1
    base: 63.56
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 68.62
  coverage:
    artifact_dirs: 30
    catalog_earned: 86.8
    catalog_earned_first_party: 24.0
    catalog_gap: 28.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 13.9
  facets:
    access_clarity: 61.7
    contract_governance: 35.6
    contract_quality: 74.0
    developer_ergonomics: 64.5
    discoverability: 75.0
    operational_transparency: 61.9
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 54.7
  provenance:
    agentic_access: derived
    conformance: first-party
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 83.3
      total: 6
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 27.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: rising
  upsert:
    applies: true
    score: 38.9
security:
- kind: authentication
  name: Egoist Machines Authentication
  slug: egoist-machines-authentication
  summary_line: http/oauth2/openIdConnect · 5 schemes
- kind: domain-security
  name: Egoist Machines Domain Security
  slug: egoist-machines-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 6
skills:
- name: ai-passport
  slug: ai-passport
- name: inbox
  slug: inbox
- name: ink-feedback
  slug: ink-feedback
- name: ink
  slug: ink
- name: send
  slug: send
- name: setup
  slug: setup
slug: egoist-machines
tags:
- Company
- Artificial Intelligence
- AI Writing
- Personal-Context
- MCP
- Identity
- Y Combinator
website: https://ego.ist/
---
