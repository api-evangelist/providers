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
  score: 13.7
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: 'Kaiserunix API as documented publicly: 1 operations. Contract generated from the documentation by API Evangelist (2026-11-14); not the provider''s own document.'
  name: Kaiserunix API
  slug: ksrnyx-top-api
artifact_total: 6
common:
- group: other
  href: https://artifacts.apis.io/ksrnyx-top/capabilities/ksrnyx-top-capability-edges.yml
  title: Kaiserunix Business Capability Map
  type: CapabilityMap
  url: capabilities/ksrnyx-top-capability-edges.yml
- group: design
  href: https://artifacts.apis.io/ksrnyx-top/rules/ksrnyx-top-rules.yml
  title: ''
  type: Spectral
  url: rules/ksrnyx-top-rules.yml
- group: design
  href: https://artifacts.apis.io/ksrnyx-top/json-ld/ksrnyx-top-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/ksrnyx-top-context.jsonld
- group: design
  href: https://artifacts.apis.io/ksrnyx-top/vocabulary/ksrnyx-top-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/ksrnyx-top-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/ksrnyx-top/data-model/ksrnyx-top-data-model.yml
  title: ''
  type: DataModel
  url: data-model/ksrnyx-top-data-model.yml
- group: design
  href: https://artifacts.apis.io/ksrnyx-top/conformance/ksrnyx-top-conformance.yml
  title: ''
  type: Conformance
  url: conformance/ksrnyx-top-conformance.yml
- group: other
  href: https://artifacts.apis.io/ksrnyx-top/hosts/ksrnyx-top-hosts.yml
  title: ''
  type: Hosts
  url: hosts/ksrnyx-top-hosts.yml
- group: other
  href: https://artifacts.apis.io/ksrnyx-top/vendors/ksrnyx-top-vendors.yml
  title: ''
  type: Vendors
  url: vendors/ksrnyx-top-vendors.yml
- group: start
  title: ''
  type: Sandbox
  url: https://ksrnyx.top/console/login
- group: auth
  href: https://artifacts.apis.io/ksrnyx-top/security/ksrnyx-top-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/ksrnyx-top-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://ksrnyx.top/
coverage:
  checked: '2026-11-14'
  detail: OpenAPI endpoint returned HTML page instead of a machine‑readable spec, indicating docs are rendered via JavaScript.
  evidence:
  - status: 200
    url: https://api.ksrnyx.top/openapi.json
  reason: js-rendered-docs
  state: unreadable
created: '2026-11-14'
description: Kaiserunix (ksrnyx.top) is a multimedia and anime logbook platform offering a constructivist anime logbook, music streaming, and community features. The site provides pages for archives, tags, and an about section, and includes a login console. It appears to target creators and fans with a focus on anime, music, and personal logging.
json_schemas:
- name: PostV1ChatCompletionsRequest
  property_count: 4
  slug: ksrnyx-top-post-v1-chat-completions-request
- name: PostV1ChatCompletionsResponse
  property_count: 3
  slug: ksrnyx-top-post-v1-chat-completions-response
jsonld:
- class_count: 2
  name: Ksrnyx Top Context
  property_count: 4
  slug: ksrnyx-top-context
layout: provider
modified: '2026-11-14'
name: Kaiserunix
nav: Providers
network: true
overview: 'Kaiserunix is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Multimedia, Anime, Music, Community, and Logging.


  The Kaiserunix catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Kaiserunix''s developer surface includes sandbox and 10 more developer resources.'
random_paper: 31
rules:
- authorship: generated
  effective_rule_count: 73
  extends:
  - spectral:oas
  name: Kaiserunix API Rules
  rule_count: 32
  severity_counts:
    error: 30
    hint: 0
    info: 1
    warn: 1
  slug: ksrnyx-top-rules
score:
  band: emerging
  composite: 13.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.41
      facet: regulatory
      mean: 15.1
      score: 5.7
      weight: 0.15
    base: 14.95
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 13.54
  coverage:
    artifact_dirs: 16
    catalog_earned: 49.8
    catalog_earned_first_party: 0.0
    catalog_gap: 65.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 0.0
    contract_governance: 22.0
    contract_quality: 22.2
    developer_ergonomics: 7.0
    discoverability: 53.6
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 13.5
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
    score: 5.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/ksrnyx-top/ksrnyx-top-2026-12-08T223518.png
security:
- kind: domain-security
  name: Kaiserunix Domain Security
  slug: ksrnyx-top-domain-security
  summary_line: TLSv1.3
slug: ksrnyx-top
tags:
- Multimedia
- Anime
- Music
- Community
- Logging
website: https://ksrnyx.top/
---
