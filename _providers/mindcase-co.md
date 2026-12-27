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
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: signal
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: derived
    event_surface_described: false
    idempotency: verified
    markdown_negotiation: true
    mcp_registry_listing: hosted
    mcp_server: documented
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: false
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: verified
    ratelimit_headers_declared: partial
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: na
    usage_api: true
    well_known_catalog: false
  schema_version: '0.2'
  score: 51.8
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 4
  human_in_the_loop: 0
  name: Mindcase Agentic Access
  operation_count: 26
  slug: mindcase-co-agentic-access
  summary_line: 26 operations · 4 acting
api_count: 1
apis:
- baseURL: https://api.mindcase.co
  baseurl_source: declared
  description: The Developer API API from Mindcase — 24 operation(s) for developer api.
  name: Mindcase Developer API
  slug: mindcase-co-developer-api-api
artifact_total: 14
common:
- group: other
  href: https://artifacts.apis.io/mindcase-co/capabilities/mindcase-co-capability-edges.yml
  title: Mindcase Business Capability Map
  type: CapabilityMap
  url: capabilities/mindcase-co-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/mindcase-co/agentic-access/mindcase-co-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/mindcase-co-agentic-access.yml
- group: operate
  href: https://artifacts.apis.io/mindcase-co/rate-limits/mindcase-co-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/mindcase-co-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/mindcase-co/plans/mindcase-co-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/mindcase-co-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/mindcase-co/rules/mindcase-co-rules.yml
  title: ''
  type: Spectral
  url: rules/mindcase-co-rules.yml
- group: design
  href: https://artifacts.apis.io/mindcase-co/json-ld/mindcase-co-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/mindcase-co-context.jsonld
- group: design
  href: https://artifacts.apis.io/mindcase-co/vocabulary/mindcase-co-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/mindcase-co-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/mindcase-co/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/mindcase-co/data-model/mindcase-co-data-model.yml
  title: ''
  type: DataModel
  url: data-model/mindcase-co-data-model.yml
- group: design
  href: https://artifacts.apis.io/mindcase-co/conventions/mindcase-co-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/mindcase-co-conventions.yml
- group: design
  href: https://artifacts.apis.io/mindcase-co/conventions/mindcase-co-conventions.yml
  title: ''
  type: Conventions
  url: conventions/mindcase-co-conventions.yml
- group: auth
  href: https://artifacts.apis.io/mindcase-co/authentication/mindcase-co-authentication.yml
  title: ''
  type: Authentication
  url: authentication/mindcase-co-authentication.yml
- group: design
  href: https://artifacts.apis.io/mindcase-co/errors/mindcase-co-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/mindcase-co-problem-types.yml
- group: design
  href: https://artifacts.apis.io/mindcase-co/conformance/mindcase-co-conformance.yml
  title: ''
  type: Conformance
  url: conformance/mindcase-co-conformance.yml
- group: agent
  href: https://artifacts.apis.io/mindcase-co/llms/mindcase-co-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/mindcase-co-llms.txt
- group: other
  href: https://artifacts.apis.io/mindcase-co/a2a/mindcase-co-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/mindcase-co-a2a.yml
- group: agent
  href: https://artifacts.apis.io/mindcase-co/mcp/mindcase-co-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/mindcase-co-mcp.yml
- group: agent
  href: https://artifacts.apis.io/mindcase-co/well-known/mindcase-co-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/mindcase-co-well-known.yml
- group: other
  href: https://artifacts.apis.io/mindcase-co/hosts/mindcase-co-hosts.yml
  title: ''
  type: Hosts
  url: hosts/mindcase-co-hosts.yml
- group: other
  href: https://artifacts.apis.io/mindcase-co/vendors/mindcase-co-vendors.yml
  title: ''
  type: Vendors
  url: vendors/mindcase-co-vendors.yml
- group: company
  title: ''
  type: Newsroom
  url: https://mindcase.co/api/google/news
- group: start
  title: ''
  type: DeveloperPortal
  url: https://docs.mindcase.co\
- group: auth
  href: https://artifacts.apis.io/mindcase-co/security/mindcase-co-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/mindcase-co-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://mindcase.co
- group: docs
  title: ''
  type: Documentation
  url: https://docs.mindcase.co
- group: docs
  title: ''
  type: APIReference
  url: https://mindcase.co/api
- group: start
  title: ''
  type: GettingStarted
  url: https://mindcase.co/skills.md
- group: company
  title: ''
  type: Blog
  url: https://mindcase.co/blog
- group: commercial
  title: ''
  type: Pricing
  url: https://mindcase.co/pricing
- group: operate
  title: ''
  type: Support
  url: https://mindcase.co/support
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://mindcase.co/privacy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://mindcase.co/terms
created: '2026-11-22'
description: Mindcase provides web data APIs that enable AI agents to access structured information from over 120 sources, including LinkedIn, Google Maps, Amazon, Instagram, and Reddit. Their platform offers pay‑per‑record pricing, no‑seat limits, and a console for managing API keys and runs, targeting developers building intelligent applications.
image: https://mindcase.co/opengraph-image?dcd4b989c10c7fda
json_schemas:
- name: JobListResponse
  property_count: 2
  slug: mindcase-co-job-list-response
- name: JobResponse
  property_count: 16
  slug: mindcase-co-job-response
- name: RunAgentRequest
  property_count: 1
  slug: mindcase-co-run-agent-request
jsonld:
- class_count: 5
  name: Mindcase Co Context
  property_count: 25
  slug: mindcase-co-context
layout: provider
mcp_servers:
- description: Remote MCP server at mcp.mindcase.co requiring an API key.
  name: Mindcase MCP Server
  slug: mindcase-co-mcp-yml
modified: '2026-11-22'
name: Mindcase
nav: Providers
network: true
overview: 'Mindcase publishes 1 API contract indexed on the [APIs.io](https://apis.io/) network: Developer API. Tagged areas include Web Data APIs, AI Agents, LinkedIn data, Google-Maps-Data, and Amazon Data.


  The Mindcase catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Mindcase''s developer surface includes authentication, documentation, API reference, getting-started guide, engineering blog, pricing, support, and 25 more developer resources.'
plans:
- name: Mindcase Plans Pricing
  plan_count: 4
  slug: mindcase-co-plans-pricing
- name: Mindcase Plans
  plan_count: 0
  slug: mindcase-co-plans
random_paper: 11
rate_limits:
- limit_count: 2
  name: Mindcase Rate Limits
  slug: mindcase-co-rate-limits
rules:
- authorship: generated
  effective_rule_count: 92
  extends:
  - spectral:oas
  name: Mindcase API Rules
  rule_count: 51
  severity_counts:
    error: 46
    hint: 0
    info: 3
    warn: 2
  slug: mindcase-co-rules
score:
  band: developing
  composite: 49.4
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
    base: 49.61
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 49.44
  coverage:
    artifact_dirs: 27
    catalog_earned: 82.8
    catalog_earned_first_party: 20.0
    catalog_gap: 32.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 51.1
    contract_governance: 22.0
    contract_quality: 64.1
    developer_ergonomics: 52.9
    discoverability: 76.7
    operational_transparency: 19.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 49.4
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 0.0
      derived: 0
      marker_coverage: 0.0
      total: 1
    mcp: first-party
    skills: derived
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
security:
- kind: authentication
  name: Mindcase Authentication
  slug: mindcase-co-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: Mindcase Domain Security
  slug: mindcase-co-domain-security
  summary_line: TLSv1.3 · DMARC
skill_count: 1
skills:
- name: mindcase-co-run-agent-and-fetch-results
  slug: mindcase-co-run-agent-and-fetch-results
  url: https://artifacts.apis.io/mindcase-co/skills/mindcase-co-run-agent-and-fetch-results.md
slug: mindcase-co
tags:
- Web Data APIs
- AI Agents
- LinkedIn data
- Google-Maps-Data
- Amazon Data
- Enterprise
- Pay‑per‑record
website: https://mindcase.co
---
