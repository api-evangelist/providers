---
access_model:
  confidence: medium
  label: Freemium
  onboarding: unknown
  pricing: freemium
  public: false
  source:
  - plans
  - authentication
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
    event_surface_described: verified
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
  score: 19.4
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: 'SemanticHub API as documented publicly: 1 operations. Contract generated from the documentation by API Evangelist (2026-11-24); not the provider''s own document.'
  name: SemanticHub API
  slug: semantichub-app-api
artifact_total: 8
asyncapis:
- description: ''
  name: Semantichub App Webhooks
  slug: semantichub-app-webhooks
common:
- group: commercial
  href: https://artifacts.apis.io/semantichub-app/plans/semantichub-app-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/semantichub-app-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/semantichub-app/rules/semantichub-app-rules.yml
  title: ''
  type: Spectral
  url: rules/semantichub-app-rules.yml
- group: design
  href: https://artifacts.apis.io/semantichub-app/json-ld/semantichub-app-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/semantichub-app-context.jsonld
- group: design
  href: https://artifacts.apis.io/semantichub-app/vocabulary/semantichub-app-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/semantichub-app-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/semantichub-app/asyncapi/semantichub-app-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/semantichub-app-webhooks.yml
- group: design
  href: https://artifacts.apis.io/semantichub-app/data-model/semantichub-app-data-model.yml
  title: ''
  type: DataModel
  url: data-model/semantichub-app-data-model.yml
- group: auth
  href: https://artifacts.apis.io/semantichub-app/authentication/semantichub-app-authentication.yml
  title: ''
  type: Authentication
  url: authentication/semantichub-app-authentication.yml
- group: design
  href: https://artifacts.apis.io/semantichub-app/conformance/semantichub-app-conformance.yml
  title: ''
  type: Conformance
  url: conformance/semantichub-app-conformance.yml
- group: agent
  href: https://artifacts.apis.io/semantichub-app/llms/semantichub-app-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/semantichub-app-llms.txt
- group: other
  href: https://artifacts.apis.io/semantichub-app/hosts/semantichub-app-hosts.yml
  title: ''
  type: Hosts
  url: hosts/semantichub-app-hosts.yml
- group: other
  href: https://artifacts.apis.io/semantichub-app/vendors/semantichub-app-vendors.yml
  title: ''
  type: Vendors
  url: vendors/semantichub-app-vendors.yml
- group: start
  title: ''
  type: Login
  url: https://semantichub.app/login
- group: docs
  title: ''
  type: APIReference
  url: https://semantichub.app/docs/reference/glossary
- group: auth
  href: https://artifacts.apis.io/semantichub-app/security/semantichub-app-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/semantichub-app-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://semantichub.app/
- group: docs
  title: ''
  type: Documentation
  url: https://semantichub.app/docs
- group: commercial
  title: ''
  type: Pricing
  url: https://semantichub.app/pricing
- group: commercial
  title: ''
  type: TermsOfService
  url: https://semantichub.app/legal/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://semantichub.app/legal/privacy
- group: operate
  title: ''
  type: Support
  url: https://semantichub.app/contact
coverage:
  checked: '2026-11-24'
  detail: Documentation is available but no OpenAPI, AsyncAPI, GraphQL, gRPC, or WSDL contract was found.
  evidence:
  - status: 200
    url: https://semantichub.app/docs
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-24'
description: SemanticHub provides a platform to monitor sources, remove noise, group publications into topics, and prepare content for review and delivery. It helps organizations streamline content curation by aggregating new publications, applying intelligent filtering, and organizing them into actionable insights for efficient content workflows.
image: https://semantichub.app/opengraph-image
json_schemas:
- name: PutApiGoalsIdTargetManifestRequest
  property_count: 2
  slug: semantichub-app-put-api-goals-id-target-manifest-request
jsonld:
- class_count: 1
  name: Semantichub App Context
  property_count: 2
  slug: semantichub-app-context
layout: provider
modified: '2026-11-24'
name: SemanticHub
nav: Providers
network: true
overview: 'SemanticHub is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Content Curation, Media Monitoring, Artificial Intelligence, and Software-as-a-Service.


  The SemanticHub catalog on APIs.io includes 1 event-driven AsyncAPI specification, 1 JSON-LD context, and 1 Spectral governance ruleset.


  SemanticHub''s developer surface includes authentication, API reference, documentation, pricing, support, and 15 more developer resources.'
plans:
- name: SemanticHub Plans Pricing
  plan_count: 3
  slug: semantichub-app-plans-pricing
random_paper: 17
rules:
- authorship: generated
  effective_rule_count: 83
  extends:
  - spectral:oas
  name: SemanticHub API Rules
  rule_count: 42
  severity_counts:
    error: 40
    hint: 0
    info: 1
    warn: 1
  slug: semantichub-app-rules
score:
  band: thin
  composite: 35.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.34
      facet: regulatory
      mean: 15.1
      score: 17.4
      weight: 0.15
    base: 35.58
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 35.92
  coverage:
    artifact_dirs: 19
    catalog_earned: 60.2
    catalog_earned_first_party: 12.0
    catalog_gap: 54.9
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 61.7
    contract_governance: 22.0
    contract_quality: 26.9
    developer_ergonomics: 32.6
    discoverability: 64.3
    operational_transparency: 7.1
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 35.9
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
    score: 17.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: SemanticHub Authentication
  slug: semantichub-app-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: SemanticHub Domain Security
  slug: semantichub-app-domain-security
  summary_line: TLSv1.3 · DMARC
slug: semantichub-app
tags:
- Company
- Content Curation
- Media Monitoring
- Artificial Intelligence
- Software-as-a-Service
website: https://semantichub.app/
---
