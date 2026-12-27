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
    agent_skills: false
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
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 12.7
  scored_at: '2026-12-26'
api_count: 1
apis:
- baseURL: https://api.levelfour.ai
  baseurl_source: declared
  description: 'LevelFour API as documented publicly: 50 operations. Contract generated from the documentation by API Evangelist (2026-11-15); not the provider''s own document.'
  name: LevelFour API
  slug: levelfour-ai-api
artifact_total: 11
common:
- group: other
  href: https://artifacts.apis.io/levelfour-ai/capabilities/levelfour-ai-capability-edges.yml
  title: LevelFour Business Capability Map
  type: CapabilityMap
  url: capabilities/levelfour-ai-capability-edges.yml
- group: commercial
  href: https://artifacts.apis.io/levelfour-ai/plans/levelfour-ai-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/levelfour-ai-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/levelfour-ai/rules/levelfour-ai-rules.yml
  title: ''
  type: Spectral
  url: rules/levelfour-ai-rules.yml
- group: design
  href: https://artifacts.apis.io/levelfour-ai/json-ld/levelfour-ai-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/levelfour-ai-context.jsonld
- group: design
  href: https://artifacts.apis.io/levelfour-ai/vocabulary/levelfour-ai-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/levelfour-ai-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/levelfour-ai/data-model/levelfour-ai-data-model.yml
  title: ''
  type: DataModel
  url: data-model/levelfour-ai-data-model.yml
- group: design
  href: https://artifacts.apis.io/levelfour-ai/conventions/levelfour-ai-conventions.yml
  title: ''
  type: Conventions
  url: conventions/levelfour-ai-conventions.yml
- group: design
  href: https://artifacts.apis.io/levelfour-ai/conformance/levelfour-ai-conformance.yml
  title: ''
  type: Conformance
  url: conformance/levelfour-ai-conformance.yml
- group: agent
  href: https://artifacts.apis.io/levelfour-ai/llms/levelfour-ai-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/levelfour-ai-llms.txt
- group: other
  href: https://artifacts.apis.io/levelfour-ai/hosts/levelfour-ai-hosts.yml
  title: ''
  type: Hosts
  url: hosts/levelfour-ai-hosts.yml
- group: other
  href: https://artifacts.apis.io/levelfour-ai/vendors/levelfour-ai-vendors.yml
  title: ''
  type: Vendors
  url: vendors/levelfour-ai-vendors.yml
- group: start
  title: ''
  type: SignUp
  url: https://levelfour.ai/sign-up
- group: auth
  href: https://artifacts.apis.io/levelfour-ai/security/levelfour-ai-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/levelfour-ai-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://levelfour.ai/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.levelfour.ai/
- group: docs
  title: ''
  type: APIReference
  url: https://docs.levelfour.ai/api-quickstart
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.levelfour.ai/quickstart
- group: commercial
  title: ''
  type: Pricing
  url: https://levelfour.ai/pricing
- group: company
  title: ''
  type: Blog
  url: https://levelfour.ai/blog
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/LevelFourAI
coverage:
  checked: '2026-11-15'
  detail: Home page renders via Next.js with no static OpenAPI spec, only HTML/JS.
  evidence:
  - status: 200
    url: https://levelfour.ai
  reason: js-rendered-docs
  state: unreadable
created: '2026-11-15'
description: LevelFour provides a FinOps platform that helps organizations reduce cloud, SaaS, and AI spend by automatically identifying savings, applying them via pull requests or direct changes, and charging only a success fee on actual savings. The platform integrates with major cloud providers, CI/CD tools, and version‑control systems, offering dashboards, alerts, and APIs for cost governance, visibility, and automation across multi‑cloud environments.
image: https://levelfour.ai/assets/og-image.f303783a.png
json_schemas:
- name: GetApiV1AuthWhoamiResponse
  property_count: 9
  slug: levelfour-ai-get-api-v1-auth-whoami-response
- name: PatchApiV1CostAlertsAlertIdRequest
  property_count: 1
  slug: levelfour-ai-patch-api-v1-cost-alerts-alert-id-request
- name: PostApiV1CostAlertsRequest
  property_count: 4
  slug: levelfour-ai-post-api-v1-cost-alerts-request
- name: PostApiV1RecommendationsRec1234ExecutionRequestRequest
  property_count: 1
  slug: levelfour-ai-post-api-v1-recommendations-rec1234-execution-request-request
- name: PostApiV1RecommendationsRec1234RejectionFeedbackRequest
  property_count: 2
  slug: levelfour-ai-post-api-v1-recommendations-rec1234-rejection-feedback-request
- name: PostApiV1RecommendationsRec1234ResourceSelectionRequest
  property_count: 1
  slug: levelfour-ai-post-api-v1-recommendations-rec1234-resource-selection-request
jsonld:
- class_count: 6
  name: Levelfour Ai Context
  property_count: 8
  slug: levelfour-ai-context
layout: provider
modified: '2026-11-15'
name: LevelFour
nav: Providers
network: true
overview: 'LevelFour is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, FinOps, Cloud, Software-as-a-Service, and Artificial Intelligence.


  The LevelFour catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  LevelFour''s developer surface includes signup flow, documentation, API reference, getting-started guide, pricing, engineering blog, and 14 more developer resources.'
plans:
- name: LevelFour Plans Pricing
  plan_count: 3
  slug: levelfour-ai-plans-pricing
random_paper: 27
rules:
- authorship: generated
  effective_rule_count: 84
  extends:
  - spectral:oas
  name: LevelFour API Rules
  rule_count: 43
  severity_counts:
    error: 40
    hint: 0
    info: 1
    warn: 2
  slug: levelfour-ai-rules
score:
  band: thin
  composite: 31.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.31
      facet: regulatory
      mean: 15.1
      score: 6.4
      weight: 0.15
    base: 32.36
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 31.06
  coverage:
    artifact_dirs: 22
    catalog_earned: 71.8
    catalog_earned_first_party: 12.0
    catalog_gap: 43.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 44.7
    contract_governance: 22.0
    contract_quality: 27.2
    developer_ergonomics: 30.2
    discoverability: 73.2
    operational_transparency: 4.8
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 31.1
  provenance:
    conformance: derived
    contracts:
      callable: 100.0
      derived: 1
      marker_coverage: 100.0
      total: 1
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 6.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/levelfour-ai/levelfour-ai-2026-12-08T224506.png
security:
- kind: domain-security
  name: LevelFour Domain Security
  slug: levelfour-ai-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: levelfour-ai
tags:
- Company
- FinOps
- Cloud
- Software-as-a-Service
- Artificial Intelligence
- Cost Management
website: https://levelfour.ai/
---
