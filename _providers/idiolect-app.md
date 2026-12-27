---
access_model:
  confidence: low
  label: Free
  onboarding: unknown
  pricing: free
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
api_count: 2
apis:
- description: Public API for Idiolect AI offering scoring and voice generation endpoints.
  name: Idiolect API
  slug: idiolect-api
- description: 'Idiolect AI API as documented publicly: 17 operations. Contract generated from the documentation by API Evangelist (2026-11-12); not the provider''s own document.'
  name: Idiolect AI API
  slug: idiolect-app-api
artifact_total: 8
common:
- group: other
  href: https://artifacts.apis.io/idiolect-app/capabilities/idiolect-app-capability-edges.yml
  title: Idiolect AI Business Capability Map
  type: CapabilityMap
  url: capabilities/idiolect-app-capability-edges.yml
- group: commercial
  href: https://artifacts.apis.io/idiolect-app/plans/idiolect-app-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/idiolect-app-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/idiolect-app/rules/idiolect-app-rules.yml
  title: ''
  type: Spectral
  url: rules/idiolect-app-rules.yml
- group: design
  href: https://artifacts.apis.io/idiolect-app/json-ld/idiolect-app-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/idiolect-app-context.jsonld
- group: design
  href: https://artifacts.apis.io/idiolect-app/vocabulary/idiolect-app-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/idiolect-app-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/idiolect-app/data-model/idiolect-app-data-model.yml
  title: ''
  type: DataModel
  url: data-model/idiolect-app-data-model.yml
- group: auth
  href: https://artifacts.apis.io/idiolect-app/security/idiolect-app-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/idiolect-app-domain-security.yml
- group: design
  href: https://artifacts.apis.io/idiolect-app/conformance/idiolect-app-conformance.yml
  title: ''
  type: Conformance
  url: conformance/idiolect-app-conformance.yml
- group: agent
  href: https://artifacts.apis.io/idiolect-app/llms/idiolect-app-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/idiolect-app-llms.txt
- group: agent
  href: https://artifacts.apis.io/idiolect-app/well-known/idiolect-app-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/idiolect-app-well-known.yml
- group: other
  href: https://artifacts.apis.io/idiolect-app/hosts/idiolect-app-hosts.yml
  title: ''
  type: Hosts
  url: hosts/idiolect-app-hosts.yml
- group: other
  href: https://artifacts.apis.io/idiolect-app/vendors/idiolect-app-vendors.yml
  title: ''
  type: Vendors
  url: vendors/idiolect-app-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://idiolect.app/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://idiolect.app/privacy
- group: start
  title: ''
  type: Login
  url: https://idiolect.app/sign-in
- group: company
  title: ''
  type: Website
  url: https://idiolect.app/
- group: docs
  title: ''
  type: Documentation
  url: https://idiolect.app/developers
- group: docs
  title: ''
  type: APIReference
  url: https://idiolect.app/developers#api
- group: start
  title: ''
  type: GettingStarted
  url: https://idiolect.app/start
- group: company
  title: ''
  type: Blog
  url: https://idiolect.app/blog
- group: commercial
  title: ''
  type: Pricing
  url: https://idiolect.app/pricing
- group: operate
  title: ''
  type: Support
  url: https://idiolect.app/contact/team-api
coverage:
  checked: '2026-11-12'
  detail: Developer portal pages are rendered via JavaScript and no machine‑readable OpenAPI spec was found.
  evidence:
  - status: 200
    url: https://idiolect.app/developers
  reason: js-rendered-docs
  state: unreadable
created: '2026-11-12'
description: Idiolect AI is a personal AI writing platform that learns how you write and then writes like you across web and AI applications. It offers Voice Cards, Voice Match scores, and public APIs for scoring and voice generation, enabling developers to integrate personalized writing experiences into their products.
image: https://idiolect.app/opengraph-image?7766684d2ce99fec
json_schemas:
- name: PostApiScoreRequest
  property_count: 2
  slug: idiolect-app-post-api-score-request
- name: PostApiV1RewriteRequest
  property_count: 3
  slug: idiolect-app-post-api-v1-rewrite-request
jsonld:
- class_count: 2
  name: Idiolect App Context
  property_count: 5
  slug: idiolect-app-context
layout: provider
modified: '2026-11-12'
name: Idiolect AI
nav: Providers
network: true
overview: 'Idiolect AI is listed with 2 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Artificial Intelligence, Writing, Personalization, Voice, and Platform.


  The Idiolect AI catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Idiolect AI''s developer surface includes documentation, API reference, getting-started guide, engineering blog, pricing, support, and 16 more developer resources.'
plans:
- name: Idiolect AI Plans Pricing
  plan_count: 1
  slug: idiolect-app-plans-pricing
random_paper: 11
rules:
- authorship: generated
  effective_rule_count: 79
  extends:
  - spectral:oas
  name: Idiolect AI API Rules
  rule_count: 38
  severity_counts:
    error: 36
    hint: 0
    info: 1
    warn: 1
  slug: idiolect-app-rules
score:
  band: thin
  composite: 32.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.03
      facet: regulatory
      mean: 15.1
      score: 15.3
      weight: 0.15
    base: 32.29
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 32.32
  coverage:
    artifact_dirs: 21
    catalog_earned: 59.8
    catalog_earned_first_party: 8.0
    catalog_gap: 55.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 53.2
    contract_governance: 22.0
    contract_quality: 22.4
    developer_ergonomics: 34.9
    discoverability: 64.3
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 32.3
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
    score: 15.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/idiolect-app/idiolect-app-2026-12-08T215845.png
security:
- kind: domain-security
  name: Idiolect AI Domain Security
  slug: idiolect-app-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: idiolect-app
tags:
- Artificial Intelligence
- Writing
- Personalization
- Voice
- Platform
website: https://idiolect.app/
---
