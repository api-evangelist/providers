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
  band_gated_from: agent-native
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
    idempotency: documented
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: documented
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: false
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
  score: 39.5
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 6
  human_in_the_loop: 0
  name: Sorce Agentic Access
  operation_count: 8
  slug: sorce-agentic-access
  summary_line: 8 operations · 6 acting
api_count: 2
apis:
- baseURL: https://www.sorce.jobs/api/external/v1
  baseurl_source: declared
  description: Partner job management. Requires a partner key bound to your company. Other companies' jobs 404.
  name: Sorce Jobs API
  slug: sorce-jobs-api
- baseURL: https://www.sorce.jobs/api/external/v1
  baseurl_source: declared
  description: Canonical place lookup. Search first, reference by id.
  name: Sorce Locations API
  slug: sorce-locations-api
artifact_total: 16
common:
- group: build
  href: https://artifacts.apis.io/sorce/mcp/sorce-tool-crosswalk.yml
  title: ''
  type: X-ToolCrosswalk
  url: mcp/sorce-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/sorce/agentic-access/sorce-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/sorce-agentic-access.yml
- group: operate
  href: https://artifacts.apis.io/sorce/rate-limits/sorce-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/sorce-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/sorce/plans/sorce-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/sorce-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/sorce/rules/sorce-rules.yml
  title: ''
  type: Spectral
  url: rules/sorce-rules.yml
- group: design
  href: https://artifacts.apis.io/sorce/json-ld/sorce-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/sorce-context.jsonld
- group: design
  href: https://artifacts.apis.io/sorce/vocabulary/sorce-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/sorce-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/sorce/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/sorce/data-model/sorce-data-model.yml
  title: ''
  type: DataModel
  url: data-model/sorce-data-model.yml
- group: design
  href: https://artifacts.apis.io/sorce/conventions/sorce-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/sorce-conventions.yml
- group: design
  href: https://artifacts.apis.io/sorce/conventions/sorce-conventions.yml
  title: ''
  type: Conventions
  url: conventions/sorce-conventions.yml
- group: design
  href: https://artifacts.apis.io/sorce/lifecycle/sorce-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/sorce-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/sorce/errors/sorce-error-codes.yml
  title: ''
  type: ErrorCatalog
  url: errors/sorce-error-codes.yml
- group: design
  href: https://artifacts.apis.io/sorce/errors/sorce-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/sorce-problem-types.yml
- group: design
  href: https://artifacts.apis.io/sorce/conformance/sorce-conformance.yml
  title: ''
  type: Conformance
  url: conformance/sorce-conformance.yml
- group: other
  href: https://artifacts.apis.io/sorce/overlays/sorce-openapi-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/sorce-openapi-overlay.yaml
- group: agent
  href: https://artifacts.apis.io/sorce/llms/sorce-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/sorce-llms.txt
- group: other
  href: https://artifacts.apis.io/sorce/a2a/sorce-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/sorce-a2a.yml
- group: agent
  href: https://artifacts.apis.io/sorce/mcp/sorce-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/sorce-mcp.yml
- group: agent
  href: https://artifacts.apis.io/sorce/well-known/sorce-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/sorce-well-known.yml
- group: other
  href: https://artifacts.apis.io/sorce/hosts/sorce-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/sorce-hosts.yml
- group: other
  href: https://artifacts.apis.io/sorce/vendors/sorce-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/sorce-vendors.yml
- group: auth
  title: ''
  type: Security
  url: https://www.sorce.jobs/security
- group: auth
  href: https://artifacts.apis.io/sorce/authentication/sorce-authentication.yml
  title: ''
  type: Authentication
  url: authentication/sorce-authentication.yml
- group: auth
  href: https://artifacts.apis.io/sorce/security/sorce-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/sorce-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/sorce/security/sorce-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/sorce-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://sorce.jobs
- group: docs
  title: ''
  type: Documentation
  url: https://docs.sorce.jobs/
- group: company
  title: ''
  type: Blog
  url: https://www.sorce.jobs/blog
- group: commercial
  title: ''
  type: Pricing
  url: https://www.sorce.jobs/pricing
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.sorce.jobs/docs/privacy-policy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.sorce.jobs/docs/terms-and-conditions
- group: operate
  title: ''
  type: Support
  url: https://www.sorce.jobs/help
- group: company
  title: ''
  type: About
  url: https://www.sorce.jobs/about
created: '2026-12-23'
description: 'Sorce is a Y Combinator-backed AI job search app for iPhone, Android and the web where job seekers swipe on listings and an AI agent applies for them. For employers, Sorce offers a partner API that lets hiring teams run job postings programmatically: search canonical locations, create and edit jobs, publish listings through completeness, terms and payment gates, pause, resume and close them, and cap pay-per-qualified-applicant spend with daily, weekly, monthly or lifetime budgets. Sorce is operated by RedantAI, Inc. d/b/a Sorce.'
image: https://www.sorce.jobs/static/images/socialPreview.png
json_schemas:
- name: JobInput
  property_count: 16
  slug: sorce-job-input
- name: Job
  property_count: 25
  slug: sorce-job
- name: LocationSuggestion
  property_count: 5
  slug: sorce-location-suggestion
jsonld:
- class_count: 8
  name: Sorce Context
  property_count: 40
  slug: sorce-context
layout: provider
mcp_servers:
- description: Mintlify-hosted MCP server on the Sorce documentation host. It serves the documentation (search over docs.sorce.jobs), not the job-management API; no MCP server that creates, publishes or manages jobs
  name: Sorce API docs MCP server
  slug: sorce-api-docs-mcp-server
modified: '2026-12-23'
name: Sorce
nav: Providers
network: true
overview: 'Sorce publishes 2 API contracts indexed on the [APIs.io](https://apis.io/) network: Jobs API and Locations API. Tagged areas include Company, Job, Recruiting, Hiring, and Job Search.


  The Sorce catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Sorce''s developer surface includes authentication, documentation, engineering blog, pricing, support, and 29 more developer resources.'
plans:
- name: Sorce Plans Pricing
  plan_count: 3
  slug: sorce-plans-pricing
random_paper: 20
rate_limits:
- limit_count: 1
  name: Sorce Rate Limits
  slug: sorce-rate-limits
rules:
- authorship: generated
  effective_rule_count: 92
  extends:
  - spectral:oas
  name: Sorce API Rules
  rule_count: 51
  severity_counts:
    error: 48
    hint: 0
    info: 2
    warn: 1
  slug: sorce-rules
score:
  band: developing
  composite: 51.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.21
      facet: regulatory
      mean: 15.1
      score: 29.8
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 49.85
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 51.35
  coverage:
    artifact_dirs: 27
    catalog_earned: 82.8
    catalog_earned_first_party: 20.0
    catalog_gap: 32.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 51.1
    contract_governance: 22.0
    contract_quality: 73.8
    developer_ergonomics: 36.6
    discoverability: 75.0
    operational_transparency: 28.6
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 2
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 29.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: true
    score: 0.0
security:
- kind: authentication
  name: Sorce Authentication
  slug: sorce-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: Sorce Domain Security
  slug: sorce-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Sorce Vulnerability Disclosure
  slug: sorce-vulnerability-disclosure
  summary_line: no policy recorded
skill_count: 2
skills:
- name: sorce-manage-job-lifecycle
  slug: sorce-manage-job-lifecycle
  url: https://artifacts.apis.io/sorce/skills/sorce-manage-job-lifecycle.md
- name: sorce-publish-a-job
  slug: sorce-publish-a-job
  url: https://artifacts.apis.io/sorce/skills/sorce-publish-a-job.md
slug: sorce
tags:
- Company
- Job
- Recruiting
- Hiring
- Job Search
- Artificial Intelligence
- Job Postings
website: https://sorce.jobs
---
