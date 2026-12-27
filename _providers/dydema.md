---
access_model:
  confidence: high
  label: Paid
  onboarding: unknown
  pricing: paid
  public: false
  source:
  - plans
  - authentication
  - rate-limits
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
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 19.3
  scored_at: '2026-12-26'
api_count: 2
apis:
- description: EEG API providing access to models, task models, and live streaming of brain‑computer interface data.
  name: Dydema EEG API
  slug: dydema-eeg-api
- baseURL: https://dydema--eegapi-gateway.modal.run
  baseurl_source: declared
  description: Dydema API as documented publicly. Contract generated from the documentation by API Evangelist (2026-12-15); not the provider's own document.
  name: Dydema API
  slug: dydema-api
artifact_total: 13
common:
- group: operate
  href: https://artifacts.apis.io/dydema/rate-limits/dydema-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/dydema-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/dydema/plans/dydema-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/dydema-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/dydema/rules/dydema-rules.yml
  title: ''
  type: Spectral
  url: rules/dydema-rules.yml
- group: design
  href: https://artifacts.apis.io/dydema/json-ld/dydema-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/dydema-context.jsonld
- group: design
  href: https://artifacts.apis.io/dydema/vocabulary/dydema-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/dydema-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/dydema/data-model/dydema-data-model.yml
  title: ''
  type: DataModel
  url: data-model/dydema-data-model.yml
- group: auth
  title: ''
  type: Security
  url: https://developers.dydema.com/llms.txt
- group: auth
  href: https://artifacts.apis.io/dydema/authentication/dydema-authentication.yml
  title: ''
  type: Authentication
  url: authentication/dydema-authentication.yml
- group: design
  href: https://artifacts.apis.io/dydema/conformance/dydema-conformance.yml
  title: ''
  type: Conformance
  url: conformance/dydema-conformance.yml
- group: agent
  href: https://artifacts.apis.io/dydema/llms/dydema-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/dydema-llms.txt
- group: auth
  href: https://artifacts.apis.io/dydema/well-known/dydema-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/dydema-security.txt
- group: auth
  href: https://artifacts.apis.io/dydema/well-known/dydema-developers-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/dydema-developers-security.txt
- group: agent
  href: https://artifacts.apis.io/dydema/well-known/dydema-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/dydema-well-known.yml
- group: other
  href: https://artifacts.apis.io/dydema/hosts/dydema-hosts.yml
  title: ''
  type: Hosts
  url: hosts/dydema-hosts.yml
- group: other
  href: https://artifacts.apis.io/dydema/vendors/dydema-vendors.yml
  title: ''
  type: Vendors
  url: vendors/dydema-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://developers.dydema.com/terms
- group: commercial
  title: ''
  type: Pricing
  url: https://developers.dydema.com/pricing
- group: company
  title: ''
  type: Newsroom
  url: https://dydema.com/media
- group: docs
  title: ''
  type: APIReference
  url: https://developers.dydema.com/docs/v2/reference
- group: start
  title: ''
  type: GettingStarted
  url: https://developers.dydema.com/docs/v2/quickstart
- group: docs
  title: ''
  type: Documentation
  url: https://developers.dydema.com/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/Dydema
- group: auth
  href: https://artifacts.apis.io/dydema/security/dydema-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/dydema-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/dydema/security/dydema-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/dydema-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://dydema.com/
created: '2026-12-15'
description: Dydema builds programmable brain–computer interfaces, creating a headset and AI models that let users bind thoughts to keyboard commands without surgery. Founded in 2025 by Julian Weaver and Christopher Oosthuizen, the company aims to make brain‑computer interaction as ordinary as typing, targeting developers and researchers interested in neural input technologies.
image: https://dydema.com/og.png
json_schemas:
- name: DeleteV2TaskModelsIdExamplesResponse
  property_count: 1
  slug: dydema-delete-v2-task-models-id-examples-response
- name: GetV2ModelsResponse
  property_count: 1
  slug: dydema-get-v2-models-response
- name: PostV2TaskModelsRequest
  property_count: 4
  slug: dydema-post-v2-task-models-request
- name: PostV2TaskModelsResponse
  property_count: 2
  slug: dydema-post-v2-task-models-response
jsonld:
- class_count: 4
  name: Dydema Context
  property_count: 7
  slug: dydema-context
layout: provider
modified: '2026-12-15'
name: Dydema
nav: Providers
network: true
overview: 'Dydema is listed with 2 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Brain-Computer Interface, Neural Technology, Startups, and Y Combinator.


  The Dydema catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Dydema''s developer surface includes authentication, pricing, API reference, getting-started guide, documentation, and 20 more developer resources.'
plans:
- name: Dydema Plans Pricing
  plan_count: 3
  slug: dydema-plans-pricing
random_paper: 28
rate_limits:
- limit_count: 4
  name: Dydema Rate Limits
  slug: dydema-rate-limits
rules:
- authorship: generated
  effective_rule_count: 85
  extends:
  - spectral:oas
  name: Dydema API Rules
  rule_count: 44
  severity_counts:
    error: 42
    hint: 0
    info: 1
    warn: 1
  slug: dydema-rules
score:
  band: developing
  composite: 41.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.11
      facet: regulatory
      mean: 15.1
      score: 29.2
      weight: 0.15
    base: 39.18
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 41.3
  coverage:
    artifact_dirs: 19
    catalog_earned: 80.8
    catalog_earned_first_party: 24.0
    catalog_gap: 34.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 42.6
    contract_governance: 22.0
    contract_quality: 23.9
    developer_ergonomics: 39.5
    discoverability: 85.7
    operational_transparency: 42.9
  previous_composite: 41.3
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
    score: 29.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: Dydema Authentication
  slug: dydema-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: Dydema Domain Security
  slug: dydema-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Dydema Vulnerability Disclosure
  slug: dydema-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: dydema
tags:
- Company
- Brain-Computer Interface
- Neural Technology
- Startups
- Y Combinator
website: https://dydema.com/
---
