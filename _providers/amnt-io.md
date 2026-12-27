---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - authentication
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
    cli: false
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: verified
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: listed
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
    rate_limit_signal: verified
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 51.0
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 3
  human_in_the_loop: 0
  name: AMNT Agentic Access
  operation_count: 6
  slug: amnt-io-agentic-access
  summary_line: 6 operations · 3 acting
api_count: 1
apis:
- baseURL: https://amnt.io
  baseurl_source: declared
  description: Your credit balance.
  name: AMNT Account API
  slug: amnt-io-account-api
- baseURL: https://amnt.io
  baseurl_source: declared
  description: Discover agents and read their input contracts.
  name: AMNT Agents API
  slug: amnt-io-agents-api
- baseURL: https://amnt.io
  baseurl_source: declared
  description: Run an agent and get the result.
  name: AMNT Runs API
  slug: amnt-io-runs-api
- baseURL: https://amnt.io
  baseurl_source: declared
  description: 'AMNT 1.1 SVG: prompt or picture to a clean, editable SVG.'
  name: AMNT SVG API
  slug: amnt-io-svg-api
artifact_total: 25
common:
- group: other
  href: https://artifacts.apis.io/amnt-io/capabilities/amnt-io-capability-edges.yml
  title: AMNT Business Capability Map
  type: CapabilityMap
  url: capabilities/amnt-io-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/amnt-io/agentic-access/amnt-io-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/amnt-io-agentic-access.yml
- group: design
  href: https://artifacts.apis.io/amnt-io/rules/amnt-io-rules.yml
  title: ''
  type: Spectral
  url: rules/amnt-io-rules.yml
- group: design
  href: https://artifacts.apis.io/amnt-io/json-ld/amnt-io-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/amnt-io-context.jsonld
- group: design
  href: https://artifacts.apis.io/amnt-io/vocabulary/amnt-io-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/amnt-io-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/amnt-io/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/amnt-io/data-model/amnt-io-data-model.yml
  title: ''
  type: DataModel
  url: data-model/amnt-io-data-model.yml
- group: auth
  href: https://artifacts.apis.io/amnt-io/authentication/amnt-io-authentication.yml
  title: ''
  type: Authentication
  url: authentication/amnt-io-authentication.yml
- group: design
  href: https://artifacts.apis.io/amnt-io/errors/amnt-io-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/amnt-io-problem-types.yml
- group: design
  href: https://artifacts.apis.io/amnt-io/conformance/amnt-io-conformance.yml
  title: ''
  type: Conformance
  url: conformance/amnt-io-conformance.yml
- group: agent
  href: https://artifacts.apis.io/amnt-io/llms/amnt-io-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/amnt-io-llms.txt
- group: agent
  href: https://artifacts.apis.io/amnt-io/mcp/amnt-io-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/amnt-io-mcp.yml
- group: agent
  href: https://artifacts.apis.io/amnt-io/well-known/amnt-io-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/amnt-io-well-known.yml
- group: other
  href: https://artifacts.apis.io/amnt-io/hosts/amnt-io-hosts.yml
  title: ''
  type: Hosts
  url: hosts/amnt-io-hosts.yml
- group: other
  href: https://artifacts.apis.io/amnt-io/vendors/amnt-io-vendors.yml
  title: ''
  type: Vendors
  url: vendors/amnt-io-vendors.yml
- group: start
  title: ''
  type: DeveloperPortal
  url: https://amnt.io/use-cases/developers
- group: docs
  title: ''
  type: APIReference
  url: https://docs.amnt.io/llms-full.txt
- group: auth
  href: https://artifacts.apis.io/amnt-io/security/amnt-io-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/amnt-io-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://amnt.io/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.amnt.io/docs
- group: company
  title: ''
  type: Blog
  url: https://amnt.io/blog
- group: operate
  title: ''
  type: Support
  url: https://amnt.io/support
- group: commercial
  title: ''
  type: Pricing
  url: https://amnt.io/pricing
- group: commercial
  title: ''
  type: TermsOfService
  url: https://amnt.io/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://amnt.io/privacy
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.amnt.io/docs/quickstart
- group: commercial
  href: https://artifacts.apis.io/amnt-io/terms/amnt-io-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/amnt-io-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/amnt-io/privacy/amnt-io-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/amnt-io-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/amnt-io/eligibility/amnt-io-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/amnt-io-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/amnt-io/ai-preferences/amnt-io-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/amnt-io-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/amnt-io/data-license/amnt-io-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/amnt-io-data-license.yml
created: '2026-11-01'
description: AMNT is a software company that builds AI tools for creators, developers, and AI agents. Their platform offers SVG art generation, studio headshots, NFT collections, a free UI kit for Next.js, and paid AI agents. Users can create, publish, and monetize AI agents, with integrated payment rails and marketplace features.
image: https://amnt.io/icon-512.png
json_schemas:
- name: AgentDetail
  property_count: 8
  slug: amnt-io-agent-detail
- name: AgentList
  property_count: 4
  slug: amnt-io-agent-list
- name: Balance
  property_count: 2
  slug: amnt-io-balance
- name: RunRequest
  property_count: 2
  slug: amnt-io-run-request
- name: RunResponse
  property_count: 6
  slug: amnt-io-run-response
- name: SvgGenerateRequest
  property_count: 13
  slug: amnt-io-svg-generate-request
- name: SvgResponse
  property_count: 17
  slug: amnt-io-svg-response
jsonld:
- class_count: 11
  name: Amnt Io Context
  property_count: 57
  slug: amnt-io-context
layout: provider
mcp_servers:
- description: Remote MCP server at amnt.io.
  name: AMNT MCP Server
  slug: amnt-io-mcp-yml
modified: '2026-11-01'
name: AMNT
nav: Providers
network: true
overview: 'AMNT publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 4 APIs, including Account API, Agents API, Runs API, and 1 more. Tagged areas include Artificial Intelligence, Tools, Creators, Developers, and Agents.


  The AMNT catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  AMNT''s developer surface includes authentication, API reference, documentation, engineering blog, support, pricing, getting-started guide, and 24 more developer resources.'
plans:
- name: AMNT Plans Pricing
  plan_count: 0
  slug: amnt-io-plans-pricing
random_paper: 13
rate_limits:
- limit_count: 0
  name: AMNT Rate Limits
  slug: amnt-io-rate-limits
rules:
- authorship: generated
  effective_rule_count: 58
  extends:
  - spectral:oas
  name: AMNT API Rules
  rule_count: 17
  severity_counts:
    error: 15
    hint: 0
    info: 1
    warn: 1
  slug: amnt-io-rules
score:
  band: developing
  composite: 47.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.34
      facet: regulatory
      mean: 15.1
      score: 17.4
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 48.02
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 47.65
  coverage:
    artifact_dirs: 41
    catalog_earned: 62.8
    catalog_earned_first_party: 0.0
    catalog_gap: 52.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 40.4
    contract_governance: 22.0
    contract_quality: 75.1
    developer_ergonomics: 55.1
    discoverability: 75.0
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 47.7
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 4
    mcp: first-party
    skills: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 17.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/amnt-io/amnt-io-2026-12-08T192136.png
security:
- kind: authentication
  name: AMNT Authentication
  slug: amnt-io-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: AMNT Domain Security
  slug: amnt-io-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 6
skills:
- name: get-agent
  slug: amnt-io-get-agent
  url: https://artifacts.apis.io/amnt-io/skills/amnt-io-get-agent.md
- name: get-balance
  slug: amnt-io-get-balance
  url: https://artifacts.apis.io/amnt-io/skills/amnt-io-get-balance.md
- name: list-agents
  slug: amnt-io-list-agents
  url: https://artifacts.apis.io/amnt-io/skills/amnt-io-list-agents.md
- name: run-agent
  slug: amnt-io-run-agent
  url: https://artifacts.apis.io/amnt-io/skills/amnt-io-run-agent.md
- name: svg-generate
  slug: amnt-io-svg-generate
  url: https://artifacts.apis.io/amnt-io/skills/amnt-io-svg-generate.md
- name: svg-vectorize
  slug: amnt-io-svg-vectorize
  url: https://artifacts.apis.io/amnt-io/skills/amnt-io-svg-vectorize.md
slug: amnt-io
tags:
- Artificial Intelligence
- Tools
- Creators
- Developers
- Agents
website: https://amnt.io/
---
