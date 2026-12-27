---
access_model:
  confidence: medium
  gated: none
  gated_source:
  - onboarding
  label: Free · Self-serve signup
  onboarding: self-serve
  pricing: free
  public: false
  source:
  - plans
  - authentication
  - security
  trial: false
  try_now: true
agent_readiness:
  band: agent-native
  dimensions:
    agent_card: false
    agent_skills: partial
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: signal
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
    rate_limit_signal: verified
    ratelimit_headers_declared: full
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 60.6
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 1
  human_in_the_loop: 0
  name: JustAutomate Agentic Access
  operation_count: 10
  slug: justautomate-ai-agentic-access
  summary_line: 10 operations · 1 acting
api_count: 1
apis:
- baseURL: https://justautomate.ai
  baseurl_source: declared
  description: Agent identity and batch reads.
  name: JustAutomate Agents API
  slug: justautomate-ai-agents-api
- baseURL: https://justautomate.ai
  baseurl_source: declared
  description: How a person can reach JustAutomate.
  name: JustAutomate Contact API
  slug: justautomate-ai-contact-api
- baseURL: https://justautomate.ai
  baseurl_source: declared
  description: Search and read public pages.
  name: JustAutomate Content API
  slug: justautomate-ai-content-api
- baseURL: https://justautomate.ai
  baseurl_source: declared
  description: API description and status.
  name: JustAutomate Meta API
  slug: justautomate-ai-meta-api
- baseURL: https://justautomate.ai
  baseurl_source: declared
  description: 'Process workshop: the paid first step, with public prices per market.'
  name: JustAutomate Offer API
  slug: justautomate-ai-offer-api
artifact_total: 20
common:
- group: agent
  href: https://artifacts.apis.io/justautomate-ai/agentic-access/justautomate-ai-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/justautomate-ai-agentic-access.yml
- group: commercial
  href: https://artifacts.apis.io/justautomate-ai/plans/justautomate-ai-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/justautomate-ai-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/justautomate-ai/rules/justautomate-ai-rules.yml
  title: ''
  type: Spectral
  url: rules/justautomate-ai-rules.yml
- group: design
  href: https://artifacts.apis.io/justautomate-ai/json-ld/justautomate-ai-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/justautomate-ai-context.jsonld
- group: design
  href: https://artifacts.apis.io/justautomate-ai/vocabulary/justautomate-ai-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/justautomate-ai-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/justautomate-ai/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/justautomate-ai/data-model/justautomate-ai-data-model.yml
  title: ''
  type: DataModel
  url: data-model/justautomate-ai-data-model.yml
- group: design
  href: https://artifacts.apis.io/justautomate-ai/conventions/justautomate-ai-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/justautomate-ai-conventions.yml
- group: design
  href: https://artifacts.apis.io/justautomate-ai/conventions/justautomate-ai-conventions.yml
  title: ''
  type: Conventions
  url: conventions/justautomate-ai-conventions.yml
- group: design
  href: https://artifacts.apis.io/justautomate-ai/errors/justautomate-ai-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/justautomate-ai-problem-types.yml
- group: design
  href: https://artifacts.apis.io/justautomate-ai/conformance/justautomate-ai-conformance.yml
  title: ''
  type: Conformance
  url: conformance/justautomate-ai-conformance.yml
- group: agent
  href: https://artifacts.apis.io/justautomate-ai/llms/justautomate-ai-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/justautomate-ai-llms.txt
- group: build
  href: https://artifacts.apis.io/justautomate-ai/mcp/justautomate-ai-tool-crosswalk.yml
  title: ''
  type: ToolCrosswalk
  url: mcp/justautomate-ai-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/justautomate-ai/mcp/justautomate-ai-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/justautomate-ai-mcp.yml
- group: agent
  href: https://artifacts.apis.io/justautomate-ai/well-known/justautomate-ai-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/justautomate-ai-well-known.yml
- group: other
  href: https://artifacts.apis.io/justautomate-ai/hosts/justautomate-ai-hosts.yml
  title: ''
  type: Hosts
  url: hosts/justautomate-ai-hosts.yml
- group: other
  href: https://artifacts.apis.io/justautomate-ai/vendors/justautomate-ai-vendors.yml
  title: ''
  type: Vendors
  url: vendors/justautomate-ai-vendors.yml
- group: docs
  title: ''
  type: Documentation
  url: https://justautomate.ai/en/guides/
- group: company
  title: ''
  type: Blog
  url: https://justautomate.ai/blog/
- group: docs
  title: ''
  type: APIReference
  url: https://justautomate.ai/llms.txt
- group: auth
  href: https://artifacts.apis.io/justautomate-ai/scopes/justautomate-ai-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/justautomate-ai-scopes.yml
- group: auth
  href: https://artifacts.apis.io/justautomate-ai/authentication/justautomate-ai-authentication.yml
  title: ''
  type: Authentication
  url: authentication/justautomate-ai-authentication.yml
- group: auth
  href: https://artifacts.apis.io/justautomate-ai/security/justautomate-ai-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/justautomate-ai-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://justautomate.ai/
- group: agent
  title: Agent Skills Index
  type: AgentSkills
  url: https://justautomate.ai/.well-known/agent-skills/index.json
created: '2026-11-13'
description: JustAutomate builds AI agents and process automation tools for B2B companies, helping teams reduce repetitive tasks and accelerate decision‑making. Their platform connects systems like CRM, ERP, and productivity tools into a unified AI‑driven workflow, delivering up to 80% time savings on manual processes. The team combines deep operational experience with AI expertise to create tailored automation solutions for manufacturing, agencies, and other enterprises.
image: https://justautomate.ai/assets/og-image.png
json_schemas:
- name: AgentIdentity
  property_count: 5
  slug: justautomate-ai-agent-identity
- name: ApiRoot
  property_count: 9
  slug: justautomate-ai-api-root
- name: BatchRequest
  property_count: 1
  slug: justautomate-ai-batch-request
- name: ContactOptions
  property_count: 7
  slug: justautomate-ai-contact-options
- name: PageContent
  property_count: 4
  slug: justautomate-ai-page-content
- name: PageList
  property_count: 4
  slug: justautomate-ai-page-list
jsonld:
- class_count: 13
  name: Justautomate Ai Context
  property_count: 53
  slug: justautomate-ai-context
layout: provider
mcp_servers:
- description: Remote MCP server at justautomate.ai.
  name: JustAutomate MCP Server
  slug: justautomate-ai-mcp-yml
modified: '2026-11-13'
name: JustAutomate
nav: Providers
network: true
overview: 'JustAutomate publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 5 APIs, including Agents API, Contact API, Content API, and 2 more. Tagged areas include Artificial Intelligence, Automation, B2B, Process Optimization, and Software-as-a-Service.


  The JustAutomate catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  JustAutomate''s developer surface includes documentation, engineering blog, API reference, authentication, and 21 more developer resources.'
plans:
- name: JustAutomate Plans Pricing
  plan_count: 2
  slug: justautomate-ai-plans-pricing
random_paper: 5
rules:
- authorship: generated
  effective_rule_count: 111
  extends:
  - spectral:oas
  name: JustAutomate API Rules
  rule_count: 70
  severity_counts:
    error: 68
    hint: 0
    info: 1
    warn: 1
  slug: justautomate-ai-rules
scopes:
- name: JustAutomate Scopes
  scope_count: 1
  slug: justautomate-ai-scopes
  summary_line: 1 scope · authorizationCode
score:
  band: developing
  composite: 40.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.91
      facet: regulatory
      mean: 15.1
      score: 21.2
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 40.14
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 40.35
  coverage:
    artifact_dirs: 25
    catalog_earned: 70.8
    catalog_earned_first_party: 8.0
    catalog_gap: 44.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 17.0
    contract_governance: 22.0
    contract_quality: 73.2
    developer_ergonomics: 36.5
    discoverability: 85.0
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 40.3
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 5
    mcp: first-party
    skills: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 21.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/justautomate-ai/justautomate-ai-2026-12-08T222211.png
security:
- kind: authentication
  name: JustAutomate Authentication
  slug: justautomate-ai-authentication
  summary_line: oauth2 · 1 scheme
- kind: domain-security
  name: JustAutomate Domain Security
  slug: justautomate-ai-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
skill_count: 1
skills:
- name: search-site
  slug: justautomate-ai-search_site
  url: https://artifacts.apis.io/justautomate-ai/skills/justautomate-ai-search_site.md
slug: justautomate-ai
tags:
- Artificial Intelligence
- Automation
- B2B
- Process Optimization
- Software-as-a-Service
- Company
website: https://justautomate.ai/
---
