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
  - scopes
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
    agentic_access: false
    agentic_commerce: false
    auth_clarity: served
    cli: full
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: false
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: listed
    mcp_server: documented
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: na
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
    well_known_catalog: false
  schema_version: '0.2'
  score: 40.7
  scored_at: '2026-12-26'
api_count: 2
apis:
- baseURL: https://api.crismo.io
  baseurl_source: declared
  description: 'Workspace-scoped HTTP API for crismo process models: list, read, create, patch and delete BPMN diagrams; manage process links, value chains and segments, dictionaries and entries, custom attributes, s'
  name: crismo REST API
  slug: crismo-rest-api
- description: Model Context Protocol server exposing crismo process models, value chains, dictionaries, attributes, share links and milestones as annotated tools. Offered as a hosted remote connector at https://mcp
  name: crismo MCP Server
  slug: crismo-mcp-server
artifact_total: 20
common:
- group: operate
  href: https://artifacts.apis.io/crismo-io/rate-limits/crismo-io-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/crismo-io-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/crismo-io/plans/crismo-io-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/crismo-io-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/crismo-io/rules/crismo-io-rules.yml
  title: ''
  type: Spectral
  url: rules/crismo-io-rules.yml
- group: design
  href: https://artifacts.apis.io/crismo-io/json-ld/crismo-io-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/crismo-io-context.jsonld
- group: design
  href: https://artifacts.apis.io/crismo-io/vocabulary/crismo-io-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/crismo-io-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/crismo-io/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/crismo-io/data-model/crismo-io-data-model.yml
  title: ''
  type: DataModel
  url: data-model/crismo-io-data-model.yml
- group: build
  href: https://artifacts.apis.io/crismo-io/cli/crismo-io-cli.yml
  title: ''
  type: CLI
  url: cli/crismo-io-cli.yml
- group: operate
  href: https://artifacts.apis.io/crismo-io/changelog/crismo-io-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/crismo-io-changelog.yml
- group: design
  href: https://artifacts.apis.io/crismo-io/conventions/crismo-io-conventions.yml
  title: ''
  type: Conventions
  url: conventions/crismo-io-conventions.yml
- group: auth
  title: ''
  type: Compliance
  url: https://www.crismo.io/trust
- group: auth
  href: https://artifacts.apis.io/crismo-io/authentication/crismo-io-authentication.yml
  title: ''
  type: Authentication
  url: authentication/crismo-io-authentication.yml
- group: auth
  href: https://artifacts.apis.io/crismo-io/scopes/crismo-io-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/crismo-io-scopes.yml
- group: operate
  href: https://artifacts.apis.io/crismo-io/lifecycle/crismo-io-lifecycle.yml
  title: ''
  type: Deprecation
  url: lifecycle/crismo-io-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/crismo-io/lifecycle/crismo-io-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/crismo-io-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/crismo-io/conformance/crismo-io-conformance.yml
  title: ''
  type: Conformance
  url: conformance/crismo-io-conformance.yml
- group: agent
  href: https://artifacts.apis.io/crismo-io/llms/crismo-io-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/crismo-io-llms.txt
- group: build
  href: https://artifacts.apis.io/crismo-io/mcp/crismo-io-tool-crosswalk.yml
  title: ''
  type: X-ToolCrosswalk
  url: mcp/crismo-io-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/crismo-io/mcp/crismo-io-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/crismo-io-mcp.yml
- group: agent
  href: https://artifacts.apis.io/crismo-io/well-known/crismo-io-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/crismo-io-well-known.yml
- group: other
  href: https://artifacts.apis.io/crismo-io/hosts/crismo-io-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/crismo-io-hosts.yml
- group: build
  href: https://artifacts.apis.io/crismo-io/integrations/crismo-io-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/crismo-io-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/crismo-io/vendors/crismo-io-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/crismo-io-vendors.yml
- group: build
  href: https://artifacts.apis.io/crismo-io/packages/crismo-io-packages.yml
  title: ''
  type: SDKs
  url: packages/crismo-io-packages.yml
- group: build
  href: https://artifacts.apis.io/crismo-io/packages/crismo-io-packages.yml
  title: ''
  type: Packages
  url: packages/crismo-io-packages.yml
- group: auth
  title: ''
  type: Security
  url: https://www.crismo.io/security
- group: start
  title: ''
  type: DeveloperPortal
  url: https://api.crismo.io</code
- group: auth
  href: https://artifacts.apis.io/crismo-io/security/crismo-io-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/crismo-io-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/crismo-io/security/crismo-io-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/crismo-io-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://crismo.io/
- group: docs
  title: ''
  type: Documentation
  url: https://www.crismo.io/docs
- group: docs
  title: ''
  type: APIReference
  url: https://www.crismo.io/docs/api
- group: start
  title: ''
  type: GettingStarted
  url: https://www.crismo.io/docs/getting-started
- group: company
  title: ''
  type: Blog
  url: https://www.crismo.io/blog
- group: operate
  title: ''
  type: ChangeLog
  url: https://www.crismo.io/changelog
- group: commercial
  title: ''
  type: Pricing
  url: https://www.crismo.io/pricing
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.crismo.io/privacy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.crismo.io/terms
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/crismo-io
- group: start
  title: ''
  type: SignUp
  url: https://app.crismo.io/start-trial
- group: start
  title: ''
  type: Login
  url: https://app.crismo.io/sign-in
- group: operate
  title: ''
  type: Support
  url: https://www.crismo.io/contact
- group: other
  title: ''
  type: DataResidency
  url: https://www.crismo.io/security
- group: other
  title: ''
  type: Subprocessors
  url: https://www.crismo.io/trust/dpa
- group: other
  title: ''
  type: DataSubjectRequest
  url: https://www.crismo.io/privacy
created: '2026-12-24'
description: 'crismo (Crismo GmbH, Berlin) is an EU-hosted BPMN 2.0 process modelling and agentic process mining platform: teams map processes, score tasks for AI potential, design innovation paths and observe how changed processes perform on live CRM and ERP data. It offers a workspace-scoped REST API at api.crismo.io for diagrams, value chains, dictionaries, attributes, share links and milestones, a crismo CLI wrapping that API, and an MCP server available both as a hosted OAuth connector at mcp.crismo.io and as the @crismo-io/mcp npm package.'
image: https://www.crismo.io/og-home.png
json_schemas:
- name: GetDiagramsResponse
  property_count: 2
  slug: crismo-io-get-diagrams-response
- name: PostAttributesRequest
  property_count: 4
  slug: crismo-io-post-attributes-request
- name: PostDiagramsIdElementsElementidAttributesRequest
  property_count: 3
  slug: crismo-io-post-diagrams-id-elements-elementid-attributes-request
- name: PostDiagramsIdShareRequest
  property_count: 6
  slug: crismo-io-post-diagrams-id-share-request
- name: PostValueChainsIdSegmentsRequest
  property_count: 4
  slug: crismo-io-post-value-chains-id-segments-request
- name: PostValueChainsRequest
  property_count: 4
  slug: crismo-io-post-value-chains-request
jsonld:
- class_count: 17
  name: Crismo Io Context
  property_count: 33
  slug: crismo-io-context
layout: provider
mcp_servers:
- description: Remote MCP server at mcp.crismo.io requiring OAuth; 55 tools listed.
  name: crismo MCP server
  slug: crismo-mcp-server
modified: '2026-12-24'
name: crismo
nav: Providers
network: true
overview: 'crismo is listed with 2 APIs on the [APIs.io](https://apis.io/) network, including REST API, and 1 more. Tagged areas include Company, BPMN, Process Modeling, Process Mining, and MCP.


  The crismo catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  crismo''s developer surface includes CLI, changelog, authentication, documentation, API reference, getting-started guide, engineering blog, and 38 more developer resources.'
plans:
- name: crismo Plans Pricing
  plan_count: 5
  slug: crismo-io-plans-pricing
random_paper: 34
rate_limits:
- limit_count: 1
  name: crismo Rate Limits
  slug: crismo-io-rate-limits
rules:
- authorship: generated
  effective_rule_count: 87
  extends:
  - spectral:oas
  name: crismo API Rules
  rule_count: 46
  severity_counts:
    error: 42
    hint: 0
    info: 3
    warn: 1
  slug: crismo-io-rules
scopes:
- name: crismo Scopes
  scope_count: 1
  slug: crismo-io-scopes
  summary_line: 1 scope
score:
  band: strong
  composite: 59.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 5.29
      facet: regulatory
      mean: 15.1
      score: 50.4
      weight: 0.15
    base: 54.45
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 59.74
  coverage:
    artifact_dirs: 26
    catalog_earned: 82.8
    catalog_earned_first_party: 20.0
    catalog_gap: 32.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 74.5
    contract_governance: 22.0
    contract_quality: 30.1
    developer_ergonomics: 73.8
    discoverability: 75.0
    operational_transparency: 54.8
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
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 50.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: crismo Authentication
  slug: crismo-io-authentication
  summary_line: 2 schemes
- kind: domain-security
  name: crismo Domain Security
  slug: crismo-io-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: trust-center
  name: crismo Trust Center
  slug: crismo-io-trust-center
  summary_line: GDPR
skill_count: 3
skills:
- name: crismo-io-build-value-chain
  slug: crismo-io-build-value-chain
  url: https://artifacts.apis.io/crismo-io/skills/crismo-io-build-value-chain.md
- name: crismo-io-dictionary-tagging
  slug: crismo-io-dictionary-tagging
  url: https://artifacts.apis.io/crismo-io/skills/crismo-io-dictionary-tagging.md
- name: crismo-io-safe-diagram-edit
  slug: crismo-io-safe-diagram-edit
  url: https://artifacts.apis.io/crismo-io/skills/crismo-io-safe-diagram-edit.md
slug: crismo-io
tags:
- Company
- BPMN
- Process Modeling
- Process Mining
- MCP
- AI Agents
- Business Process Management
website: https://crismo.io/
---
