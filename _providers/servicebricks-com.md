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
api_count: 1
apis:
- description: 'ServiceBricks API as documented publicly: 5 operations. Contract generated from the documentation by API Evangelist (2026-11-24); not the provider''s own document.'
  name: ServiceBricks API
  slug: servicebricks-com-api
artifact_total: 7
common:
- group: other
  href: https://artifacts.apis.io/servicebricks-com/capabilities/servicebricks-com-capability-edges.yml
  title: ServiceBricks Business Capability Map
  type: CapabilityMap
  url: capabilities/servicebricks-com-capability-edges.yml
- group: commercial
  href: https://artifacts.apis.io/servicebricks-com/plans/servicebricks-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/servicebricks-com-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/servicebricks-com/rules/servicebricks-com-rules.yml
  title: ''
  type: Spectral
  url: rules/servicebricks-com-rules.yml
- group: design
  href: https://artifacts.apis.io/servicebricks-com/json-ld/servicebricks-com-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/servicebricks-com-context.jsonld
- group: design
  href: https://artifacts.apis.io/servicebricks-com/vocabulary/servicebricks-com-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/servicebricks-com-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/servicebricks-com/data-model/servicebricks-com-data-model.yml
  title: ''
  type: DataModel
  url: data-model/servicebricks-com-data-model.yml
- group: auth
  href: https://artifacts.apis.io/servicebricks-com/authentication/servicebricks-com-authentication.yml
  title: ''
  type: Authentication
  url: authentication/servicebricks-com-authentication.yml
- group: design
  href: https://artifacts.apis.io/servicebricks-com/conformance/servicebricks-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/servicebricks-com-conformance.yml
- group: other
  href: https://artifacts.apis.io/servicebricks-com/hosts/servicebricks-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/servicebricks-com-hosts.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://servicebricks.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://servicebricks.com/privacy
- group: commercial
  title: ''
  type: Pricing
  url: https://servicebricks.com/Pricing
- group: company
  title: ''
  type: Newsroom
  url: https://servicebricks.com/News
- group: start
  title: ''
  type: Login
  url: https://servicebricks.com/Login
- group: start
  title: ''
  type: GettingStarted
  url: https://servicebricks.com/servicebricksdocumentation/getting-started/
- group: auth
  href: https://artifacts.apis.io/servicebricks-com/security/servicebricks-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/servicebricks-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://servicebricks.com/
coverage:
  checked: '2026-11-24'
  detail: No public API contract or developer program was found on the provider's site.
  evidence:
  - status: 200
    url: https://servicebricks.com/
  reason: no-developer-program
  state: none
created: '2026-11-24'
description: ServiceBricks® provides a low‑code app factory that lets teams model their business domain, generate .NET microservice source code, and retain full ownership of the resulting software. The platform supports domain‑driven design, automation, and integration with AI services, offering free and paid plans for individuals and enterprises. It emphasizes inspectable, extensible code, privacy compliance, and open‑source NuGet releases.
image: https://servicebricks.com/img/branding/og-home.jpg
json_schemas:
- name: PostApiV1GenerationMicroserviceVersionsResponse
  property_count: 2
  slug: servicebricks-com-post-api-v1-generation-microservice-versions-response
jsonld:
- class_count: 1
  name: Servicebricks Com Context
  property_count: 2
  slug: servicebricks-com-context
layout: provider
modified: '2026-11-24'
name: ServiceBricks
nav: Providers
network: true
overview: 'ServiceBricks is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Low-Code, .NET, Microservices, Domain-driven, and Artificial Intelligence.


  The ServiceBricks catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  ServiceBricks'' developer surface includes authentication, pricing, getting-started guide, and 14 more developer resources.'
plans:
- name: ServiceBricks Plans Pricing
  plan_count: 2
  slug: servicebricks-com-plans-pricing
random_paper: 35
rules:
- authorship: generated
  effective_rule_count: 80
  extends:
  - spectral:oas
  name: ServiceBricks API Rules
  rule_count: 39
  severity_counts:
    error: 37
    hint: 0
    info: 1
    warn: 1
  slug: servicebricks-com-rules
score:
  band: thin
  composite: 29.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.34
      facet: regulatory
      mean: 15.1
      score: 17.4
      weight: 0.15
    base: 28.76
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 29.1
  coverage:
    artifact_dirs: 20
    catalog_earned: 56.2
    catalog_earned_first_party: 8.0
    catalog_gap: 58.9
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 53.2
    contract_governance: 22.0
    contract_quality: 19.7
    developer_ergonomics: 23.3
    discoverability: 58.9
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 29.1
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
  name: ServiceBricks Authentication
  slug: servicebricks-com-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: ServiceBricks Domain Security
  slug: servicebricks-com-domain-security
  summary_line: TLSv1.3 · DMARC
slug: servicebricks-com
tags:
- Low-Code
- .NET
- Microservices
- Domain-driven
- Artificial Intelligence
website: https://servicebricks.com/
---
