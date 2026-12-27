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
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: false
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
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
    protected_resource_metadata: verified
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 35.2
  scored_at: '2026-12-26'
api_count: 2
apis:
- description: REST API for mcptask platform providing task queue and AI coding agent operations.
  name: mcptask API
  slug: mcptask-api
- description: 'WorkVector s.r.o. API as documented publicly: 26 operations. Contract generated from the documentation by API Evangelist (2026-11-18); not the provider''s own document.'
  name: WorkVector s.r.o. API
  slug: mcptask-online-api
artifact_total: 12
common:
- group: commercial
  href: https://artifacts.apis.io/mcptask-online/plans/mcptask-online-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/mcptask-online-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/mcptask-online/rules/mcptask-online-rules.yml
  title: ''
  type: Spectral
  url: rules/mcptask-online-rules.yml
- group: design
  href: https://artifacts.apis.io/mcptask-online/json-ld/mcptask-online-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/mcptask-online-context.jsonld
- group: design
  href: https://artifacts.apis.io/mcptask-online/vocabulary/mcptask-online-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/mcptask-online-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/mcptask-online/data-model/mcptask-online-data-model.yml
  title: ''
  type: DataModel
  url: data-model/mcptask-online-data-model.yml
- group: design
  href: https://artifacts.apis.io/mcptask-online/conformance/mcptask-online-conformance.yml
  title: ''
  type: Conformance
  url: conformance/mcptask-online-conformance.yml
- group: agent
  href: https://artifacts.apis.io/mcptask-online/llms/mcptask-online-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/mcptask-online-llms.txt
- group: agent
  href: https://artifacts.apis.io/mcptask-online/well-known/mcptask-online-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/mcptask-online-well-known.yml
- group: other
  href: https://artifacts.apis.io/mcptask-online/hosts/mcptask-online-hosts.yml
  title: ''
  type: Hosts
  url: hosts/mcptask-online-hosts.yml
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://mcptask.online/privacy?language=cs
- group: commercial
  title: ''
  type: Pricing
  url: https://mcptask.online/pricing
- group: start
  title: ''
  type: DeveloperPortal
  url: https://mcptask.online/integrations/developers
- group: operate
  title: ''
  type: ChangeLog
  url: https://github.com/jchsoft/mcptask-releases/releases/tag/v0.3.9
- group: company
  title: ''
  type: Blog
  url: https://mcptask.online/blog/scope-creep?language=cs
- group: auth
  href: https://artifacts.apis.io/mcptask-online/security/mcptask-online-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/mcptask-online-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://mcptask.online/
coverage:
  checked: '2026-11-18'
  detail: The provider's REST API documentation is publicly accessible but no machine‑readable OpenAPI spec is published.
  evidence:
  - status: 200
    url: https://mcptask.online/api/docs?language=en
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-18'
description: WorkVector s.r.o. provides AI developer services for companies, offering AI‑generated code to solve tasks, with a free 30‑day trial and paid plans. The platform automates coding, PR creation, and testing, targeting software development teams in Czech Republic and beyond. It integrates with GitHub, supports multiple languages, and emphasizes rapid delivery and quality assurance.
image: https://mcptask.online/assets/ogg_image_cs@2x-03dadc07bd8deba33ce0cf86726ea8729e6414db420e1c9291f1839dea9c35e4.jpg
json_schemas:
- name: GetApiAccountEventsIdResponse
  property_count: 19
  slug: mcptask-online-get-api-account-events-id-response
- name: GetApiAccountUsersIdResponse
  property_count: 7
  slug: mcptask-online-get-api-account-users-id-response
- name: GetApiAccountUsersIdTimeStatusResponse
  property_count: 6
  slug: mcptask-online-get-api-account-users-id-time-status-response
- name: GetApiAccountUsersIdWorkerTrackingResponse
  property_count: 7
  slug: mcptask-online-get-api-account-users-id-worker-tracking-response
- name: PostApiAccountBugReportsRequest
  property_count: 14
  slug: mcptask-online-post-api-account-bug-reports-request
- name: PostApiAccountPiecesRequest
  property_count: 14
  slug: mcptask-online-post-api-account-pieces-request
jsonld:
- class_count: 30
  name: Mcptask Online Context
  property_count: 88
  slug: mcptask-online-context
layout: provider
modified: '2026-11-18'
name: WorkVector s.r.o.
nav: Providers
network: true
overview: 'WorkVector s.r.o. is listed with 2 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Artificial Intelligence, Developer Tools, Automation, Czech Republic, and Software-as-a-Service.


  The WorkVector s.r.o. catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  WorkVector s.r.o.''s developer surface includes pricing, changelog, engineering blog, and 13 more developer resources.'
plans:
- name: WorkVector s.r.o. Plans Pricing
  plan_count: 3
  slug: mcptask-online-plans-pricing
random_paper: 5
rules:
- authorship: generated
  effective_rule_count: 87
  extends:
  - spectral:oas
  name: WorkVector s.r.o. API Rules
  rule_count: 46
  severity_counts:
    error: 37
    hint: 0
    info: 1
    warn: 8
  slug: mcptask-online-rules
score:
  band: thin
  composite: 30.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.14
      facet: regulatory
      mean: 15.1
      score: 16.0
      weight: 0.15
    base: 30.08
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 30.21
  coverage:
    artifact_dirs: 20
    catalog_earned: 69.8
    catalog_earned_first_party: 12.0
    catalog_gap: 45.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 42.6
    contract_governance: 35.6
    contract_quality: 26.7
    developer_ergonomics: 11.6
    discoverability: 64.3
    operational_transparency: 14.3
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - czech-republic
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
  previous_composite: 30.2
  provenance:
    conformance: first-party
    contracts:
      callable: 0.0
      derived: 1
      marker_coverage: 100.0
      total: 1
    mcp: derived
  regulatory:
    applies: true
    jurisdictions:
    - jurisdiction: EU
      standard: gdpr
    jurisdictions_satisfied: 1
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 16.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/mcptask-online/mcptask-online-2026-12-08T230515.png
security:
- kind: domain-security
  name: WorkVector s.r.o. Domain Security
  slug: mcptask-online-domain-security
  summary_line: TLSv1.2 · HSTS · DMARC
slug: mcptask-online
tags:
- Artificial Intelligence
- Developer Tools
- Automation
- Czech Republic
- Software-as-a-Service
website: https://mcptask.online/
---
