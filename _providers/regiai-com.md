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
    well_known_catalog: false
  schema_version: '0.2'
  score: 32.4
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: 'RegiAI API as documented publicly: 11 operations. Contract generated from the documentation by API Evangelist (2026-11-23); not the provider''s own document.'
  name: RegiAI API
  slug: regiai-com-api
artifact_total: 6
common:
- group: other
  href: https://artifacts.apis.io/regiai-com/capabilities/regiai-com-capability-edges.yml
  title: RegiAI Business Capability Map
  type: CapabilityMap
  url: capabilities/regiai-com-capability-edges.yml
- group: commercial
  href: https://artifacts.apis.io/regiai-com/plans/regiai-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/regiai-com-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/regiai-com/rules/regiai-com-rules.yml
  title: ''
  type: Spectral
  url: rules/regiai-com-rules.yml
- group: design
  href: https://artifacts.apis.io/regiai-com/json-ld/regiai-com-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/regiai-com-context.jsonld
- group: design
  href: https://artifacts.apis.io/regiai-com/vocabulary/regiai-com-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/regiai-com-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/regiai-com/data-model/regiai-com-data-model.yml
  title: ''
  type: DataModel
  url: data-model/regiai-com-data-model.yml
- group: design
  href: https://artifacts.apis.io/regiai-com/conformance/regiai-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/regiai-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/regiai-com/well-known/regiai-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/regiai-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/regiai-com/hosts/regiai-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/regiai-com-hosts.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://regiai.com/terms-of-service
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://regiai.com/privacy-policy
- group: commercial
  title: ''
  type: Pricing
  url: https://regiai.com/pricing
- group: start
  title: ''
  type: DeveloperPortal
  url: https://regiai.com/developers
- group: company
  title: ''
  type: Blog
  url: https://regiai.com/blog
- group: auth
  href: https://artifacts.apis.io/regiai-com/security/regiai-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/regiai-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://regiai.com/
coverage:
  checked: '2026-11-23'
  detail: Developer portal provides only a JavaScript‑rendered UI with no downloadable OpenAPI, AsyncAPI, GraphQL, gRPC or WSDL specifications.
  evidence:
  - status: 200
    url: https://regiai.com/developers
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-22'
description: RegiAI provides an AI-powered platform for generating videos, images, audio, and text. Users can create AI videos, upscale images, swap faces, remove watermarks, and extract text via a REST API. The service offers a free tier with pay‑as‑you‑go pricing, a developer portal, and tools for YouTube note extraction, slide generation, and more. It emphasizes privacy, with uploads used only for processing, and supports authentication via Bearer tokens.
image: https://regiai.com/images/home/og-image.jpg
json_schemas:
- name: PostApiV1ProcessRequest
  property_count: 2
  slug: regiai-com-post-api-v1-process-request
jsonld:
- class_count: 1
  name: Regiai Com Context
  property_count: 2
  slug: regiai-com-context
layout: provider
modified: '2026-11-22'
name: RegiAI
nav: Providers
network: true
overview: 'RegiAI is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Artificial Intelligence, Video, Image, Audio, and Platform.


  The RegiAI catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  RegiAI''s developer surface includes pricing, engineering blog, and 14 more developer resources.'
plans:
- name: RegiAI Plans Pricing
  plan_count: 4
  slug: regiai-com-plans-pricing
random_paper: 29
rules:
- authorship: generated
  effective_rule_count: 80
  extends:
  - spectral:oas
  name: RegiAI API Rules
  rule_count: 39
  severity_counts:
    error: 37
    hint: 0
    info: 1
    warn: 1
  slug: regiai-com-rules
score:
  band: emerging
  composite: 26.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.34
      facet: regulatory
      mean: 15.1
      score: 17.4
      weight: 0.15
    base: 25.82
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 26.16
  coverage:
    artifact_dirs: 19
    catalog_earned: 60.2
    catalog_earned_first_party: 12.0
    catalog_gap: 54.9
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 51.1
    contract_governance: 22.0
    contract_quality: 19.7
    developer_ergonomics: 11.6
    discoverability: 57.1
    operational_transparency: 0.0
  previous_composite: 26.2
  provenance:
    conformance: derived
    contracts:
      callable: 0.0
      derived: 1
      marker_coverage: 100.0
      total: 1
    mcp: unknown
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
- kind: domain-security
  name: RegiAI Domain Security
  slug: regiai-com-domain-security
  summary_line: TLSv1.3 · DMARC
slug: regiai-com
tags:
- Artificial Intelligence
- Video
- Image
- Audio
- Platform
website: https://regiai.com/
---
