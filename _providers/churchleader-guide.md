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
    mcp_registry_listing: hosted
    mcp_server: documented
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
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 18.5
  scored_at: '2026-12-26'
api_count: 2
apis:
- description: API documented at the Guides page, providing access to guide resources.
  name: Church Leader Guide API
  slug: church-leader-guide-api
- description: 'Church Leader Guide API as documented publicly: 1 operations. Contract generated from the documentation by API Evangelist (2026-11-03); not the provider''s own document.'
  name: Church Leader Guide API
  slug: churchleader-guide-api
artifact_total: 9
common:
- group: commercial
  href: https://artifacts.apis.io/churchleader-guide/plans/churchleader-guide-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/churchleader-guide-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/churchleader-guide/rules/churchleader-guide-rules.yml
  title: ''
  type: Spectral
  url: rules/churchleader-guide-rules.yml
- group: design
  href: https://artifacts.apis.io/churchleader-guide/json-ld/churchleader-guide-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/churchleader-guide-context.jsonld
- group: design
  href: https://artifacts.apis.io/churchleader-guide/vocabulary/churchleader-guide-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/churchleader-guide-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/churchleader-guide/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/churchleader-guide/data-model/churchleader-guide-data-model.yml
  title: ''
  type: DataModel
  url: data-model/churchleader-guide-data-model.yml
- group: design
  href: https://artifacts.apis.io/churchleader-guide/conformance/churchleader-guide-conformance.yml
  title: ''
  type: Conformance
  url: conformance/churchleader-guide-conformance.yml
- group: agent
  href: https://artifacts.apis.io/churchleader-guide/llms/churchleader-guide-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/churchleader-guide-llms.txt
- group: build
  href: https://artifacts.apis.io/churchleader-guide/mcp/churchleader-guide-tool-crosswalk.yml
  title: ''
  type: ToolCrosswalk
  url: mcp/churchleader-guide-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/churchleader-guide/mcp/churchleader-guide-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/churchleader-guide-mcp.yml
- group: other
  href: https://artifacts.apis.io/churchleader-guide/hosts/churchleader-guide-hosts.yml
  title: ''
  type: Hosts
  url: hosts/churchleader-guide-hosts.yml
- group: other
  href: https://artifacts.apis.io/churchleader-guide/vendors/churchleader-guide-vendors.yml
  title: ''
  type: Vendors
  url: vendors/churchleader-guide-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://churchleader.guide/terms
- group: operate
  title: ''
  type: Support
  url: https://churchleader.guide/help
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://churchleader.guide/privacy
- group: docs
  title: ''
  type: Documentation
  url: https://churchleader.guide/guides
- group: docs
  title: ''
  type: APIReference
  url: https://churchleader.guide/llms.txt
- group: auth
  href: https://artifacts.apis.io/churchleader-guide/security/churchleader-guide-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/churchleader-guide-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://churchleader.guide/
- group: commercial
  href: https://artifacts.apis.io/churchleader-guide/terms/churchleader-guide-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/churchleader-guide-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/churchleader-guide/privacy/churchleader-guide-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/churchleader-guide-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/churchleader-guide/eligibility/churchleader-guide-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/churchleader-guide-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/churchleader-guide/data-license/churchleader-guide-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/churchleader-guide-data-license.yml
coverage:
  checked: '2026-11-04'
  detail: OpenAPI document at https://churchleader.guide/openapi.json describes a different product (bicycle.guide) and does not belong to Church Leader Guide.
  evidence:
  - status: 200
    url: https://churchleader.guide/openapi.json
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-03'
description: Church Leader Guide provides ministry training resources that cover leading an organization, including volunteers, money, staff, growth, and the weight of a congregation's trust. It offers guides, books, and tools to help church leaders develop effective strategies and deepen their impact within their communities.
image: https://churchleader.guide/opengraph-image-1oy18k?29435694197f5727
json_schemas:
- name: GetApiV1GuidesResponse
  property_count: 3
  slug: churchleader-guide-get-api-v1-guides-response
jsonld:
- class_count: 1
  name: Churchleader Guide Context
  property_count: 0
  slug: churchleader-guide-context
layout: provider
mcp_servers:
- description: Remote MCP server at churchleader.guide.
  name: Church Leader Guide MCP Server
  slug: churchleader-guide-mcp-yml
modified: '2026-11-03'
name: Church Leader Guide
nav: Providers
network: true
overview: 'Church Leader Guide is listed with 2 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Church, Leadership, Ministry, Training, and Community.


  The Church Leader Guide catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Church Leader Guide''s developer surface includes support, documentation, API reference, and 20 more developer resources.'
plans:
- name: Church Leader Guide Plans Pricing
  plan_count: 3
  slug: churchleader-guide-plans-pricing
random_paper: 29
rules:
- authorship: generated
  effective_rule_count: 78
  extends:
  - spectral:oas
  name: Church Leader Guide API Rules
  rule_count: 37
  severity_counts:
    error: 35
    hint: 0
    info: 1
    warn: 1
  slug: churchleader-guide-rules
score:
  band: thin
  composite: 26.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.68
      facet: regulatory
      mean: 15.1
      score: 10.6
      weight: 0.15
    base: 27.61
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 26.94
  coverage:
    artifact_dirs: 23
    catalog_earned: 60.2
    catalog_earned_first_party: 12.0
    catalog_gap: 54.9
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 46.8
    contract_governance: 22.0
    contract_quality: 19.6
    developer_ergonomics: 20.2
    discoverability: 66.7
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 26.9
  provenance:
    conformance: derived
    contracts:
      callable: 0.0
      derived: 1
      marker_coverage: 100.0
      total: 1
    mcp: first-party
    skills: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 10.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/churchleader-guide/churchleader-guide-2026-12-08T200029.png
security:
- kind: domain-security
  name: Church Leader Guide Domain Security
  slug: churchleader-guide-domain-security
  summary_line: TLSv1.3 · HSTS
skill_count: 1
skills:
- name: list-guides
  slug: churchleader-guide-list-guides
  url: https://artifacts.apis.io/churchleader-guide/skills/churchleader-guide-list-guides.md
slug: churchleader-guide
tags:
- Church
- Leadership
- Ministry
- Training
- Community
website: https://churchleader.guide/
---
