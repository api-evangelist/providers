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
  band: agent-native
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
    idempotency: verified
    markdown_negotiation: true
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: paginated
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: verified
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: true
    well_known_catalog: false
  schema_version: '0.2'
  score: 43.5
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 2
  human_in_the_loop: 0
  name: MoveKit Agentic Access
  operation_count: 10
  slug: movekit-com-agentic-access
  summary_line: 10 operations · 2 acting
api_count: 1
apis:
- baseURL: https://api.movekit.com/v1
  baseurl_source: declared
  description: Read purchase rights and request and download limits.
  name: MoveKit Account API
  slug: movekit-com-account-api
- baseURL: https://api.movekit.com/v1
  baseurl_source: declared
  description: Create download links and import owned files.
  name: MoveKit Deliveries API
  slug: movekit-com-deliveries-api
- baseURL: https://api.movekit.com/v1
  baseurl_source: declared
  description: Browse exercises and read owned metadata.
  name: MoveKit Exercises API
  slug: movekit-com-exercises-api
- baseURL: https://api.movekit.com/v1
  baseurl_source: declared
  description: Find accepted exercise filter values.
  name: MoveKit Taxonomies API
  slug: movekit-com-taxonomies-api
artifact_total: 17
common:
- group: agent
  href: https://artifacts.apis.io/movekit-com/agentic-access/movekit-com-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/movekit-com-agentic-access.yml
- group: commercial
  href: https://artifacts.apis.io/movekit-com/plans/movekit-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/movekit-com-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/movekit-com/rules/movekit-com-rules.yml
  title: ''
  type: Spectral
  url: rules/movekit-com-rules.yml
- group: design
  href: https://artifacts.apis.io/movekit-com/json-ld/movekit-com-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/movekit-com-context.jsonld
- group: design
  href: https://artifacts.apis.io/movekit-com/vocabulary/movekit-com-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/movekit-com-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/movekit-com/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/movekit-com/data-model/movekit-com-data-model.yml
  title: ''
  type: DataModel
  url: data-model/movekit-com-data-model.yml
- group: design
  href: https://artifacts.apis.io/movekit-com/conventions/movekit-com-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/movekit-com-conventions.yml
- group: design
  href: https://artifacts.apis.io/movekit-com/conventions/movekit-com-conventions.yml
  title: ''
  type: Conventions
  url: conventions/movekit-com-conventions.yml
- group: auth
  href: https://artifacts.apis.io/movekit-com/authentication/movekit-com-authentication.yml
  title: ''
  type: Authentication
  url: authentication/movekit-com-authentication.yml
- group: design
  href: https://artifacts.apis.io/movekit-com/errors/movekit-com-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/movekit-com-problem-types.yml
- group: design
  href: https://artifacts.apis.io/movekit-com/conformance/movekit-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/movekit-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/movekit-com/llms/movekit-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/movekit-com-llms.txt
- group: other
  href: https://artifacts.apis.io/movekit-com/hosts/movekit-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/movekit-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/movekit-com/vendors/movekit-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/movekit-com-vendors.yml
- group: build
  href: https://artifacts.apis.io/movekit-com/packages/movekit-com-packages.yml
  title: ''
  type: SDKs
  url: packages/movekit-com-packages.yml
- group: build
  href: https://artifacts.apis.io/movekit-com/packages/movekit-com-packages.yml
  title: ''
  type: Packages
  url: packages/movekit-com-packages.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://movekit.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://movekit.com/privacy
- group: commercial
  title: ''
  type: Pricing
  url: https://movekit.com/pricing
- group: start
  title: ''
  type: Login
  url: https://movekit.com/sign-in
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/movekit-dev
- group: company
  title: ''
  type: Blog
  url: https://movekit.com/blog
- group: start
  title: ''
  type: GettingStarted
  url: https://movekit.com/docs/quickstart
- group: auth
  href: https://artifacts.apis.io/movekit-com/security/movekit-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/movekit-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://movekit.com
- group: docs
  title: ''
  type: Documentation
  url: https://movekit.com/docs
created: '2026-12-09'
description: MoveKit provides a library of 697 looping 3D exercise animations for fitness apps, trainers, and creators. Each animation is delivered as a high‑resolution MP4 clip with accompanying metadata in JSON and CSV, covering muscles, equipment, difficulty, and usage guidelines. Customers can purchase individual exercises or bundled packs under a commercial license that permits use in apps, websites, courses, and ads without attribution. The platform offers a free sample, detailed licensing terms, and pricing per country, supporting developers to integrate premium workout assets quickly.
image: https://movekit.com/blog/exercise-animations-hero-1600.webp
json_schemas:
- name: BatchDeliveryRequest
  property_count: 1
  slug: movekit-com-batch-delivery-request
- name: DeliveryListResponse
  property_count: 2
  slug: movekit-com-delivery-list-response
- name: EmbedListResponse
  property_count: 3
  slug: movekit-com-embed-list-response
- name: EmbedRotationResponse
  property_count: 2
  slug: movekit-com-embed-rotation-response
- name: EntitlementsResponse
  property_count: 2
  slug: movekit-com-entitlements-response
- name: ExerciseListResponse
  property_count: 3
  slug: movekit-com-exercise-list-response
jsonld:
- class_count: 36
  name: Movekit Com Context
  property_count: 75
  slug: movekit-com-context
layout: provider
modified: '2026-12-09'
name: MoveKit
nav: Providers
network: true
overview: 'MoveKit publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 4 APIs, including Account API, Deliveries API, Exercises API, and 1 more. Tagged areas include Company, Fitness, Animation, and 3D.


  The MoveKit catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  MoveKit''s developer surface includes authentication, pricing, engineering blog, getting-started guide, documentation, and 22 more developer resources.'
plans:
- name: MoveKit Plans Pricing
  plan_count: 8
  slug: movekit-com-plans-pricing
random_paper: 11
rules:
- authorship: generated
  effective_rule_count: 109
  extends:
  - spectral:oas
  name: MoveKit API Rules
  rule_count: 68
  severity_counts:
    error: 58
    hint: 0
    info: 4
    warn: 6
  slug: movekit-com-rules
score:
  band: developing
  composite: 49.3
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
    base: 49.45
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 49.29
  coverage:
    artifact_dirs: 23
    catalog_earned: 69.8
    catalog_earned_first_party: 12.0
    catalog_gap: 45.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 61.7
    contract_governance: 22.0
    contract_quality: 74.8
    developer_ergonomics: 43.6
    discoverability: 64.3
    operational_transparency: 4.8
  previous_composite: 49.3
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 4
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
  name: MoveKit Authentication
  slug: movekit-com-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: MoveKit Domain Security
  slug: movekit-com-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 1
skills:
- name: movekit-com-deliveries-download
  slug: movekit-com-deliveries-download
  url: https://artifacts.apis.io/movekit-com/skills/movekit-com-deliveries-download.md
slug: movekit-com
tags:
- Company
- Fitness
- Animation
- 3D
website: https://movekit.com
---
