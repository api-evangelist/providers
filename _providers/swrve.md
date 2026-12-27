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
    well_known_catalog: false
  schema_version: '0.2'
  score: 14.8
  scored_at: '2026-12-26'
api_count: 1
apis:
- baseURL: https://dashboard.swrve.com
  baseurl_source: declared
  description: Swrve API as documented publicly. Contract generated from the documentation by API Evangelist (2026-12-21); not the provider's own document.
  name: Swrve API
  slug: swrve-api
artifact_total: 8
common:
- group: design
  href: https://artifacts.apis.io/swrve/rules/swrve-rules.yml
  title: ''
  type: Spectral
  url: rules/swrve-rules.yml
- group: design
  href: https://artifacts.apis.io/swrve/json-ld/swrve-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/swrve-context.jsonld
- group: design
  href: https://artifacts.apis.io/swrve/vocabulary/swrve-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/swrve-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/swrve/data-model/swrve-data-model.yml
  title: ''
  type: DataModel
  url: data-model/swrve-data-model.yml
- group: design
  href: https://artifacts.apis.io/swrve/conformance/swrve-conformance.yml
  title: ''
  type: Conformance
  url: conformance/swrve-conformance.yml
- group: other
  href: https://artifacts.apis.io/swrve/hosts/swrve-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/swrve-hosts.yml
- group: other
  href: https://artifacts.apis.io/swrve/vendors/swrve-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/swrve-vendors.yml
- group: build
  href: https://artifacts.apis.io/swrve/packages/swrve-packages.yml
  title: ''
  type: SDKs
  url: packages/swrve-packages.yml
- group: build
  href: https://artifacts.apis.io/swrve/packages/swrve-packages.yml
  title: ''
  type: Packages
  url: packages/swrve-packages.yml
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.messagegears.com/llms-accelerator-getting-started.txt
- group: docs
  title: ''
  type: Documentation
  url: https://developer.swrve.com/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://docs.messagegears.com/swrve-welcome
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/Swrve
- group: auth
  href: https://artifacts.apis.io/swrve/security/swrve-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/swrve-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://swrve.com
created: '2026-12-18'
description: 'Swrve is a company surfaced via the API Evangelist harvest backlog (source: secondary-market) and added to the network as a stub for full-pipeline profiling.'
json_schemas:
- name: PostPushResponse
  property_count: 3
  slug: swrve-post-push-response
- name: Post1BatchRequest
  property_count: 2
  slug: swrve-post1-batch-request
- name: Post1IapRequest
  property_count: 1
  slug: swrve-post1-iap-request
- name: Post1MultiUserBatchRequest
  property_count: 2
  slug: swrve-post1-multi-user-batch-request
jsonld:
- class_count: 4
  name: Swrve Context
  property_count: 5
  slug: swrve-context
layout: provider
modified: '2026-12-18'
name: Swrve
nav: Providers
network: true
overview: 'Swrve is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company.


  The Swrve catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Swrve''s developer surface includes getting-started guide, documentation, and 13 more developer resources.'
random_paper: 7
rules:
- authorship: generated
  effective_rule_count: 87
  extends:
  - spectral:oas
  name: Swrve API Rules
  rule_count: 46
  severity_counts:
    error: 44
    hint: 0
    info: 1
    warn: 1
  slug: swrve-rules
score:
  band: emerging
  composite: 19.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.23
      facet: regulatory
      mean: 15.1
      score: 6.9
      weight: 0.15
    base: 21.14
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 19.91
  coverage:
    artifact_dirs: 16
    catalog_earned: 44.8
    catalog_earned_first_party: 0.0
    catalog_gap: 70.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 0.0
    contract_governance: 22.0
    contract_quality: 23.9
    developer_ergonomics: 37.2
    discoverability: 44.6
    operational_transparency: 4.8
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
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
    score: 6.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Swrve Domain Security
  slug: swrve-domain-security
  summary_line: DMARC
slug: swrve
tags:
- Company
website: https://swrve.com
---
