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
    agent_skills: false
    agentic_access: false
    agentic_commerce: false
    auth_clarity: bearer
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
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 16.9
  scored_at: '2026-12-26'
api_count: 2
apis:
- description: REST API for programmatic access to projects, sprints, and issues.
  name: SprintFlint API
  slug: sprintflint-api
- description: 'SprintFlint API as documented publicly: 30 operations. Contract generated from the documentation by API Evangelist (2026-11-25); not the provider''s own document.'
  name: SprintFlint API
  slug: sprintflint-com-api
artifact_total: 12
common:
- group: other
  href: https://artifacts.apis.io/sprintflint-com/capabilities/sprintflint-com-capability-edges.yml
  title: SprintFlint Business Capability Map
  type: CapabilityMap
  url: capabilities/sprintflint-com-capability-edges.yml
- group: commercial
  href: https://artifacts.apis.io/sprintflint-com/plans/sprintflint-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/sprintflint-com-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/sprintflint-com/rules/sprintflint-com-rules.yml
  title: ''
  type: Spectral
  url: rules/sprintflint-com-rules.yml
- group: design
  href: https://artifacts.apis.io/sprintflint-com/json-ld/sprintflint-com-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/sprintflint-com-context.jsonld
- group: design
  href: https://artifacts.apis.io/sprintflint-com/vocabulary/sprintflint-com-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/sprintflint-com-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/sprintflint-com/data-model/sprintflint-com-data-model.yml
  title: ''
  type: DataModel
  url: data-model/sprintflint-com-data-model.yml
- group: auth
  title: ''
  type: Compliance
  url: https://sprintflint.com/privacy
- group: design
  href: https://artifacts.apis.io/sprintflint-com/conformance/sprintflint-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/sprintflint-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/sprintflint-com/llms/sprintflint-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/sprintflint-com-llms.txt
- group: other
  href: https://artifacts.apis.io/sprintflint-com/hosts/sprintflint-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/sprintflint-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/sprintflint-com/vendors/sprintflint-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/sprintflint-com-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://sprintflint.com/terms
- group: operate
  title: ''
  type: Roadmap
  url: https://sprintflint.com/roadmap
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://sprintflint.com/privacy
- group: commercial
  title: ''
  type: Pricing
  url: https://sprintflint.com/pricing
- group: company
  title: ''
  type: Newsroom
  url: https://sprintflint.com/press
- group: docs
  title: ''
  type: Documentation
  url: https://sprintflint.com/docs
- group: company
  title: ''
  type: Blog
  url: https://sprintflint.com/blog
- group: start
  title: ''
  type: GettingStarted
  url: https://sprintflint.com/docs/getting-started
- group: docs
  title: ''
  type: APIReference
  url: https://sprintflint.com/llms.txt
- group: auth
  href: https://artifacts.apis.io/sprintflint-com/security/sprintflint-com-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/sprintflint-com-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/sprintflint-com/security/sprintflint-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/sprintflint-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://sprintflint.com/
coverage:
  checked: '2026-11-25'
  detail: API documentation page lists an API but provides no OpenAPI or other machine‑readable contract.
  evidence:
  - status: 200
    url: https://sprintflint.com/docs/api
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-25'
description: SprintFlint provides a simple sprint ticketing platform that helps agile teams meet deadlines with velocity analytics, real-time collaboration, and AI‑powered user story generation. It offers features such as sprint planning, backlog management, task tracking, and integrated analytics to improve team productivity and delivery speed.
image: https://sprintflint.com/og-image-v6.png
json_schemas:
- name: GetApiV1ProjectsResponse
  property_count: 1
  slug: sprintflint-com-get-api-v1-projects-response
- name: PatchApiV1Projects1Sprints1IssuesIssueidRequest
  property_count: 1
  slug: sprintflint-com-patch-api-v1-projects1-sprints1-issues-issueid-request
- name: PostApiV1Projects1Sprints1IssuesIssueidCommentsRequest
  property_count: 1
  slug: sprintflint-com-post-api-v1-projects1-sprints1-issues-issueid-comments-request
- name: PostApiV1Projects1Sprints1IssuesRequest
  property_count: 1
  slug: sprintflint-com-post-api-v1-projects1-sprints1-issues-request
- name: PutApiV1Projects1Sprints1IssuesIssueidRequest
  property_count: 1
  slug: sprintflint-com-put-api-v1-projects1-sprints1-issues-issueid-request
jsonld:
- class_count: 5
  name: Sprintflint Com Context
  property_count: 4
  slug: sprintflint-com-context
layout: provider
modified: '2026-11-25'
name: SprintFlint
nav: Providers
network: true
overview: 'SprintFlint is listed with 2 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Agile, Sprint Management, Software-as-a-Service, and Project Management.


  The SprintFlint catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  SprintFlint''s developer surface includes pricing, documentation, engineering blog, getting-started guide, API reference, and 18 more developer resources.'
plans:
- name: SprintFlint Plans Pricing
  plan_count: 3
  slug: sprintflint-com-plans-pricing
random_paper: 17
rules:
- authorship: generated
  effective_rule_count: 80
  extends:
  - spectral:oas
  name: SprintFlint API Rules
  rule_count: 39
  severity_counts:
    error: 37
    hint: 0
    info: 1
    warn: 1
  slug: sprintflint-com-rules
score:
  band: thin
  composite: 35.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.74
      facet: regulatory
      mean: 15.1
      score: 20.0
      weight: 0.15
    base: 34.97
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 35.71
  coverage:
    artifact_dirs: 21
    catalog_earned: 66.8
    catalog_earned_first_party: 12.0
    catalog_gap: 48.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 63.8
    contract_governance: 22.0
    contract_quality: 25.2
    developer_ergonomics: 30.2
    discoverability: 66.1
    operational_transparency: 4.8
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 35.7
  provenance:
    conformance: derived
    contracts:
      callable: 0.0
      derived: 1
      marker_coverage: 100.0
      total: 1
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 20.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: SprintFlint Domain Security
  slug: sprintflint-com-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: trust-center
  name: SprintFlint Trust Center
  slug: sprintflint-com-trust-center
  summary_line: PCI DSS, GDPR
slug: sprintflint-com
tags:
- Company
- Agile
- Sprint Management
- Software-as-a-Service
- Project Management
website: https://sprintflint.com/
---
