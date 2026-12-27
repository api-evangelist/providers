---
access_model:
  confidence: medium
  label: Paid
  onboarding: unknown
  pricing: paid
  public: false
  source:
  - plans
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
    cli: na
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: verified
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: hosted
    mcp_server: documented
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 44.1
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 5
  human_in_the_loop: 0
  name: JustBacked Agentic Access
  operation_count: 13
  slug: justbacked-com-agentic-access
  summary_line: 13 operations · 5 acting
api_count: 1
apis:
- baseURL: https://justbacked.com/api/v1
  baseurl_source: declared
  description: The Applications API from JustBacked — 1 operation(s) for applications.
  name: JustBacked Applications API
  slug: justbacked-com-applications-api
- baseURL: https://justbacked.com/api/v1
  baseurl_source: declared
  description: The Companies API from JustBacked — 1 operation(s) for companies.
  name: JustBacked Companies API
  slug: justbacked-com-companies-api
- baseURL: https://justbacked.com/api/v1
  baseurl_source: declared
  description: The Jobs API from JustBacked — 3 operation(s) for jobs.
  name: JustBacked Jobs API
  slug: justbacked-com-jobs-api
- baseURL: https://justbacked.com/api/v1
  baseurl_source: declared
  description: The Lists API from JustBacked — 1 operation(s) for lists.
  name: JustBacked Lists API
  slug: justbacked-com-lists-api
- baseURL: https://justbacked.com/api/v1
  baseurl_source: declared
  description: The Me API from JustBacked — 1 operation(s) for me.
  name: JustBacked Me API
  slug: justbacked-com-me-api
- baseURL: https://justbacked.com/api/v1
  baseurl_source: declared
  description: The Saved Searches API from JustBacked — 1 operation(s) for saved searches.
  name: JustBacked Saved Searches API
  slug: justbacked-com-saved-searches-api
artifact_total: 18
common:
- group: other
  href: https://artifacts.apis.io/justbacked-com/capabilities/justbacked-com-capability-edges.yml
  title: JustBacked Business Capability Map
  type: CapabilityMap
  url: capabilities/justbacked-com-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/justbacked-com/agentic-access/justbacked-com-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/justbacked-com-agentic-access.yml
- group: commercial
  href: https://artifacts.apis.io/justbacked-com/plans/justbacked-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/justbacked-com-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/justbacked-com/rules/justbacked-com-rules.yml
  title: ''
  type: Spectral
  url: rules/justbacked-com-rules.yml
- group: design
  href: https://artifacts.apis.io/justbacked-com/json-ld/justbacked-com-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/justbacked-com-context.jsonld
- group: design
  href: https://artifacts.apis.io/justbacked-com/vocabulary/justbacked-com-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/justbacked-com-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/justbacked-com/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/justbacked-com/data-model/justbacked-com-data-model.yml
  title: ''
  type: DataModel
  url: data-model/justbacked-com-data-model.yml
- group: design
  href: https://artifacts.apis.io/justbacked-com/errors/justbacked-com-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/justbacked-com-problem-types.yml
- group: design
  href: https://artifacts.apis.io/justbacked-com/conformance/justbacked-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/justbacked-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/justbacked-com/llms/justbacked-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/justbacked-com-llms.txt
- group: agent
  href: https://artifacts.apis.io/justbacked-com/mcp/justbacked-com-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/justbacked-com-mcp.yml
- group: agent
  href: https://artifacts.apis.io/justbacked-com/well-known/justbacked-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/justbacked-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/justbacked-com/hosts/justbacked-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/justbacked-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/justbacked-com/vendors/justbacked-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/justbacked-com-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://justbacked.com/terms
- group: auth
  title: ''
  type: Security
  url: https://justbacked.com/startup-jobs/industry/security
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://justbacked.com/privacy
- group: commercial
  title: ''
  type: Pricing
  url: https://justbacked.com/pricing
- group: start
  title: ''
  type: Login
  url: https://justbacked.com/login
- group: docs
  title: ''
  type: Documentation
  url: https://justbacked.com/guides
- group: company
  title: ''
  type: Blog
  url: https://justbacked.com/blog
- group: docs
  title: ''
  type: APIReference
  url: https://justbacked.com/developers
- group: auth
  href: https://artifacts.apis.io/justbacked-com/authentication/justbacked-com-authentication.yml
  title: ''
  type: Authentication
  url: authentication/justbacked-com-authentication.yml
- group: auth
  href: https://artifacts.apis.io/justbacked-com/security/justbacked-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/justbacked-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://justbacked.com/
created: '2026-11-13'
description: JustBacked is a job platform that aggregates hiring listings from venture‑backed startups that have recently raised funding. It pulls data directly from each company’s applicant‑tracking system, showing real‑time open roles, funding round details, and investor information. The service offers a free view of new jobs with a paid membership for instant alerts, AI‑assisted application drafting, and early access to listings before they appear publicly.
image: https://justbacked.com/opengraph-image?0ef0f9afb3235527
json_schemas:
- name: JobSearch
  property_count: 5
  slug: justbacked-com-job-search
- name: Object
  property_count: 0
  slug: justbacked-com-object
- name: TrackInput
  property_count: 7
  slug: justbacked-com-track-input
- name: UpdateInput
  property_count: 5
  slug: justbacked-com-update-input
jsonld:
- class_count: 5
  name: Justbacked Com Context
  property_count: 26
  slug: justbacked-com-context
layout: provider
mcp_servers:
- description: Remote MCP server at justbacked.com.
  name: JustBacked MCP Server
  slug: justbacked-com-mcp-yml
modified: '2026-11-13'
name: JustBacked
nav: Providers
network: true
overview: 'JustBacked publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 6 APIs, including Applications API, Companies API, Jobs API, and 3 more. Tagged areas include Company, Job, Startups, Hiring, and Venture.


  The JustBacked catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  JustBacked''s developer surface includes pricing, documentation, engineering blog, API reference, authentication, and 21 more developer resources.'
plans:
- name: JustBacked Plans Pricing
  plan_count: 2
  slug: justbacked-com-plans-pricing
random_paper: 20
rules:
- authorship: generated
  effective_rule_count: 94
  extends:
  - spectral:oas
  name: JustBacked API Rules
  rule_count: 53
  severity_counts:
    error: 51
    hint: 0
    info: 1
    warn: 1
  slug: justbacked-com-rules
score:
  band: developing
  composite: 46.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.54
      facet: regulatory
      mean: 15.1
      score: 25.4
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 45.62
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 46.45
  coverage:
    artifact_dirs: 24
    catalog_earned: 70.8
    catalog_earned_first_party: 8.0
    catalog_gap: 44.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 53.2
    contract_governance: 22.0
    contract_quality: 68.8
    developer_ergonomics: 32.0
    discoverability: 75.0
    operational_transparency: 9.5
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 46.5
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 6
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 25.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/justbacked-com/justbacked-com-2026-12-08T222212.png
security:
- kind: authentication
  name: JustBacked Authentication
  slug: justbacked-com-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: JustBacked Domain Security
  slug: justbacked-com-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 1
skills:
- name: justbacked-com-track-application
  slug: justbacked-com-track-application
  url: https://artifacts.apis.io/justbacked-com/skills/justbacked-com-track-application.md
slug: justbacked-com
tags:
- Company
- Job
- Startups
- Hiring
- Venture
website: https://justbacked.com/
---
