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
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: false
    cli: na
    consent_identity: signal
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
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: false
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
  score: 34.3
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 8
  human_in_the_loop: 1
  name: Segly Agentic Access
  operation_count: 18
  slug: segly-io-agentic-access
  summary_line: 18 operations · 8 acting · 1 human-in-the-loop
api_count: 1
apis:
- baseURL: https://api.segly.io/v1
  baseurl_source: declared
  description: The Api Keys API from Segly — 2 operation(s) for api keys.
  name: Segly Api Keys API
  slug: segly-io-api-keys-api
- baseURL: https://api.segly.io/v1
  baseurl_source: declared
  description: The Capabilities API from Segly — 1 operation(s) for capabilities.
  name: Segly Capabilities API
  slug: segly-io-capabilities-api
- baseURL: https://api.segly.io/v1
  baseurl_source: declared
  description: The Credit Packs API from Segly — 1 operation(s) for credit packs.
  name: Segly Credit Packs API
  slug: segly-io-credit-packs-api
- baseURL: https://api.segly.io/v1
  baseurl_source: declared
  description: The Layer Predictions API from Segly — 1 operation(s) for layer predictions.
  name: Segly Layer Predictions API
  slug: segly-io-layer-predictions-api
- baseURL: https://api.segly.io/v1
  baseurl_source: declared
  description: The Openapi.json API from Segly — 1 operation(s) for openapi.json.
  name: Segly Openapi.json API
  slug: segly-io-openapi-json-api
- baseURL: https://api.segly.io/v1
  baseurl_source: declared
  description: The Payment Capabilities API from Segly — 1 operation(s) for payment capabilities.
  name: Segly Payment Capabilities API
  slug: segly-io-payment-capabilities-api
- baseURL: https://api.segly.io/v1
  baseurl_source: declared
  description: The Segmentations API from Segly — 2 operation(s) for segmentations.
  name: Segly Segmentations API
  slug: segly-io-segmentations-api
- baseURL: https://api.segly.io/v1
  baseurl_source: declared
  description: The Uploads API from Segly — 4 operation(s) for uploads.
  name: Segly Uploads API
  slug: segly-io-uploads-api
- baseURL: https://api.segly.io/v1
  baseurl_source: declared
  description: The .well Known API from Segly — 3 operation(s) for .well known.
  name: Segly .well Known API
  slug: segly-io-well-known-api
artifact_total: 20
common:
- group: other
  href: https://artifacts.apis.io/segly-io/capabilities/segly-io-capability-edges.yml
  title: Segly Business Capability Map
  type: CapabilityMap
  url: capabilities/segly-io-capability-edges.yml
- group: design
  href: https://artifacts.apis.io/segly-io/vocabulary/segly-io-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/segly-io-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/segly-io/data-model/segly-io-data-model.yml
  title: ''
  type: DataModel
  url: data-model/segly-io-data-model.yml
- group: agent
  href: https://artifacts.apis.io/segly-io/agentic-access/segly-io-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/segly-io-agentic-access.yml
- group: commercial
  href: https://artifacts.apis.io/segly-io/plans/segly-io-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/segly-io-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/segly-io/rules/segly-io-rules.yml
  title: ''
  type: Spectral
  url: rules/segly-io-rules.yml
- group: agent
  href: https://artifacts.apis.io/segly-io/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: operate
  href: https://artifacts.apis.io/segly-io/changelog/segly-io-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/segly-io-changelog.yml
- group: design
  href: https://artifacts.apis.io/segly-io/conventions/segly-io-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/segly-io-conventions.yml
- group: design
  href: https://artifacts.apis.io/segly-io/conventions/segly-io-conventions.yml
  title: ''
  type: Conventions
  url: conventions/segly-io-conventions.yml
- group: operate
  href: https://artifacts.apis.io/segly-io/lifecycle/segly-io-lifecycle.yml
  title: ''
  type: Deprecation
  url: lifecycle/segly-io-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/segly-io/lifecycle/segly-io-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/segly-io-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/segly-io/errors/segly-io-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/segly-io-problem-types.yml
- group: design
  href: https://artifacts.apis.io/segly-io/conformance/segly-io-conformance.yml
  title: ''
  type: Conformance
  url: conformance/segly-io-conformance.yml
- group: agent
  href: https://artifacts.apis.io/segly-io/llms/segly-io-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/segly-io-llms.txt
- group: agent
  href: https://artifacts.apis.io/segly-io/well-known/segly-io-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/segly-io-well-known.yml
- group: other
  href: https://artifacts.apis.io/segly-io/hosts/segly-io-hosts.yml
  title: ''
  type: Hosts
  url: hosts/segly-io-hosts.yml
- group: other
  href: https://artifacts.apis.io/segly-io/vendors/segly-io-vendors.yml
  title: ''
  type: Vendors
  url: vendors/segly-io-vendors.yml
- group: build
  href: https://artifacts.apis.io/segly-io/packages/segly-io-packages.yml
  title: ''
  type: SDKs
  url: packages/segly-io-packages.yml
- group: build
  href: https://artifacts.apis.io/segly-io/packages/segly-io-packages.yml
  title: ''
  type: Packages
  url: packages/segly-io-packages.yml
- group: operate
  title: ''
  type: ChangeLog
  url: https://segly.io/changelog
- group: auth
  href: https://artifacts.apis.io/segly-io/security/segly-io-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/segly-io-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://segly.io/
- group: docs
  title: ''
  type: Documentation
  url: https://segly.io/developers
- group: docs
  title: ''
  type: APIReference
  url: https://api.segly.io/v1/openapi.json
- group: commercial
  title: ''
  type: Pricing
  url: https://segly.io/pricing
- group: commercial
  title: ''
  type: TermsOfService
  url: https://segly.io/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://segly.io/privacy
- group: operate
  title: ''
  type: Support
  url: https://segly.io/contact
created: '2026-11-24'
description: Segly provides tools to separate characters, objects, and scenes into clean, production‑ready layered exports. Users can download cropped PNGs, placement data, and formats such as Spine or Live2D PSDs, facilitating animation and rigging workflows. The service targets creators needing precise layer separation for game assets, visual effects, and interactive media, offering both a web interface and API access for integration into pipelines.
image: https://segly.io/marketing/segly-home-hero-poster-v1.jpg
json_schemas:
- name: ApiKeyCreateRequest
  property_count: 0
  slug: segly-io-api-key-create-request
- name: ApiKeyCreateResponse
  property_count: 0
  slug: segly-io-api-key-create-response
- name: ApiKeyResource
  property_count: 0
  slug: segly-io-api-key-resource
- name: CapabilitiesResponse
  property_count: 0
  slug: segly-io-capabilities-response
- name: LayerPredictionRequest
  property_count: 0
  slug: segly-io-layer-prediction-request
- name: LayerPredictionResponse
  property_count: 0
  slug: segly-io-layer-prediction-response
layout: provider
modified: '2026-11-24'
name: Segly
nav: Providers
network: true
overview: 'Segly publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 9 APIs, including Api Keys API, Capabilities API, Credit Packs API, and 6 more. Tagged areas include Company, Animation, Graphics, Layer Separation, and Tools.


  The Segly catalog on APIs.io includes 1 Spectral governance ruleset.


  Segly''s developer surface includes changelog, documentation, API reference, pricing, support, and 24 more developer resources.'
plans:
- name: Segly Plans Pricing
  plan_count: 3
  slug: segly-io-plans-pricing
random_paper: 9
rules:
- authorship: generated
  effective_rule_count: 75
  extends:
  - spectral:oas
  name: Segly API Rules
  rule_count: 34
  severity_counts:
    error: 32
    hint: 0
    info: 1
    warn: 1
  slug: segly-io-rules
score:
  band: developing
  composite: 41.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.12
      facet: regulatory
      mean: 15.1
      score: 14.3
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 41.87
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 41.05
  coverage:
    artifact_dirs: 24
    catalog_earned: 63.8
    catalog_earned_first_party: 12.0
    catalog_gap: 51.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 51.1
    contract_governance: 22.0
    contract_quality: 47.6
    developer_ergonomics: 29.7
    discoverability: 83.9
    operational_transparency: 21.4
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 41.0
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 0.0
      derived: 0
      marker_coverage: 0.0
      total: 9
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 14.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
security:
- kind: domain-security
  name: Segly Domain Security
  slug: segly-io-domain-security
  summary_line: TLSv1.3 · DMARC
skill_count: 1
skills:
- name: segly-io-create-segmentation
  slug: segly-io-create-segmentation
  url: https://artifacts.apis.io/segly-io/skills/segly-io-create-segmentation.md
slug: segly-io
tags:
- Company
- Animation
- Graphics
- Layer Separation
- Tools
website: https://segly.io/
---
