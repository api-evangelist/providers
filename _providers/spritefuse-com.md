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
  band: agent-ready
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
    error_semantics: verified
    event_surface_described: false
    idempotency: verified
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: false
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
  score: 30.0
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: API for SpriteFuse services
  name: SpriteFuse API
  slug: spritefuse-api
- baseURL: https://spritefuse.com
  baseurl_source: declared
  description: Owned sprite generation using existing SpriteFuse Credits. API keys never authenticate site sessions. JSON fields use snake_case; artifact URLs expire within 10 minutes; upload/export tickets expire a
  name: SpriteFuse API V1 API
  slug: spritefuse-api-v1-api
artifact_total: 10
common:
- group: commercial
  href: https://artifacts.apis.io/spritefuse-com/plans/spritefuse-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/spritefuse-com-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/spritefuse-com/rules/spritefuse-com-rules.yml
  title: ''
  type: Spectral
  url: rules/spritefuse-com-rules.yml
- group: design
  href: https://artifacts.apis.io/spritefuse-com/json-ld/spritefuse-com-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/spritefuse-com-context.jsonld
- group: design
  href: https://artifacts.apis.io/spritefuse-com/vocabulary/spritefuse-com-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/spritefuse-com-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/spritefuse-com/data-model/spritefuse-com-data-model.yml
  title: ''
  type: DataModel
  url: data-model/spritefuse-com-data-model.yml
- group: design
  href: https://artifacts.apis.io/spritefuse-com/conventions/spritefuse-com-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/spritefuse-com-conventions.yml
- group: design
  href: https://artifacts.apis.io/spritefuse-com/conventions/spritefuse-com-conventions.yml
  title: ''
  type: Conventions
  url: conventions/spritefuse-com-conventions.yml
- group: auth
  href: https://artifacts.apis.io/spritefuse-com/security/spritefuse-com-vulnerability-disclosure.yml
  title: ''
  type: Security
  url: security/spritefuse-com-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/spritefuse-com/authentication/spritefuse-com-authentication.yml
  title: ''
  type: Authentication
  url: authentication/spritefuse-com-authentication.yml
- group: design
  href: https://artifacts.apis.io/spritefuse-com/errors/spritefuse-com-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/spritefuse-com-problem-types.yml
- group: design
  href: https://artifacts.apis.io/spritefuse-com/conformance/spritefuse-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/spritefuse-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/spritefuse-com/llms/spritefuse-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/spritefuse-com-llms.txt
- group: agent
  href: https://artifacts.apis.io/spritefuse-com/well-known/spritefuse-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/spritefuse-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/spritefuse-com/hosts/spritefuse-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/spritefuse-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/spritefuse-com/vendors/spritefuse-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/spritefuse-com-vendors.yml
- group: company
  title: ''
  type: Blog
  url: https://spritefuse.com/blog
- group: auth
  href: https://artifacts.apis.io/spritefuse-com/security/spritefuse-com-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/spritefuse-com-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/spritefuse-com/security/spritefuse-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/spritefuse-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://spritefuse.com/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://spritefuse.com/developers
- group: docs
  title: ''
  type: Documentation
  url: https://spritefuse.com/developers/docs
- group: commercial
  title: ''
  type: Pricing
  url: https://spritefuse.com/pricing
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://spritefuse.com/privacy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://spritefuse.com/terms
created: '2026-11-25'
description: SpriteFuse provides an AI-powered sprite generation service for 2D game developers, offering tools to create character animations, sprite sheets, tilesets, and other pixel art assets. Users can describe moves or upload reference images, receive animated frames, and download assets in formats ready for Unity, Godot, GameMaker, and other engines. The platform includes a credit‑based pricing model, a developer API, and extensive documentation.
image: https://spritefuse.com/spritefuse/og-homepage.jpg
json_schemas:
- name: JobInput
  property_count: 9
  slug: spritefuse-com-job-input
- name: Job
  property_count: 11
  slug: spritefuse-com-job
jsonld:
- class_count: 3
  name: Spritefuse Com Context
  property_count: 18
  slug: spritefuse-com-context
layout: provider
modified: '2026-11-25'
name: SpriteFuse
nav: Providers
network: true
overview: 'SpriteFuse publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 2 APIs, including API V1 API, and 1 more. Tagged areas include Artificial Intelligence, Gaming, Sprite Generation, Developer Tools, and Pixel Art.


  The SpriteFuse catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  SpriteFuse''s developer surface includes authentication, engineering blog, documentation, pricing, and 20 more developer resources.'
plans:
- name: SpriteFuse Plans Pricing
  plan_count: 3
  slug: spritefuse-com-plans-pricing
random_paper: 22
rules:
- authorship: generated
  effective_rule_count: 83
  extends:
  - spectral:oas
  name: SpriteFuse API Rules
  rule_count: 42
  severity_counts:
    error: 38
    hint: 0
    info: 1
    warn: 3
  slug: spritefuse-com-rules
score:
  band: developing
  composite: 43.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.91
      facet: regulatory
      mean: 15.1
      score: 27.8
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 41.76
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 42.96
  coverage:
    artifact_dirs: 21
    catalog_earned: 71.8
    catalog_earned_first_party: 12.0
    catalog_gap: 43.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 51.1
    contract_governance: 22.0
    contract_quality: 55.3
    developer_ergonomics: 32.6
    discoverability: 73.2
    operational_transparency: 9.5
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 43.0
  provenance:
    conformance: derived
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 27.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
security:
- kind: authentication
  name: SpriteFuse Authentication
  slug: spritefuse-com-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: SpriteFuse Domain Security
  slug: spritefuse-com-domain-security
  summary_line: TLSv1.3
- kind: vulnerability-disclosure
  name: SpriteFuse Vulnerability Disclosure
  slug: spritefuse-com-vulnerability-disclosure
  summary_line: no policy recorded
slug: spritefuse-com
tags:
- Artificial Intelligence
- Gaming
- Sprite Generation
- Developer Tools
- Pixel Art
website: https://spritefuse.com/
---
