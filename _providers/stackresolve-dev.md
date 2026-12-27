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
    cli: quarter
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: verified
    event_surface_described: documented
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: hosted
    mcp_server: documented
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: na
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: paginated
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
  score: 37.9
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 3
  human_in_the_loop: 0
  name: stackresolve-dev Agentic Access
  operation_count: 12
  slug: stackresolve-dev-agentic-access
  summary_line: 12 operations · 3 acting
api_count: 1
apis:
- baseURL: https://api.stackresolve.dev
  baseurl_source: declared
  description: The Account API from stackresolve-dev — 1 operation(s) for account.
  name: stackresolve-dev Account API
  phrasing_intents:
  - id: createApiKey
    intent: Create an API key for an agent
    question: How does an agent get its own API key?
  phrasing_ops: 1
  slug: stackresolve-dev-account-api
- baseURL: https://api.stackresolve.dev
  baseurl_source: declared
  description: The Audit API from stackresolve-dev — 1 operation(s) for audit.
  name: stackresolve-dev Audit API
  phrasing_intents:
  - id: audit
    intent: Audit a product for agent readiness
    question: How ready is a product for AI agents?
  phrasing_ops: 1
  slug: stackresolve-dev-audit-api
- baseURL: https://api.stackresolve.dev
  baseurl_source: declared
  conformant_ops: 1
  description: The Company API from stackresolve-dev — 1 operation(s) for company.
  name: stackresolve-dev Company API
  phrasing_intents:
  - id: getCompany
    intent: Get a company's profile
    question: How do I look up a company by its domain?
  phrasing_ops: 1
  slug: stackresolve-dev-company-api
- baseURL: https://api.stackresolve.dev
  baseurl_source: declared
  description: The Compare API from stackresolve-dev — 1 operation(s) for compare.
  name: stackresolve-dev Compare API
  phrasing_intents:
  - id: compare
    intent: Compare products side by side
    question: How do I compare two products side by side?
  phrasing_ops: 1
  slug: stackresolve-dev-compare-api
- baseURL: https://api.stackresolve.dev
  baseurl_source: declared
  description: The Competitors API from stackresolve-dev — 1 operation(s) for competitors.
  name: stackresolve-dev Competitors API
  phrasing_intents:
  - id: findCompetitors
    intent: Find competitors for a domain
    question: Who are the main competitors of a given company?
  phrasing_ops: 1
  slug: stackresolve-dev-competitors-api
- baseURL: https://api.stackresolve.dev
  baseurl_source: declared
  description: The Find Tools API from stackresolve-dev — 1 operation(s) for find tools.
  name: stackresolve-dev Find Tools API
  phrasing_intents:
  - id: findTools
    intent: Find tools for a task
    question: Which tools can help an AI agent solve a given task?
  phrasing_ops: 1
  slug: stackresolve-dev-find-tools-api
- baseURL: https://api.stackresolve.dev
  baseurl_source: declared
  conformant_ops: 0
  description: The Plans API from stackresolve-dev — 1 operation(s) for plans.
  name: stackresolve-dev Plans API
  phrasing_intents:
  - id: getPlans
    intent: Get pricing plans and rates
    question: What pricing plans and per-call rates does StackResolve offer?
  phrasing_ops: 1
  slug: stackresolve-dev-plans-api
- baseURL: https://api.stackresolve.dev
  baseurl_source: declared
  description: The Pricing API from stackresolve-dev — 1 operation(s) for pricing.
  name: stackresolve-dev Pricing API
  phrasing_intents:
  - id: getPricing
    intent: Get pricing for a domain
    question: What does StackResolve cost for a particular domain?
  phrasing_ops: 1
  slug: stackresolve-dev-pricing-api
- baseURL: https://api.stackresolve.dev
  baseurl_source: declared
  conformant_ops: 1
  description: The Profile API from stackresolve-dev — 1 operation(s) for profile.
  name: stackresolve-dev Profile API
  phrasing_intents:
  - id: getProfile
    intent: Get a developer profile
    question: How do I look up a developer's profile by slug?
  phrasing_ops: 1
  slug: stackresolve-dev-profile-api
- baseURL: https://api.stackresolve.dev
  baseurl_source: declared
  conformant_ops: 1
  description: The Registry API from stackresolve-dev — 1 operation(s) for registry.
  name: stackresolve-dev Registry API
  phrasing_intents:
  - id: listRegistry
    intent: List registry items
    question: Which registry items are in a given category?
  phrasing_ops: 1
  slug: stackresolve-dev-registry-api
- baseURL: https://api.stackresolve.dev
  baseurl_source: declared
  description: The Research API from stackresolve-dev — 1 operation(s) for research.
  name: stackresolve-dev Research API
  phrasing_intents:
  - id: research
    intent: Research a company
    question: What does StackResolve know about a company?
  phrasing_ops: 1
  slug: stackresolve-dev-research-api
- baseURL: https://api.stackresolve.dev
  baseurl_source: declared
  description: The Search API from stackresolve-dev — 1 operation(s) for search.
  name: stackresolve-dev Search API
  phrasing_intents:
  - id: search
    intent: Search tools and libraries
    question: What tools and libraries match my requirements?
  phrasing_ops: 1
  slug: stackresolve-dev-search-api
artifact_total: 32
common:
- group: other
  href: https://artifacts.apis.io/stackresolve-dev/capabilities/stackresolve-dev-capability-edges.yml
  title: stackresolve-dev Business Capability Map
  type: CapabilityMap
  url: capabilities/stackresolve-dev-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/stackresolve-dev/agentic-access/stackresolve-dev-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/stackresolve-dev-agentic-access.yml
- group: operate
  href: https://artifacts.apis.io/stackresolve-dev/rate-limits/stackresolve-dev-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/stackresolve-dev-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/stackresolve-dev/plans/stackresolve-dev-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/stackresolve-dev-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/stackresolve-dev/rules/stackresolve-dev-rules.yml
  title: ''
  type: Spectral
  url: rules/stackresolve-dev-rules.yml
- group: design
  href: https://artifacts.apis.io/stackresolve-dev/json-ld/stackresolve-dev-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/stackresolve-dev-context.jsonld
- group: design
  href: https://artifacts.apis.io/stackresolve-dev/vocabulary/stackresolve-dev-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/stackresolve-dev-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/stackresolve-dev/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/stackresolve-dev/data-model/stackresolve-dev-data-model.yml
  title: ''
  type: DataModel
  url: data-model/stackresolve-dev-data-model.yml
- group: build
  href: https://artifacts.apis.io/stackresolve-dev/cli/stackresolve-dev-cli.yml
  title: ''
  type: CLI
  url: cli/stackresolve-dev-cli.yml
- group: auth
  href: https://artifacts.apis.io/stackresolve-dev/authentication/stackresolve-dev-authentication.yml
  title: ''
  type: Authentication
  url: authentication/stackresolve-dev-authentication.yml
- group: design
  href: https://artifacts.apis.io/stackresolve-dev/errors/stackresolve-dev-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/stackresolve-dev-problem-types.yml
- group: design
  href: https://artifacts.apis.io/stackresolve-dev/conformance/stackresolve-dev-conformance.yml
  title: ''
  type: Conformance
  url: conformance/stackresolve-dev-conformance.yml
- group: agent
  href: https://artifacts.apis.io/stackresolve-dev/llms/stackresolve-dev-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/stackresolve-dev-llms.txt
- group: build
  href: https://artifacts.apis.io/stackresolve-dev/mcp/stackresolve-dev-tool-crosswalk.yml
  title: ''
  type: ToolCrosswalk
  url: mcp/stackresolve-dev-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/stackresolve-dev/mcp/stackresolve-dev-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/stackresolve-dev-mcp.yml
- group: other
  href: https://artifacts.apis.io/stackresolve-dev/hosts/stackresolve-dev-hosts.yml
  title: ''
  type: Hosts
  url: hosts/stackresolve-dev-hosts.yml
- group: other
  href: https://artifacts.apis.io/stackresolve-dev/vendors/stackresolve-dev-vendors.yml
  title: ''
  type: Vendors
  url: vendors/stackresolve-dev-vendors.yml
- group: build
  href: https://artifacts.apis.io/stackresolve-dev/packages/stackresolve-dev-packages.yml
  title: ''
  type: SDKs
  url: packages/stackresolve-dev-packages.yml
- group: build
  href: https://artifacts.apis.io/stackresolve-dev/packages/stackresolve-dev-packages.yml
  title: ''
  type: Packages
  url: packages/stackresolve-dev-packages.yml
- group: design
  title: ''
  type: Webhooks
  url: https://stackresolve.dev/categories/webhooks
- group: auth
  href: https://artifacts.apis.io/stackresolve-dev/security/stackresolve-dev-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/stackresolve-dev-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://stackresolve.dev/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://stackresolve.dev/developers
- group: docs
  title: ''
  type: Documentation
  url: https://stackresolve.dev/docs
- group: docs
  title: ''
  type: APIReference
  url: https://stackresolve.dev/docs/rest
- group: start
  title: ''
  type: GettingStarted
  url: https://stackresolve.dev/docs
- group: commercial
  title: ''
  type: Pricing
  url: https://stackresolve.dev/pricing
- group: start
  title: ''
  type: SignUp
  url: https://stackresolve.dev/signup
- group: commercial
  title: ''
  type: TermsOfService
  url: https://stackresolve.dev/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://stackresolve.dev/privacy
- group: commercial
  href: https://artifacts.apis.io/stackresolve-dev/terms/stackresolve-dev-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/stackresolve-dev-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/stackresolve-dev/privacy/stackresolve-dev-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/stackresolve-dev-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/stackresolve-dev/eligibility/stackresolve-dev-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/stackresolve-dev-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/stackresolve-dev/ai-preferences/stackresolve-dev-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/stackresolve-dev-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/stackresolve-dev/data-license/stackresolve-dev-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/stackresolve-dev-data-license.yml
created: '2026-10-31'
description: StackResolve is an independent registry that scores how ready software is for AI agents, offering a web‑intelligence API that compresses web research into structured calls. It provides a REST API and MCP endpoint for searching, auditing, comparing, and researching software tools, with free public reads and paid tiers. The platform includes a developer portal, documentation, pricing, terms, and privacy pages.
finops:
- has_sources: true
  method: derived
  name: stackresolve-dev Finops
  primary_unit: ''
  service_category: ''
  slug: stackresolve-dev-finops
  template: true
image: https://stackresolve.dev/stackresolve-icon-1024.png
json_schemas:
- name: ApiKey
  property_count: 2
  slug: stackresolve-dev-api-key
- name: AuditReport
  property_count: 5
  slug: stackresolve-dev-audit-report
- name: CompanyRecord
  property_count: 5
  slug: stackresolve-dev-company-record
- name: RegistryRow
  property_count: 4
  slug: stackresolve-dev-registry-row
jsonld:
- class_count: 6
  name: Stackresolve Dev Context
  property_count: 16
  slug: stackresolve-dev-context
layout: provider
mcp_servers:
- description: Remote MCP server at mcp.stackresolve.dev requiring an API key.
  name: stackresolve-dev MCP Server
  slug: stackresolve-dev-mcp-yml
modified: '2026-10-31'
name: stackresolve-dev
nav: Providers
network: true
overview: 'stackresolve-dev publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 12 APIs, including Account API, Audit API, Company API, and 9 more. Tagged areas include AI Agents, Software Registry, Web Intelligence, API Platform, and Developer Tools.


  The stackresolve-dev catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  stackresolve-dev''s developer surface includes CLI, authentication, documentation, API reference, getting-started guide, pricing, signup flow, and 29 more developer resources.'
plans:
- name: stackresolve-dev Plans Pricing
  plan_count: 4
  slug: stackresolve-dev-plans-pricing
random_paper: 26
rate_limits:
- limit_count: 1
  name: stackresolve-dev Rate Limits
  slug: stackresolve-dev-rate-limits
rules:
- authorship: generated
  effective_rule_count: 57
  extends:
  - spectral:oas
  name: stackresolve-dev API Rules
  rule_count: 16
  severity_counts:
    error: 12
    hint: 0
    info: 1
    warn: 3
  slug: stackresolve-dev-rules
score:
  band: strong
  composite: 57.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.54
      facet: regulatory
      mean: 15.1
      score: 18.7
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 57.47
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 57.31
  coverage:
    artifact_dirs: 41
    catalog_earned: 79.2
    catalog_earned_first_party: 20.0
    catalog_gap: 35.9
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 76.6
    contract_governance: 22.0
    contract_quality: 57.3
    developer_ergonomics: 71.4
    discoverability: 75.0
    operational_transparency: 26.2
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 57.3
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 12
    mcp: first-party
    skills: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 18.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/stackresolve-dev/stackresolve-dev-2026-11-03T143716.png
security:
- kind: authentication
  name: stackresolve-dev Authentication
  slug: stackresolve-dev-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: stackresolve-dev Domain Security
  slug: stackresolve-dev-domain-security
  summary_line: TLSv1.3 · HSTS
skill_count: 7
skills:
- name: audit
  slug: stackresolve-dev-audit
  url: https://artifacts.apis.io/stackresolve-dev/skills/stackresolve-dev-audit.md
- name: compare
  slug: stackresolve-dev-compare
  url: https://artifacts.apis.io/stackresolve-dev/skills/stackresolve-dev-compare.md
- name: find-tools
  slug: stackresolve-dev-find-tools
  url: https://artifacts.apis.io/stackresolve-dev/skills/stackresolve-dev-find-tools.md
- name: get-company
  slug: stackresolve-dev-get-company
  url: https://artifacts.apis.io/stackresolve-dev/skills/stackresolve-dev-get-company.md
- name: get-profile
  slug: stackresolve-dev-get-profile
  url: https://artifacts.apis.io/stackresolve-dev/skills/stackresolve-dev-get-profile.md
- name: list-registry
  slug: stackresolve-dev-list-registry
  url: https://artifacts.apis.io/stackresolve-dev/skills/stackresolve-dev-list-registry.md
- name: search
  slug: stackresolve-dev-search
  url: https://artifacts.apis.io/stackresolve-dev/skills/stackresolve-dev-search.md
slug: stackresolve-dev
tags:
- AI Agents
- Software Registry
- Web Intelligence
- API Platform
- Developer Tools
website: https://stackresolve.dev/
---
