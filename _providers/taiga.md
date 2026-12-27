---
access_model:
  confidence: low
  label: Freemium
  onboarding: unknown
  pricing: freemium
  public: false
  source:
  - plans
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: false
    agentic_commerce: false
    auth_clarity: false
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: false
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: na
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: derived
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 13.6
  scored_at: '2026-12-26'
api_count: 2
apis:
- description: Full-featured REST API for the Taiga agile project management platform, providing programmatic access to projects, milestones, epics, user stories, tasks, issues, wiki pages, webhooks, timelines, user
  name: Taiga REST API
  slug: taiga-rest-api
- baseURL: https://api.taiga.io
  baseurl_source: declared
  description: Taiga API as documented publicly. Contract generated from the documentation by API Evangelist (2026-12-11); not the provider's own document.
  name: Taiga API
  slug: taiga-api
artifact_total: 17
common:
- group: agent
  href: https://artifacts.apis.io/taiga/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: start
  title: ''
  type: Login
  url: https://tree.taiga.io/login
- group: design
  href: https://artifacts.apis.io/taiga/rules/taiga-rules.yml
  title: ''
  type: Spectral
  url: rules/taiga-rules.yml
- group: design
  href: https://artifacts.apis.io/taiga/json-ld/taiga-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/taiga-context.jsonld
- group: design
  href: https://artifacts.apis.io/taiga/vocabulary/taiga-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/taiga-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/taiga/data-model/taiga-data-model.yml
  title: ''
  type: DataModel
  url: data-model/taiga-data-model.yml
- group: auth
  title: ''
  type: Compliance
  url: https://taiga.io/security/
- group: design
  href: https://artifacts.apis.io/taiga/conformance/taiga-conformance.yml
  title: ''
  type: Conformance
  url: conformance/taiga-conformance.yml
- group: agent
  href: https://artifacts.apis.io/taiga/llms/taiga-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/taiga-llms.txt
- group: other
  href: https://artifacts.apis.io/taiga/hosts/taiga-hosts.yml
  title: ''
  type: Hosts
  url: hosts/taiga-hosts.yml
- group: build
  href: https://artifacts.apis.io/taiga/integrations/taiga-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/taiga-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/taiga/vendors/taiga-vendors.yml
  title: ''
  type: Vendors
  url: vendors/taiga-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://taiga.io/terms-and-conditions/
- group: auth
  title: ''
  type: Security
  url: https://taiga.io/security/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://portal.taiga.io/
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.taiga.io/setup-faqs.html
- group: auth
  href: https://artifacts.apis.io/taiga/security/taiga-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/taiga-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/taiga/security/taiga-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/taiga-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/taiga/security/taiga-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/taiga-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://taiga.io
- group: docs
  title: ''
  type: Documentation
  url: https://docs.taiga.io/api.html
- group: docs
  title: ''
  type: APIReference
  url: https://docs.taiga.io/api.html
- group: build
  title: ''
  type: GitHubOrg
  url: https://github.com/taigaio/
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/taigaio
- group: company
  title: ''
  type: Blog
  url: https://blog.taiga.io
- group: commercial
  title: ''
  type: Pricing
  url: https://taiga.io/deployment-pricing-options/
- group: operate
  title: ''
  type: StatusPage
  url: https://status.taiga.io
- group: other
  title: ''
  type: X
  url: https://twitter.com/taigaio
- group: commercial
  href: https://artifacts.apis.io/taiga/plans/taiga-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/taiga-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/taiga/rate-limits/taiga-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/taiga-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/taiga/finops/taiga-finops.yml
  title: ''
  type: FinOps
  url: finops/taiga-finops.yml
- group: other
  href: https://artifacts.apis.io/taiga/compliance/taiga-compliance.yml
  title: ''
  type: Attestations
  url: compliance/taiga-compliance.yml
coverage:
  detail: the company publishes developer documentation but serves no machine-readable contract from it
  evidence:
  - status: 200
    url: https://blog.taiga.io/mcp
  - status: 200
    url: https://taiga.io
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-06-13'
description: Taiga is an open-source agile project management platform with a comprehensive REST API for managing projects, sprints, user stories, issues, tasks, epics, wiki pages, webhooks, and team member assignments. The API supports both standard bearer token and application token authentication, with optional server-side throttling. Available as a cloud-hosted service or self-hosted deployment.
finops:
- has_sources: false
  method: generated
  name: Taiga Finops
  primary_unit: ''
  service_category: ''
  slug: taiga-finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/taiga.png
json_schemas:
- name: PostApiV1ContactResponse
  property_count: 17
  slug: taiga-post-api-v1-contact-response
- name: PostApiV1EpicsRequest
  property_count: 13
  slug: taiga-post-api-v1-epics-request
- name: PostApiV1IssuesRequest
  property_count: 14
  slug: taiga-post-api-v1-issues-request
- name: PostApiV1ProjectTemplatesRequest
  property_count: 20
  slug: taiga-post-api-v1-project-templates-request
- name: PostApiV1TasksRequest
  property_count: 16
  slug: taiga-post-api-v1-tasks-request
- name: PostApiV1UserstoriesRequest
  property_count: 17
  slug: taiga-post-api-v1-userstories-request
jsonld:
- class_count: 120
  name: Taiga Context
  property_count: 116
  slug: taiga-context
layout: provider
modified: '2026-06-13'
name: Taiga
nav: Providers
network: true
overview: 'Taiga is listed with 2 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Agile, Project Management, Scrum, Kanban, and Issue Tracking.


  The Taiga catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Taiga''s developer surface includes getting-started guide, documentation, API reference, engineering blog, pricing, and 27 more developer resources.'
plans:
- name: Taiga Plans Pricing
  plan_count: 6
  slug: taiga-plans-pricing
random_paper: 38
rate_limits:
- limit_count: 2
  name: Taiga Rate Limits
  slug: taiga-rate-limits
rules:
- authorship: generated
  effective_rule_count: 85
  extends:
  - spectral:oas
  name: Taiga API Rules
  rule_count: 44
  severity_counts:
    error: 42
    hint: 0
    info: 1
    warn: 1
  slug: taiga-rules
score:
  band: developing
  composite: 40.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.77
      facet: regulatory
      mean: 15.1
      score: 26.9
      weight: 0.15
    base: 38.91
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 40.68
  coverage:
    artifact_dirs: 25
    catalog_earned: 67.8
    catalog_earned_first_party: 0.0
    catalog_gap: 47.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.1
  facets:
    access_clarity: 51.1
    contract_governance: 22.0
    contract_quality: 30.1
    developer_ergonomics: 39.0
    discoverability: 73.2
    operational_transparency: 26.2
  previous_composite: 40.6
  provenance:
    conformance: derived
    contracts:
      callable: 100.0
      derived: 1
      marker_coverage: 100.0
      total: 1
    mcp: unknown
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 26.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/taiga/taiga-2026-06-20T194855.png
security:
- kind: domain-security
  name: Taiga Domain Security
  slug: taiga-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Taiga Vulnerability Disclosure
  slug: taiga-vulnerability-disclosure
  summary_line: no policy recorded
- kind: trust-center
  name: Taiga Trust Center
  slug: taiga-trust-center
  summary_line: SOC 2, ISO 27001, PCI DSS
skill_count: 1
skills:
- name: taiga-create-application-token
  slug: taiga-create-application-token
  url: https://artifacts.apis.io/taiga/skills/taiga-create-application-token.md
slug: taiga
tags:
- Agile
- Project Management
- Scrum
- Kanban
- Issue Tracking
- Open Source
- Sprints
- User Stories
- Epic
- Task
website: https://taiga.io
---
