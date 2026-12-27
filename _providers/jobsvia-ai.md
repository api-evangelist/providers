---
access_model:
  confidence: high
  label: Freemium
  onboarding: unknown
  pricing: freemium
  public: false
  source:
  - plans
  - authentication
  - rate-limits
  - security
  - sandbox
  trial: false
  try_now: false
agent_readiness:
  band: agent-ready
  band_gated_from: agent-native
  dimensions:
    agent_card: conformant
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: open
    cli: na
    consent_identity: signal
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: true
    dynamic_client_registration: false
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
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 51.9
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 1
  human_in_the_loop: 0
  name: JobsVia.ai Agentic Access
  operation_count: 2
  slug: jobsvia-ai-agentic-access
  summary_line: 2 operations · 1 acting
api_count: 1
apis:
- description: Remote Streamable HTTP MCP server, no auth, that runs and reads the free AI report and returns JobsVia.ai overview, pricing and case-study docs. A second read-only MCP server at /mcp/docs searches and
  name: JobsVia.ai MCP Server
  slug: jobsvia-ai-mcp
- baseURL: https://jobsvia.ai/api/v1
  baseurl_source: declared
  description: The Reports API from JobsVia.ai, for reports.
  name: JobsVia.ai Reports API
  slug: jobsvia-ai-reports-api
artifact_total: 13
common:
- group: agent
  href: https://artifacts.apis.io/jobsvia-ai/agentic-access/jobsvia-ai-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/jobsvia-ai-agentic-access.yml
- group: operate
  href: https://artifacts.apis.io/jobsvia-ai/rate-limits/jobsvia-ai-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/jobsvia-ai-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/jobsvia-ai/plans/jobsvia-ai-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/jobsvia-ai-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/jobsvia-ai/rules/jobsvia-ai-rules.yml
  title: ''
  type: Spectral
  url: rules/jobsvia-ai-rules.yml
- group: design
  href: https://artifacts.apis.io/jobsvia-ai/json-ld/jobsvia-ai-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/jobsvia-ai-context.jsonld
- group: design
  href: https://artifacts.apis.io/jobsvia-ai/vocabulary/jobsvia-ai-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/jobsvia-ai-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/jobsvia-ai/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/jobsvia-ai/data-model/jobsvia-ai-data-model.yml
  title: ''
  type: DataModel
  url: data-model/jobsvia-ai-data-model.yml
- group: design
  href: https://artifacts.apis.io/jobsvia-ai/conventions/jobsvia-ai-conventions.yml
  title: ''
  type: Conventions
  url: conventions/jobsvia-ai-conventions.yml
- group: start
  href: https://artifacts.apis.io/jobsvia-ai/sandbox/jobsvia-ai-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/jobsvia-ai-sandbox.yml
- group: auth
  href: https://artifacts.apis.io/jobsvia-ai/authentication/jobsvia-ai-authentication.yml
  title: ''
  type: Authentication
  url: authentication/jobsvia-ai-authentication.yml
- group: design
  href: https://artifacts.apis.io/jobsvia-ai/errors/jobsvia-ai-error-codes.yml
  title: ''
  type: ErrorCatalog
  url: errors/jobsvia-ai-error-codes.yml
- group: design
  href: https://artifacts.apis.io/jobsvia-ai/errors/jobsvia-ai-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/jobsvia-ai-problem-types.yml
- group: design
  href: https://artifacts.apis.io/jobsvia-ai/conformance/jobsvia-ai-conformance.yml
  title: ''
  type: Conformance
  url: conformance/jobsvia-ai-conformance.yml
- group: agent
  href: https://artifacts.apis.io/jobsvia-ai/llms/jobsvia-ai-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/jobsvia-ai-llms.txt
- group: agent
  href: https://artifacts.apis.io/jobsvia-ai/llms/jobsvia-ai-developers-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/jobsvia-ai-developers-llms.txt
- group: other
  href: https://artifacts.apis.io/jobsvia-ai/a2a/jobsvia-ai-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/jobsvia-ai-a2a.yml
- group: build
  href: https://artifacts.apis.io/jobsvia-ai/mcp/jobsvia-ai-tool-crosswalk.yml
  title: ''
  type: X-ToolCrosswalk
  url: mcp/jobsvia-ai-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/jobsvia-ai/well-known/jobsvia-ai-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/jobsvia-ai-well-known.yml
- group: other
  href: https://artifacts.apis.io/jobsvia-ai/hosts/jobsvia-ai-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/jobsvia-ai-hosts.yml
- group: build
  href: https://artifacts.apis.io/jobsvia-ai/integrations/jobsvia-ai-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/jobsvia-ai-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/jobsvia-ai/vendors/jobsvia-ai-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/jobsvia-ai-vendors.yml
- group: company
  title: ''
  type: Website
  url: https://jobsvia.ai/
- group: auth
  href: https://artifacts.apis.io/jobsvia-ai/security/jobsvia-ai-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/jobsvia-ai-domain-security.yml
- group: start
  title: ''
  type: DeveloperPortal
  url: https://jobsvia.ai/developers
- group: docs
  title: ''
  type: Documentation
  url: https://jobsvia.ai/developers
- group: commercial
  title: ''
  type: Pricing
  url: https://jobsvia.ai/pricing.html
- group: start
  title: ''
  type: Login
  url: https://jobsvia.ai/app/signin
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://jobsvia.ai/privacy.html
- group: operate
  title: ''
  type: Support
  url: https://jobsvia.ai/contact.html
- group: other
  title: ''
  type: DataSubjectRequest
  url: https://jobsvia.ai/privacy.html
- group: other
  title: ''
  type: Subprocessors
  url: https://jobsvia.ai/privacy.html
created: '2026-12-24'
description: 'JobsVia.ai sets up home service businesses so AI assistants such as ChatGPT and Meta''s AI assistant can find accurate information about them and send them quote requests. Its free, keyless AI report API and remote MCP server let an agent or app check any business website: whether AI can read it, whether an assistant names the business for its trade and city, and the top fixes. It also runs a read-only docs MCP server and an NLWeb search endpoint for its own site.'
image: https://jobsvia.ai/assets/share.v2.jpg
json_schemas:
- name: Report
  property_count: 22
  slug: jobsvia-ai-report
- name: StartRequest
  property_count: 4
  slug: jobsvia-ai-start-request
jsonld:
- class_count: 3
  name: Jobsvia Ai Context
  property_count: 24
  slug: jobsvia-ai-context
layout: provider
mcp_servers:
- description: Remote MCP server at jobsvia.ai.
  name: JobsVia.ai MCP servers
  slug: jobsvia-ai-mcp-servers
modified: '2026-12-24'
name: JobsVia.ai
nav: Providers
network: true
overview: 'JobsVia.ai publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 2 APIs, including Reports API, and 1 more. Tagged areas include AI Visibility, Home Services, Local Search, MCP, and Lead Generation.


  The JobsVia.ai catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  JobsVia.ai''s developer surface includes sandbox, authentication, documentation, pricing, support, and 27 more developer resources.'
plans:
- name: JobsVia.ai Plans Pricing
  plan_count: 4
  slug: jobsvia-ai-plans-pricing
random_paper: 37
rate_limits:
- limit_count: 2
  name: JobsVia.ai Rate Limits
  slug: jobsvia-ai-rate-limits
rules:
- authorship: generated
  effective_rule_count: 83
  extends:
  - spectral:oas
  name: JobsVia.ai API Rules
  rule_count: 42
  severity_counts:
    error: 40
    hint: 0
    info: 1
    warn: 1
  slug: jobsvia-ai-rules
score:
  band: developing
  composite: 50.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.43
      facet: regulatory
      mean: 15.1
      score: 24.6
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 50.2
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 50.91
  coverage:
    artifact_dirs: 25
    catalog_earned: 79.8
    catalog_earned_first_party: 20.0
    catalog_gap: 35.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 53.2
    contract_governance: 22.0
    contract_quality: 68.9
    developer_ergonomics: 43.6
    discoverability: 85.0
    operational_transparency: 19.0
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 100.0
      total: 1
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 24.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: true
    score: 0.0
security:
- kind: authentication
  name: JobsVia.ai Authentication
  slug: jobsvia-ai-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: JobsVia.ai Domain Security
  slug: jobsvia-ai-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 1
skills:
- name: run-ai-report
  slug: jobsvia-ai-run-ai-report
  url: https://artifacts.apis.io/jobsvia-ai/skills/jobsvia-ai-run-ai-report.md
slug: jobsvia-ai
tags:
- AI Visibility
- Home Services
- Local Search
- MCP
- Lead Generation
- Small Business
- Company
website: https://jobsvia.ai/
---
