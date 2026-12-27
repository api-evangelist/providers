---
access_model:
  confidence: low
  gated: none
  gated_source:
  - onboarding
  label: Open access
  onboarding: open
  pricing: unknown
  public: true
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
    operation_distinctiveness: false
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
    well_known_catalog: true
  schema_version: '0.2'
  score: 17.6
  scored_at: '2026-12-26'
api_count: 2
apis:
- description: API for checking food labels, menus and ingredient lists for allergens and nutrition limits.
  name: KnownGate API
  slug: api
- description: 'KnownGate API as documented publicly: 4 operations. Contract generated from the documentation by API Evangelist (2026-11-13); not the provider''s own document.'
  name: KnownGate API
  slug: knowngate-com-api
artifact_total: 9
common:
- group: other
  href: https://artifacts.apis.io/knowngate-com/capabilities/knowngate-com-capability-edges.yml
  title: KnownGate Business Capability Map
  type: CapabilityMap
  url: capabilities/knowngate-com-capability-edges.yml
- group: design
  href: https://artifacts.apis.io/knowngate-com/rules/knowngate-com-rules.yml
  title: ''
  type: Spectral
  url: rules/knowngate-com-rules.yml
- group: design
  href: https://artifacts.apis.io/knowngate-com/json-ld/knowngate-com-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/knowngate-com-context.jsonld
- group: design
  href: https://artifacts.apis.io/knowngate-com/vocabulary/knowngate-com-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/knowngate-com-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/knowngate-com/data-model/knowngate-com-data-model.yml
  title: ''
  type: DataModel
  url: data-model/knowngate-com-data-model.yml
- group: design
  href: https://artifacts.apis.io/knowngate-com/conformance/knowngate-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/knowngate-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/knowngate-com/llms/knowngate-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/knowngate-com-llms.txt
- group: agent
  href: https://artifacts.apis.io/knowngate-com/well-known/knowngate-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/knowngate-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/knowngate-com/hosts/knowngate-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/knowngate-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/knowngate-com/vendors/knowngate-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/knowngate-com-vendors.yml
- group: auth
  href: https://artifacts.apis.io/knowngate-com/security/knowngate-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/knowngate-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.knowngate.com/
- group: docs
  title: ''
  type: Documentation
  url: https://www.knowngate.com/developers
- group: docs
  title: ''
  type: APIReference
  url: https://www.knowngate.com/developers
- group: start
  title: ''
  type: GettingStarted
  url: https://www.knowngate.com/signup
- group: start
  title: ''
  type: SignUp
  url: https://www.knowngate.com/signup
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.knowngate.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.knowngate.com/privacy
created: '2026-11-13'
description: KnownGate provides a free, AI‑powered service that checks food labels, menus and ingredient lists for allergens, nutrition limits and other health concerns. Users can submit product information or restaurant dishes and receive a clear yes/no answer with source citations and timestamps. The platform emphasizes privacy, no account required, and offers an API for developers to integrate these checks into apps, services or kitchen workflows.
json_schemas:
- name: PostApiKnowngateV0CheckItemRequest
  property_count: 3
  slug: knowngate-com-post-api-knowngate-v0-check-item-request
- name: PostApiKnowngateV0CheckItemResponse
  property_count: 9
  slug: knowngate-com-post-api-knowngate-v0-check-item-response
- name: PostV0CheckItemRequest
  property_count: 3
  slug: knowngate-com-post-v0-check-item-request
- name: PostV0CheckItemResponse
  property_count: 6
  slug: knowngate-com-post-v0-check-item-response
jsonld:
- class_count: 4
  name: Knowngate Com Context
  property_count: 12
  slug: knowngate-com-context
layout: provider
modified: '2026-11-13'
name: KnownGate
nav: Providers
network: true
overview: 'KnownGate is listed with 2 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Food, Artificial Intelligence, Health, and Free.


  The KnownGate catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  KnownGate''s developer surface includes documentation, API reference, getting-started guide, signup flow, and 14 more developer resources.'
random_paper: 18
rules:
- authorship: generated
  effective_rule_count: 74
  extends:
  - spectral:oas
  name: KnownGate API Rules
  rule_count: 33
  severity_counts:
    error: 31
    hint: 0
    info: 1
    warn: 1
  slug: knowngate-com-rules
score:
  band: thin
  composite: 26.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.19
      facet: regulatory
      mean: 12.1
      score: 10.8
      weight: 0.15
    base: 26.72
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 26.53
  coverage:
    artifact_dirs: 19
    catalog_earned: 47.8
    catalog_earned_first_party: 0.0
    catalog_gap: 67.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 27.7
    contract_governance: 35.6
    contract_quality: 24.6
    developer_ergonomics: 27.9
    discoverability: 51.8
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 26.5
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
    - jurisdiction: US
      standard: ccpa
    jurisdictions_satisfied: 1
    matched_via: tags
    regime: Health
    regime_id: health
    score: 10.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/knowngate-com/knowngate-com-2026-12-08T223145.png
security:
- kind: domain-security
  name: KnownGate Domain Security
  slug: knowngate-com-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC
slug: knowngate-com
tags:
- Food
- Artificial Intelligence
- Health
- Free
website: https://www.knowngate.com/
---
