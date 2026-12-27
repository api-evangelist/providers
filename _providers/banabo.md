---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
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
    consent_identity: signal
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
    pagination_ratio: paginated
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
  score: 24.0
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Banabo API as documented publicly. Contract generated from the documentation by API Evangelist (2026-12-10); not the provider's own document.
  name: Banabo API
  slug: banabo-api
artifact_total: 8
common:
- group: agent
  href: https://artifacts.apis.io/banabo/well-known/banabo-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/banabo-well-known.yml
- group: other
  href: https://artifacts.apis.io/banabo/vendors/banabo-vendors.yml
  title: ''
  type: Vendors
  url: vendors/banabo-vendors.yml
- group: design
  href: https://artifacts.apis.io/banabo/rules/banabo-rules.yml
  title: ''
  type: Spectral
  url: rules/banabo-rules.yml
- group: design
  href: https://artifacts.apis.io/banabo/json-ld/banabo-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/banabo-context.jsonld
- group: design
  href: https://artifacts.apis.io/banabo/vocabulary/banabo-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/banabo-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/banabo/data-model/banabo-data-model.yml
  title: ''
  type: DataModel
  url: data-model/banabo-data-model.yml
- group: design
  href: https://artifacts.apis.io/banabo/conventions/banabo-conventions.yml
  title: ''
  type: Conventions
  url: conventions/banabo-conventions.yml
- group: auth
  href: https://artifacts.apis.io/banabo/authentication/banabo-authentication.yml
  title: ''
  type: Authentication
  url: authentication/banabo-authentication.yml
- group: design
  href: https://artifacts.apis.io/banabo/conformance/banabo-conformance.yml
  title: ''
  type: Conformance
  url: conformance/banabo-conformance.yml
- group: agent
  href: https://artifacts.apis.io/banabo/llms/banabo-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/banabo-llms.txt
- group: other
  href: https://artifacts.apis.io/banabo/hosts/banabo-hosts.yml
  title: ''
  type: Hosts
  url: hosts/banabo-hosts.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://strinkl.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://strinkl.com/privacy
- group: start
  title: ''
  type: Login
  url: https://strinkl.com/sign-in
- group: docs
  title: ''
  type: Documentation
  url: https://docs.strinkl.com/
- group: auth
  href: https://artifacts.apis.io/banabo/security/banabo-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/banabo-domain-security.yml
coverage:
  detail: the company serves an API surface but requires credentials before any description of it can be read
  evidence:
  - status: 401
    url: https://strinkl.com/api/mcp
  - status: 200
    url: https://www.banabo.io/
  reason: partner-login
  state: gated
created: '2026-12-10'
description: Strinkl provides a platform for creators and brands to manage content programs, offering real‑time analytics, attribution, and automated payouts. It enables brands to track performance across social channels, run UGC campaigns, manage affiliate and influencer partnerships, and streamline creator payments. The service operates under Anita Labs, Inc.
image: https://strinkl.com/preview.png
json_schemas:
- name: GetEventsResponse
  property_count: 1
  slug: banabo-get-events-response
- name: GetLinksResponse
  property_count: 1
  slug: banabo-get-links-response
- name: GetTagsResponse
  property_count: 1
  slug: banabo-get-tags-response
jsonld:
- class_count: 3
  name: Banabo Context
  property_count: 1
  slug: banabo-context
layout: provider
modified: '2026-12-10'
name: Banabo
nav: Providers
network: true
overview: 'Banabo is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Content Analytics and Creator Payments.


  The Banabo catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Banabo''s developer surface includes authentication, documentation, and 14 more developer resources.'
random_paper: 11
rules:
- authorship: generated
  effective_rule_count: 80
  extends:
  - spectral:oas
  name: Banabo API Rules
  rule_count: 39
  severity_counts:
    error: 37
    hint: 0
    info: 1
    warn: 1
  slug: banabo-rules
score:
  band: emerging
  composite: 23.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.36
      facet: regulatory
      mean: 19.5
      score: 17.1
      weight: 0.15
    base: 23.5
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 23.14
  coverage:
    artifact_dirs: 18
    catalog_earned: 46.8
    catalog_earned_first_party: 0.0
    catalog_gap: 68.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 27.7
    contract_governance: 22.0
    contract_quality: 22.4
    developer_ergonomics: 20.9
    discoverability: 55.4
    operational_transparency: 0.0
  previous_composite: 23.1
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
    matched_via: tags
    regime: Payments
    regime_id: payments
    score: 17.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: Banabo Authentication
  slug: banabo-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: Banabo Domain Security
  slug: banabo-domain-security
  summary_line: TLSv1.3 · DMARC
slug: banabo
tags:
- Content Analytics
- Creator Payments
---
