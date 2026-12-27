---
access_model:
  confidence: medium
  label: Enterprise
  onboarding: unknown
  pricing: enterprise
  public: false
  source:
  - authentication
  - scopes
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
    mcp_registry_listing: na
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
    unattended_agent_grants: served
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 55.8
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 1
  human_in_the_loop: 0
  name: Penelope Health Agentic Access
  operation_count: 11
  slug: penelope-health-agentic-access
  summary_line: 11 operations · 1 acting
api_count: 1
apis:
- description: Hosted remote MCP server (Streamable HTTP) that lets Claude, ChatGPT, Cursor or your own agent search payer policies, read coverage criteria and quote policy sections. Every tool is read-only; assista
  name: Penelope Health MCP Server
  slug: penelope-health-mcp-server
- baseURL: https://api.penelope.health
  baseurl_source: declared
  description: The Health checks API from Penelope Health, for health checks.
  name: Penelope Health Health checks API
  slug: penelope-health-health-checks-api
- baseURL: https://api.penelope.health
  baseurl_source: declared
  description: The Insurance plans API from Penelope Health, for insurance plans.
  name: Penelope Health Insurance plans API
  slug: penelope-health-insurance-plans-api
- baseURL: https://api.penelope.health
  baseurl_source: declared
  description: The Policies API from Penelope Health, for policies.
  name: Penelope Health Policies API
  slug: penelope-health-policies-api
artifact_total: 23
common:
- group: auth
  href: https://artifacts.apis.io/penelope-health/scopes/penelope-health-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/penelope-health-scopes.yml
- group: build
  href: https://artifacts.apis.io/penelope-health/integrations/penelope-health-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/penelope-health-integration-edges.yml
- group: agent
  href: https://artifacts.apis.io/penelope-health/agentic-access/penelope-health-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/penelope-health-agentic-access.yml
- group: operate
  href: https://artifacts.apis.io/penelope-health/rate-limits/penelope-health-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/penelope-health-rate-limits.yml
- group: design
  href: https://artifacts.apis.io/penelope-health/rules/penelope-health-rules.yml
  title: ''
  type: Spectral
  url: rules/penelope-health-rules.yml
- group: design
  href: https://artifacts.apis.io/penelope-health/json-ld/penelope-health-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/penelope-health-context.jsonld
- group: design
  href: https://artifacts.apis.io/penelope-health/vocabulary/penelope-health-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/penelope-health-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/penelope-health/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/penelope-health/data-model/penelope-health-data-model.yml
  title: ''
  type: DataModel
  url: data-model/penelope-health-data-model.yml
- group: design
  href: https://artifacts.apis.io/penelope-health/conventions/penelope-health-conventions.yml
  title: ''
  type: Conventions
  url: conventions/penelope-health-conventions.yml
- group: start
  href: https://artifacts.apis.io/penelope-health/sandbox/penelope-health-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/penelope-health-sandbox.yml
- group: auth
  title: ''
  type: Compliance
  url: https://trust.penelope.health/
- group: auth
  href: https://artifacts.apis.io/penelope-health/security/penelope-health-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/penelope-health-trust-center.yml
- group: design
  href: https://artifacts.apis.io/penelope-health/lifecycle/penelope-health-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/penelope-health-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/penelope-health/errors/penelope-health-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/penelope-health-problem-types.yml
- group: design
  href: https://artifacts.apis.io/penelope-health/conformance/penelope-health-conformance.yml
  title: ''
  type: Conformance
  url: conformance/penelope-health-conformance.yml
- group: agent
  href: https://artifacts.apis.io/penelope-health/llms/penelope-health-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/penelope-health-llms.txt
- group: other
  href: https://artifacts.apis.io/penelope-health/a2a/penelope-health-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/penelope-health-a2a.yml
- group: build
  href: https://artifacts.apis.io/penelope-health/mcp/penelope-health-tool-crosswalk.yml
  title: ''
  type: X-ToolCrosswalk
  url: mcp/penelope-health-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/penelope-health/mcp/penelope-health-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/penelope-health-mcp.yml
- group: agent
  href: https://artifacts.apis.io/penelope-health/well-known/penelope-health-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/penelope-health-well-known.yml
- group: other
  href: https://artifacts.apis.io/penelope-health/hosts/penelope-health-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/penelope-health-hosts.yml
- group: other
  href: https://artifacts.apis.io/penelope-health/vendors/penelope-health-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/penelope-health-vendors.yml
- group: auth
  href: https://artifacts.apis.io/penelope-health/authentication/penelope-health-authentication.yml
  title: ''
  type: Authentication
  url: authentication/penelope-health-authentication.yml
- group: auth
  href: https://artifacts.apis.io/penelope-health/security/penelope-health-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/penelope-health-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://penelope.health
- group: docs
  title: ''
  type: Documentation
  url: https://docs.penelope.health/documentation/introduction
- group: docs
  title: ''
  type: APIReference
  url: https://docs.penelope.health/api-reference/authorization
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.penelope.health/documentation/getting_started
- group: operate
  title: ''
  type: Support
  url: https://docs.penelope.health/documentation/support_and_resources
- group: company
  title: ''
  type: Blog
  url: https://penelope.health/news
- group: start
  title: ''
  type: Login
  url: https://app.penelope.health/api-keys
- group: commercial
  title: ''
  type: TermsOfService
  url: https://penelope.health/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://penelope.health/privacy
- group: design
  title: ''
  type: AccessibilityConformance
  url: https://penelope.health/accessibility
- group: other
  title: ''
  type: DataSubjectRequest
  url: https://docs.penelope.health/documentation/support_and_resources
created: '2026-12-23'
description: 'Penelope Health runs a real-time medical coverage policy network: it collects US payer medical policies (UnitedHealthcare, Aetna, Cigna, Humana, Medicare and others) and turns them into structured, queryable data — applicability by payer, line of business and state, CPT/HCPCS/ICD code groups, and medical-necessity criteria trees. Its REST API and hosted MCP server let revenue-cycle, prior-authorization and clinical teams and their agents look up what is covered, what is not, and why. Backed by Seedcamp.'
image: https://framerusercontent.com/images/7EYMpov0t3UEsCM4gPWamhR28.png
json_schemas:
- name: CriteriaTreesRequest
  property_count: 6
  slug: penelope-health-criteria-trees-request
- name: LobResolveResponse
  property_count: 5
  slug: penelope-health-lob-resolve-response
- name: PolicyCriteriaTrees
  property_count: 3
  slug: penelope-health-policy-criteria-trees
- name: PolicyDetailResult
  property_count: 18
  slug: penelope-health-policy-detail-result
- name: PolicyFilterRequest
  property_count: 6
  slug: penelope-health-policy-filter-request
- name: ProviderGuidancePublic
  property_count: 2
  slug: penelope-health-provider-guidance-public
jsonld:
- class_count: 57
  name: Penelope Health Context
  property_count: 110
  slug: penelope-health-context
layout: provider
mcp_servers:
- description: Remote MCP server at api.penelope.health over streamable HTTP requiring OAuth; 7 tools listed.
  name: Penelope Health MCP Server
  slug: penelope
modified: '2026-12-23'
name: Penelope Health
nav: Providers
network: true
overview: 'Penelope Health publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 4 APIs, including Health checks API, Insurance plans API, Policies API, and 1 more. Tagged areas include Company, Healthcare, Health Insurance, Payer Policies, and Prior Authorization.


  The Penelope Health catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Penelope Health''s developer surface includes sandbox, authentication, documentation, API reference, getting-started guide, support, engineering blog, and 29 more developer resources.'
plans:
- name: Penelope Health Plans Pricing
  plan_count: 0
  slug: penelope-health-plans-pricing
random_paper: 11
rate_limits:
- limit_count: 4
  name: Penelope Health Rate Limits
  slug: penelope-health-rate-limits
rules:
- authorship: generated
  effective_rule_count: 99
  extends:
  - spectral:oas
  name: Penelope Health API Rules
  rule_count: 58
  severity_counts:
    error: 51
    hint: 0
    info: 5
    warn: 2
  slug: penelope-health-rules
scopes:
- name: Penelope Health Scopes
  scope_count: 4
  slug: penelope-health-scopes
  summary_line: 4 scopes
score:
  band: strong
  composite: 55.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 3.28
      facet: regulatory
      mean: 12.1
      score: 34.0
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 52.48
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 55.06
  coverage:
    artifact_dirs: 28
    catalog_earned: 74.8
    catalog_earned_first_party: 12.0
    catalog_gap: 40.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 40.4
    contract_governance: 22.0
    contract_quality: 78.0
    developer_ergonomics: 55.2
    discoverability: 75.0
    operational_transparency: 28.6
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
    matched_via: tags
    regime: Health
    regime_id: health
    score: 34.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: true
    score: 0.0
security:
- kind: authentication
  name: Penelope Health Authentication
  slug: penelope-health-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: Penelope Health Domain Security
  slug: penelope-health-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
- kind: trust-center
  name: Penelope Health Trust Center
  slug: penelope-health-trust-center
  summary_line: HIPAA
skill_count: 3
skills:
- name: penelope-health-insurance-plans-fetch
  slug: penelope-health-insurance-plans-fetch
  url: https://artifacts.apis.io/penelope-health/skills/penelope-health-insurance-plans-fetch.md
- name: penelope-health-policies-download
  slug: penelope-health-policies-download
  url: https://artifacts.apis.io/penelope-health/skills/penelope-health-policies-download.md
- name: penelope-health-prior-auth-criteria
  slug: penelope-health-prior-auth-criteria
  url: https://artifacts.apis.io/penelope-health/skills/penelope-health-prior-auth-criteria.md
slug: penelope-health
tags:
- Company
- Healthcare
- Health Insurance
- Payer Policies
- Prior Authorization
- Medical Coverage
- Revenue Cycle Management
- MCP
website: https://penelope.health
---
