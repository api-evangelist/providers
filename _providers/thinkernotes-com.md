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
- baseURL: https://thinkernotes.com
  baseurl_source: declared
  description: ThinkerNotes API as documented publicly. Contract generated from the documentation by API Evangelist (2026-11-26); not the provider's own document.
  name: ThinkerNotes API
  slug: thinkernotes-com-api
artifact_total: 11
common:
- group: design
  href: https://artifacts.apis.io/thinkernotes-com/rules/thinkernotes-com-rules.yml
  title: ''
  type: Spectral
  url: rules/thinkernotes-com-rules.yml
- group: design
  href: https://artifacts.apis.io/thinkernotes-com/json-ld/thinkernotes-com-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/thinkernotes-com-context.jsonld
- group: design
  href: https://artifacts.apis.io/thinkernotes-com/vocabulary/thinkernotes-com-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/thinkernotes-com-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/thinkernotes-com/data-model/thinkernotes-com-data-model.yml
  title: ''
  type: DataModel
  url: data-model/thinkernotes-com-data-model.yml
- group: auth
  href: https://artifacts.apis.io/thinkernotes-com/authentication/thinkernotes-com-authentication.yml
  title: ''
  type: Authentication
  url: authentication/thinkernotes-com-authentication.yml
- group: design
  href: https://artifacts.apis.io/thinkernotes-com/conformance/thinkernotes-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/thinkernotes-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/thinkernotes-com/well-known/thinkernotes-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/thinkernotes-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/thinkernotes-com/hosts/thinkernotes-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/thinkernotes-com-hosts.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://thinkernotes.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://thinkernotes.com/privacy
- group: start
  title: ''
  type: GettingStarted
  url: https://thinkernotes.com/docs/developers
- group: auth
  href: https://artifacts.apis.io/thinkernotes-com/security/thinkernotes-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/thinkernotes-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://thinkernotes.com/
- group: docs
  title: ''
  type: Documentation
  url: https://thinkernotes.com/docs
- group: company
  title: ''
  type: Blog
  url: https://thinkernotes.com/blog
coverage:
  checked: '2026-11-26'
  detail: The provider's documentation lists the Base URL https://thinkernotes.com/api/v1 but no OpenAPI or other machine‑readable contract is available.
  evidence:
  - status: 200
    url: https://thinkernotes.com/docs/api
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-26'
description: ThinkerNotes is a platform designed for founders and knowledge workers to capture, organize, and retrieve insights from books, podcasts, and customer conversations. By storing these learnings in a searchable system, the service helps users continuously apply past knowledge to new challenges, fostering better decision‑making and sustained growth. The tool emphasizes privacy, ensuring that what users work out stays worked out, and integrates with daily workflows to surface relevant information at the right moment.
image: https://thinkernotes.com/assets/landing/social-aea7515e29ffddfa9cc2ea5872dd3f102216fb4db2f12d1585321c6fe7786e30.png
json_schemas:
- name: GetCollectionsIdResponse
  property_count: 10
  slug: thinkernotes-com-get-collections-id-response
- name: PatchCollectionsIdRequest
  property_count: 9
  slug: thinkernotes-com-patch-collections-id-request
- name: PostCollectionsRequest
  property_count: 9
  slug: thinkernotes-com-post-collections-request
- name: PostMcpRequest
  property_count: 6
  slug: thinkernotes-com-post-mcp-request
- name: PostMcpResponse
  property_count: 6
  slug: thinkernotes-com-post-mcp-response
- name: PostNotesRequest
  property_count: 4
  slug: thinkernotes-com-post-notes-request
jsonld:
- class_count: 29
  name: Thinkernotes Com Context
  property_count: 28
  slug: thinkernotes-com-context
layout: provider
modified: '2026-11-26'
name: ThinkerNotes
nav: Providers
network: true
overview: 'ThinkerNotes is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Knowledge Management, Founders, Productivity, Software-as-a-Service, and Personal Knowledge Base.


  The ThinkerNotes catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  ThinkerNotes'' developer surface includes authentication, getting-started guide, documentation, engineering blog, and 11 more developer resources.'
random_paper: 34
rules:
- authorship: generated
  effective_rule_count: 89
  extends:
  - spectral:oas
  name: ThinkerNotes API Rules
  rule_count: 48
  severity_counts:
    error: 44
    hint: 0
    info: 3
    warn: 1
  slug: thinkernotes-com-rules
score:
  band: thin
  composite: 27.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.87
      facet: regulatory
      mean: 15.1
      score: 20.9
      weight: 0.15
    base: 26.85
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 27.73
  coverage:
    artifact_dirs: 19
    catalog_earned: 62.8
    catalog_earned_first_party: 0.0
    catalog_gap: 52.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 17.0
    contract_governance: 22.0
    contract_quality: 28.9
    developer_ergonomics: 34.9
    discoverability: 66.1
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 27.7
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
    score: 20.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: ThinkerNotes Authentication
  slug: thinkernotes-com-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: ThinkerNotes Domain Security
  slug: thinkernotes-com-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: thinkernotes-com
tags:
- Knowledge Management
- Founders
- Productivity
- Software-as-a-Service
- Personal Knowledge Base
website: https://thinkernotes.com/
---
