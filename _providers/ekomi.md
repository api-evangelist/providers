---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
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
- description: RESTful endpoints for transaction management, review collection, verification and trust scoring.
  name: eKomi Review API
  slug: ekomi-review-api
- description: eKomi API as documented publicly. Contract generated from the documentation by API Evangelist (2026-12-01); not the provider's own document.
  name: eKomi API
  slug: ekomi-api
artifact_total: 6
common:
- group: other
  href: https://artifacts.apis.io/ekomi/capabilities/ekomi-capability-edges.yml
  title: eKomi Business Capability Map
  type: CapabilityMap
  url: capabilities/ekomi-capability-edges.yml
- group: design
  href: https://artifacts.apis.io/ekomi/rules/ekomi-rules.yml
  title: ''
  type: Spectral
  url: rules/ekomi-rules.yml
- group: design
  href: https://artifacts.apis.io/ekomi/json-ld/ekomi-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/ekomi-context.jsonld
- group: design
  href: https://artifacts.apis.io/ekomi/vocabulary/ekomi-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/ekomi-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/ekomi/data-model/ekomi-data-model.yml
  title: ''
  type: DataModel
  url: data-model/ekomi-data-model.yml
- group: design
  href: https://artifacts.apis.io/ekomi/conformance/ekomi-conformance.yml
  title: ''
  type: Conformance
  url: conformance/ekomi-conformance.yml
- group: agent
  href: https://artifacts.apis.io/ekomi/llms/ekomi-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/ekomi-llms.txt
- group: other
  href: https://artifacts.apis.io/ekomi/hosts/ekomi-hosts.yml
  title: ''
  type: Hosts
  url: hosts/ekomi-hosts.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.ekomi.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.ekomi.com/privacy
- group: commercial
  title: ''
  type: Pricing
  url: https://www.ekomi.com/pricing
- group: start
  title: ''
  type: DeveloperPortal
  url: https://www.ekomi.com/developers
- group: docs
  title: ''
  type: APIReference
  url: https://www.ekomi.com/api-reference
- group: auth
  href: https://artifacts.apis.io/ekomi/security/ekomi-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/ekomi-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.ekomi.com
coverage:
  checked: '2026-12-01'
  detail: API reference pages are HTML only and no machine‑readable OpenAPI/AsyncAPI spec was found.
  evidence:
  - status: 200
    url: https://www.ekomi.com/api-reference
  reason: js-rendered-docs
  state: unreadable
created: '2026-11-30'
description: eKomi provides verified customer reviews and Google Seller Ratings for businesses worldwide. Their platform helps companies collect, manage, and display authentic feedback to improve trust and conversion rates. eKomi operates globally with offices in the US, Europe, APAC and MENA, serving a broad range of industries with customizable review solutions and integration options.
image: https://www.ekomi.com/assets/ekomi-seal_1761170251141-DXk4OuMM.png
json_schemas:
- name: PostV1ReviewsRequest
  property_count: 6
  slug: ekomi-post-v1-reviews-request
jsonld:
- class_count: 1
  name: Ekomi Context
  property_count: 6
  slug: ekomi-context
layout: provider
modified: '2026-11-30'
name: eKomi
nav: Providers
network: true
overview: 'eKomi is listed with 2 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Reviews, Customer Feedback, Trust, and Software-as-a-Service.


  The eKomi catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  eKomi''s developer surface includes pricing, API reference, and 13 more developer resources.'
random_paper: 13
rules:
- authorship: generated
  effective_rule_count: 70
  extends:
  - spectral:oas
  name: eKomi API Rules
  rule_count: 29
  severity_counts:
    error: 27
    hint: 0
    info: 1
    warn: 1
  slug: ekomi-rules
score:
  band: emerging
  composite: 21.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.12
      facet: regulatory
      mean: 15.1
      score: 14.3
      weight: 0.15
    base: 21.14
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 21.02
  coverage:
    artifact_dirs: 17
    catalog_earned: 43.2
    catalog_earned_first_party: 0.0
    catalog_gap: 71.9
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 25.5
    contract_governance: 22.0
    contract_quality: 18.4
    developer_ergonomics: 16.3
    discoverability: 55.4
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 21.0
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
    score: 14.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: eKomi Domain Security
  slug: ekomi-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: ekomi
tags:
- Reviews
- Customer Feedback
- Trust
- Software-as-a-Service
website: https://www.ekomi.com
---
