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
    operation_distinctiveness: na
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
  score: 31.0
  scored_at: '2026-12-26'
api_count: 2
apis:
- description: API reference for FlockFS services
  name: FlockFS API
  slug: flockfs-api
- description: 'flockfs API as documented publicly: 90 operations. Contract generated from the documentation by API Evangelist (2026-11-08); not the provider''s own document.'
  name: flockfs API
  slug: flockfs-com-api
artifact_total: 12
common:
- group: start
  title: ''
  type: GettingStarted
  url: https://flockfs.com/docs/agent-setup
- group: design
  href: https://artifacts.apis.io/flockfs-com/rules/flockfs-com-rules.yml
  title: ''
  type: Spectral
  url: rules/flockfs-com-rules.yml
- group: design
  href: https://artifacts.apis.io/flockfs-com/json-ld/flockfs-com-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/flockfs-com-context.jsonld
- group: design
  href: https://artifacts.apis.io/flockfs-com/vocabulary/flockfs-com-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/flockfs-com-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/flockfs-com/data-model/flockfs-com-data-model.yml
  title: ''
  type: DataModel
  url: data-model/flockfs-com-data-model.yml
- group: auth
  href: https://artifacts.apis.io/flockfs-com/authentication/flockfs-com-authentication.yml
  title: ''
  type: Authentication
  url: authentication/flockfs-com-authentication.yml
- group: design
  href: https://artifacts.apis.io/flockfs-com/conformance/flockfs-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/flockfs-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/flockfs-com/well-known/flockfs-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/flockfs-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/flockfs-com/hosts/flockfs-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/flockfs-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/flockfs-com/vendors/flockfs-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/flockfs-com-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://flockfs.com/terms/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://flockfs.com/privacy/
- group: auth
  href: https://artifacts.apis.io/flockfs-com/security/flockfs-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/flockfs-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://flockfs.com/
- group: docs
  title: ''
  type: Documentation
  url: https://flockfs.com/docs/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://flockfs.com/docs/
coverage:
  detail: the company serves an API surface but requires credentials before any description of it can be read
  evidence:
  - status: 401
    url: https://app.flockfs.com/mcp
  - status: 200
    url: https://flockfs.com/
  reason: partner-login
  state: gated
created: '2026-11-08'
description: FlockFS provides a real-time, multiplayer filesystem enabling both humans and AI agents to collaboratively edit shared files. The platform offers live synchronization, turn‑taking edits, and undo capabilities, positioning itself as a shared brain for people and their AI agents. It aims to simplify collaborative workflows across distributed teams and autonomous agents.
image: https://flockfs.com/og.png
json_schemas:
- name: GetApiBillingResponse
  property_count: 10
  slug: flockfs-com-get-api-billing-response
- name: GetApiMeResponse
  property_count: 10
  slug: flockfs-com-get-api-me-response
- name: GetApiSTokenResponse
  property_count: 7
  slug: flockfs-com-get-api-stoken-response
- name: PostApiTokensRequest
  property_count: 5
  slug: flockfs-com-post-api-tokens-request
- name: PostEntriesRequest
  property_count: 6
  slug: flockfs-com-post-entries-request
- name: PostShareLinksResponse
  property_count: 11
  slug: flockfs-com-post-share-links-response
jsonld:
- class_count: 119
  name: Flockfs Com Context
  property_count: 125
  slug: flockfs-com-context
layout: provider
modified: '2026-11-08'
name: flockfs
nav: Providers
network: true
overview: 'flockfs is listed with 2 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Real-Time, Filesystem, Collaboration, and Artificial Intelligence.


  The flockfs catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  flockfs'' developer surface includes getting-started guide, authentication, documentation, and 13 more developer resources.'
random_paper: 28
rules:
- authorship: generated
  effective_rule_count: 85
  extends:
  - spectral:oas
  name: flockfs API Rules
  rule_count: 44
  severity_counts:
    error: 39
    hint: 0
    info: 2
    warn: 3
  slug: flockfs-com-rules
score:
  band: thin
  composite: 27.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.19
      facet: regulatory
      mean: 15.1
      score: 16.4
      weight: 0.15
    base: 27.35
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 27.55
  coverage:
    artifact_dirs: 17
    catalog_earned: 57.8
    catalog_earned_first_party: 0.0
    catalog_gap: 57.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 17.0
    contract_governance: 22.0
    contract_quality: 28.9
    developer_ergonomics: 41.9
    discoverability: 57.1
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 27.6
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
    score: 16.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/flockfs-com/flockfs-com-2026-12-08T205951.png
security:
- kind: authentication
  name: flockfs Authentication
  slug: flockfs-com-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: flockfs Domain Security
  slug: flockfs-com-domain-security
  summary_line: TLSv1.3
slug: flockfs-com
tags:
- Company
- Real-Time
- Filesystem
- Collaboration
- Artificial Intelligence
website: https://flockfs.com/
---
