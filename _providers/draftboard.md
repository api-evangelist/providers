---
access_model:
  confidence: low
  label: Freemium · Requires approval
  onboarding: approval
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
api_count: 2
apis:
- description: API reference for Draftboard, providing endpoints for network mapping and introductions.
  name: Draftboard API
  slug: draftboard-api-2
- description: Draftboard API as documented publicly. Contract generated from the documentation by API Evangelist (2026-11-29); not the provider's own document.
  name: Draftboard API
  slug: draftboard-api
artifact_total: 12
common:
- group: commercial
  href: https://artifacts.apis.io/draftboard/plans/draftboard-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/draftboard-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/draftboard/rules/draftboard-rules.yml
  title: ''
  type: Spectral
  url: rules/draftboard-rules.yml
- group: design
  href: https://artifacts.apis.io/draftboard/json-ld/draftboard-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/draftboard-context.jsonld
- group: design
  href: https://artifacts.apis.io/draftboard/vocabulary/draftboard-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/draftboard-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/draftboard/data-model/draftboard-data-model.yml
  title: ''
  type: DataModel
  url: data-model/draftboard-data-model.yml
- group: design
  href: https://artifacts.apis.io/draftboard/conformance/draftboard-conformance.yml
  title: ''
  type: Conformance
  url: conformance/draftboard-conformance.yml
- group: agent
  href: https://artifacts.apis.io/draftboard/llms/draftboard-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/draftboard-llms.txt
- group: other
  href: https://artifacts.apis.io/draftboard/hosts/draftboard-hosts.yml
  title: ''
  type: Hosts
  url: hosts/draftboard-hosts.yml
- group: other
  href: https://artifacts.apis.io/draftboard/vendors/draftboard-vendors.yml
  title: ''
  type: Vendors
  url: vendors/draftboard-vendors.yml
- group: start
  title: ''
  type: Login
  url: https://intros.draftboard.com/login
- group: company
  title: ''
  type: Blog
  url: https://www.draftboard.com/blog
- group: auth
  href: https://artifacts.apis.io/draftboard/security/draftboard-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/draftboard-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.draftboard.com/
- group: docs
  title: ''
  type: APIReference
  url: https://intros.draftboard.com/api
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.draftboard.com/terms-of-service
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.draftboard.com/privacy-policy
coverage:
  detail: No OpenAPI, AsyncAPI, GraphQL, or other machine‑readable contract was found despite probing known API hosts.
  evidence:
  - status: 0
    url: https://api.draftboard.com/openapi.json
  - status: 0
    url: https://api.draftboard.com/openapi.yaml
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-29'
description: Draftboard provides a warm introduction platform that maps and scores network connections to help agencies, founders, sales teams, and partners identify the best paths for introductions. Users can upload target lists or let Draftboard build them, and the service automatically maps relationships without requiring extensions, CSV uploads, or group joins. The platform emphasizes ease of use, free trials, and flexible cancellation, aiming to streamline outreach and partnership building across various business contexts.
image: https://www.draftboard.com/og-image.png
json_schemas:
- name: GetApiV1IntegrationConnectorsResponse
  property_count: 2
  slug: draftboard-get-api-v1-integration-connectors-response
- name: GetApiV1IntegrationMeResponse
  property_count: 3
  slug: draftboard-get-api-v1-integration-me-response
- name: GetApiV1IntegrationPoolResponse
  property_count: 5
  slug: draftboard-get-api-v1-integration-pool-response
- name: GetApiV1IntegrationSupportersResponse
  property_count: 5
  slug: draftboard-get-api-v1-integration-supporters-response
- name: GetApiV1IntegrationTargetsResolveResponse
  property_count: 3
  slug: draftboard-get-api-v1-integration-targets-resolve-response
- name: GetApiV1IntegrationTargetsResponse
  property_count: 5
  slug: draftboard-get-api-v1-integration-targets-response
jsonld:
- class_count: 36
  name: Draftboard Context
  property_count: 42
  slug: draftboard-context
layout: provider
modified: '2026-11-29'
name: Draftboard
nav: Providers
network: true
overview: 'Draftboard is listed with 2 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Warm Introductions, Sales Enablement, Network-Mapping, and B2B.


  The Draftboard catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Draftboard''s developer surface includes engineering blog, API reference, and 14 more developer resources.'
plans:
- name: Draftboard Plans Pricing
  plan_count: 2
  slug: draftboard-plans-pricing
random_paper: 9
rules:
- authorship: generated
  effective_rule_count: 80
  extends:
  - spectral:oas
  name: Draftboard API Rules
  rule_count: 39
  severity_counts:
    error: 37
    hint: 0
    info: 1
    warn: 1
  slug: draftboard-rules
score:
  band: thin
  composite: 27.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.21
      facet: regulatory
      mean: 15.1
      score: 16.5
      weight: 0.15
    base: 27.1
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 27.31
  coverage:
    artifact_dirs: 20
    catalog_earned: 65.8
    catalog_earned_first_party: 8.0
    catalog_gap: 49.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 44.7
    contract_governance: 22.0
    contract_quality: 28.9
    developer_ergonomics: 9.3
    discoverability: 64.3
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 27.3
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
    score: 16.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Draftboard Domain Security
  slug: draftboard-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: draftboard
tags:
- Company
- Warm Introductions
- Sales Enablement
- Network-Mapping
- B2B
- Software-as-a-Service
website: https://www.draftboard.com/
---
