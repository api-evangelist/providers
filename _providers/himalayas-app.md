---
access_model:
  confidence: low
  label: Paid
  onboarding: unknown
  pricing: paid
  public: false
  source:
  - plans
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-ready
  band_gated_from: agent-native
  dimensions:
    agent_card: false
    agent_skills: verified
    agentic_access: false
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
    idempotency: false
    markdown_negotiation: true
    mcp_registry_listing: hosted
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
  score: 55.9
  scored_at: '2026-12-26'
api_count: 2
apis:
- description: Himalayas Remote Jobs API
  name: Remote Jobs API
  slug: remote-jobs-api
- baseURL: https://himalayas.app
  baseurl_source: declared
  description: Lets AI agents report anything that blocked or complicated their task.
  name: Himalayas Agent Feedback API
  slug: himalayas-app-agent-feedback-api
- baseURL: https://himalayas.app
  baseurl_source: declared
  description: Remote job listings from Himalayas. Use the browse endpoint to page through the full feed, or the search endpoint to filter by keyword, country, seniority, employment type, company slug, timezone, and
  name: Himalayas Jobs API
  slug: himalayas-app-jobs-api
artifact_total: 10
common:
- group: other
  href: https://artifacts.apis.io/himalayas-app/capabilities/himalayas-app-capability-edges.yml
  title: Himalayas Business Capability Map
  type: CapabilityMap
  url: capabilities/himalayas-app-capability-edges.yml
- group: design
  href: https://artifacts.apis.io/himalayas-app/rules/himalayas-app-rules.yml
  title: ''
  type: Spectral
  url: rules/himalayas-app-rules.yml
- group: design
  href: https://artifacts.apis.io/himalayas-app/json-ld/himalayas-app-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/himalayas-app-context.jsonld
- group: design
  href: https://artifacts.apis.io/himalayas-app/vocabulary/himalayas-app-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/himalayas-app-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/himalayas-app/conformance/himalayas-app-conformance.yml
  title: ''
  type: Conformance
  url: conformance/himalayas-app-conformance.yml
- group: start
  title: ''
  type: GettingStarted
  url: https://himalayas.app/docs/getting-started-job-seekers
- group: commercial
  href: https://artifacts.apis.io/himalayas-app/plans/himalayas-app-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/himalayas-app-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/himalayas-app/data-model/himalayas-app-data-model.yml
  title: ''
  type: DataModel
  url: data-model/himalayas-app-data-model.yml
- group: operate
  href: https://artifacts.apis.io/himalayas-app/changelog/himalayas-app-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/himalayas-app-changelog.yml
- group: design
  href: https://artifacts.apis.io/himalayas-app/errors/himalayas-app-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/himalayas-app-problem-types.yml
- group: agent
  href: https://artifacts.apis.io/himalayas-app/llms/himalayas-app-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/himalayas-app-llms.txt
- group: agent
  href: https://artifacts.apis.io/himalayas-app/mcp/himalayas-app-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/himalayas-app-mcp.yml
- group: agent
  href: https://artifacts.apis.io/himalayas-app/well-known/himalayas-app-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/himalayas-app-well-known.yml
- group: other
  href: https://artifacts.apis.io/himalayas-app/hosts/himalayas-app-hosts.yml
  title: ''
  type: Hosts
  url: hosts/himalayas-app-hosts.yml
- group: other
  href: https://artifacts.apis.io/himalayas-app/vendors/himalayas-app-vendors.yml
  title: ''
  type: Vendors
  url: vendors/himalayas-app-vendors.yml
- group: commercial
  title: ''
  type: Pricing
  url: https://himalayas.app/pricing
- group: start
  title: ''
  type: Login
  url: https://himalayas.app/login
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/Himalayas-App
- group: start
  title: ''
  type: DeveloperPortal
  url: https://himalayas.app/signup/developer
- group: auth
  href: https://artifacts.apis.io/himalayas-app/security/himalayas-app-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/himalayas-app-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://himalayas.app/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://himalayas.app/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://himalayas.app/privacy
- group: docs
  title: ''
  type: Documentation
  url: https://himalayas.app/docs
- group: docs
  title: ''
  type: APIReference
  url: https://himalayas.app/api
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/himalayas-app/himalayas-mcp
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/himalayas-app/himalayas-plugin
- group: agent
  title: Agent Skills Index
  type: AgentSkills
  url: https://himalayas.app/.well-known/agent-skills/index.json
created: '2026-11-11'
description: Himalayas is the leading remote job board offering AI-powered tools for job seekers. It provides a platform to find remote jobs, research companies, and generate tailored resumes, cover letters, and mock interviews instantly. The service aims to simplify remote work discovery and support career growth with free AI tools and a comprehensive job marketplace.
image: https://cdn-images.himalayas.app/og_images/default-open-graph-image.jpg
json_schemas:
- name: Job
  property_count: 20
  slug: himalayas-app-job
- name: JobsResponse
  property_count: 7
  slug: himalayas-app-jobs-response
jsonld:
- class_count: 4
  name: Himalayas App Context
  property_count: 32
  slug: himalayas-app-context
layout: provider
mcp_servers:
- description: Remote MCP server at mcp.himalayas.app.
  name: Himalayas MCP Server
  slug: himalayas-app-mcp-yml
modified: '2026-11-11'
name: Himalayas
nav: Providers
network: true
overview: 'Himalayas publishes 2 API contracts, indexed on the [APIs.io](https://apis.io/) network as 3 APIs, including Agent Feedback API, Jobs API, and 1 more. Tagged areas include Remote Jobs, AI Tools, Job Search, Careers, and Technology.


  The Himalayas catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Himalayas'' developer surface includes getting-started guide, changelog, pricing, documentation, API reference, and 23 more developer resources.'
plans:
- name: Himalayas Plans Pricing
  plan_count: 2
  slug: himalayas-app-plans-pricing
random_paper: 39
rules:
- authorship: generated
  effective_rule_count: 111
  extends:
  - spectral:oas
  name: Himalayas API Rules
  rule_count: 70
  severity_counts:
    error: 68
    hint: 0
    info: 1
    warn: 1
  slug: himalayas-app-rules
score:
  band: developing
  composite: 50.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.04
      facet: regulatory
      mean: 15.1
      score: 22.0
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 50.28
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 50.6
  coverage:
    artifact_dirs: 22
    catalog_earned: 67.8
    catalog_earned_first_party: 8.0
    catalog_gap: 47.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 53.2
    contract_governance: 22.0
    contract_quality: 73.3
    developer_ergonomics: 43.5
    discoverability: 75.0
    operational_transparency: 19.0
  previous_composite: 50.6
  provenance:
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 3
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 22.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/himalayas-app/himalayas-app-2026-12-08T214705.png
security:
- kind: domain-security
  name: Himalayas Domain Security
  slug: himalayas-app-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
slug: himalayas-app
tags:
- Remote Jobs
- AI Tools
- Job Search
- Careers
- Technology
website: https://himalayas.app/
---
