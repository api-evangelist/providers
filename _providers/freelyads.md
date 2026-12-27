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
- description: A single-request API for AI agents and bulk posting tools to submit listings without registration. Supports JSON or multipart and a test mode that validates without writing to the database.
  name: Agent Post API
  slug: agent-post-api
- baseURL: https://freelyads.com
  baseurl_source: declared
  description: FreelyADS API as documented publicly. Contract generated from the documentation by API Evangelist (2026-12-04); not the provider's own document.
  name: FreelyADS API
  slug: freelyads-api
artifact_total: 7
common:
- group: design
  href: https://artifacts.apis.io/freelyads/rules/freelyads-rules.yml
  title: ''
  type: Spectral
  url: rules/freelyads-rules.yml
- group: design
  href: https://artifacts.apis.io/freelyads/json-ld/freelyads-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/freelyads-context.jsonld
- group: design
  href: https://artifacts.apis.io/freelyads/vocabulary/freelyads-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/freelyads-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/freelyads/data-model/freelyads-data-model.yml
  title: ''
  type: DataModel
  url: data-model/freelyads-data-model.yml
- group: design
  href: https://artifacts.apis.io/freelyads/conformance/freelyads-conformance.yml
  title: ''
  type: Conformance
  url: conformance/freelyads-conformance.yml
- group: other
  href: https://artifacts.apis.io/freelyads/hosts/freelyads-hosts.yml
  title: ''
  type: Hosts
  url: hosts/freelyads-hosts.yml
- group: other
  href: https://artifacts.apis.io/freelyads/vendors/freelyads-vendors.yml
  title: ''
  type: Vendors
  url: vendors/freelyads-vendors.yml
- group: start
  title: ''
  type: GettingStarted
  url: https://freelyads.com/ads/9676u00001385.htm
- group: auth
  href: https://artifacts.apis.io/freelyads/security/freelyads-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/freelyads-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://freelyads.com/
- group: docs
  title: ''
  type: Documentation
  url: https://freelyads.com/api.htm
coverage:
  checked: '2026-12-04'
  detail: Documentation page https://freelyads.com/api.htm provides API info but no machine‑readable contract.
  evidence:
  - status: 200
    url: https://freelyads.com/api.htm
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-12-04'
description: FreelyADS is a free B2B classifieds platform that allows businesses to post advertisements without registration or login. Users can quickly create product, service, or business listings that reach a global audience. The service emphasizes ease of use, no country limits, and offers an Agent Post API for automated posting and testing modes. It aims to simplify B2B advertising and connect sellers with potential buyers efficiently.
image: https://freelyads.com/pics/og-cover.png
json_schemas:
- name: PostAgentpostRequest
  property_count: 10
  slug: freelyads-post-agentpost-request
- name: PostAgentpostResponse
  property_count: 8
  slug: freelyads-post-agentpost-response
jsonld:
- class_count: 2
  name: Freelyads Context
  property_count: 18
  slug: freelyads-context
layout: provider
modified: '2026-12-04'
name: FreelyADS
nav: Providers
network: true
overview: 'FreelyADS is listed with 2 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include B2B, Classifieds, Advertising, and Free Posting.


  The FreelyADS catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  FreelyADS''s developer surface includes getting-started guide, documentation, and 9 more developer resources.'
random_paper: 39
rules:
- authorship: generated
  effective_rule_count: 77
  extends:
  - spectral:oas
  name: FreelyADS API Rules
  rule_count: 36
  severity_counts:
    error: 34
    hint: 0
    info: 1
    warn: 1
  slug: freelyads-rules
score:
  band: emerging
  composite: 17.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.41
      facet: regulatory
      mean: 15.1
      score: 5.7
      weight: 0.15
    base: 19.01
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 17.6
  coverage:
    artifact_dirs: 15
    catalog_earned: 54.8
    catalog_earned_first_party: 0.0
    catalog_gap: 60.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 0.0
    contract_governance: 22.0
    contract_quality: 25.9
    developer_ergonomics: 20.9
    discoverability: 57.1
    operational_transparency: 0.0
  previous_composite: 17.6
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
    score: 5.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/freelyads/freelyads-2026-12-08T210758.png
security:
- kind: domain-security
  name: FreelyADS Domain Security
  slug: freelyads-domain-security
  summary_line: TLSv1.3 · HSTS
slug: freelyads
tags:
- B2B
- Classifieds
- Advertising
- Free Posting
website: https://freelyads.com/
---
