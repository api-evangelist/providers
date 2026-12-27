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
  - authentication
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: bearer
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: verified
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: verified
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
  score: 27.5
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 1
  human_in_the_loop: 0
  name: ClipVault Agentic Access
  operation_count: 3
  slug: clipvaultsave-com-agentic-access
  summary_line: 3 operations · 1 acting
api_count: 1
apis:
- baseURL: https://clipvaultsave.com
  baseurl_source: declared
  description: The Keys API from ClipVault, for keys.
  name: ClipVault Keys API
  slug: clipvaultsave-com-keys-api
- baseURL: https://clipvaultsave.com
  baseurl_source: declared
  description: The Parse API from ClipVault, for parse.
  name: ClipVault Parse API
  slug: clipvaultsave-com-parse-api
- baseURL: https://clipvaultsave.com
  baseurl_source: declared
  description: The Usage API from ClipVault, for usage.
  name: ClipVault Usage API
  slug: clipvaultsave-com-usage-api
artifact_total: 12
common:
- group: agent
  href: https://artifacts.apis.io/clipvaultsave-com/agentic-access/clipvaultsave-com-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/clipvaultsave-com-agentic-access.yml
- group: design
  href: https://artifacts.apis.io/clipvaultsave-com/rules/clipvaultsave-com-rules.yml
  title: ''
  type: Spectral
  url: rules/clipvaultsave-com-rules.yml
- group: design
  href: https://artifacts.apis.io/clipvaultsave-com/json-ld/clipvaultsave-com-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/clipvaultsave-com-context.jsonld
- group: design
  href: https://artifacts.apis.io/clipvaultsave-com/vocabulary/clipvaultsave-com-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/clipvaultsave-com-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/clipvaultsave-com/data-model/clipvaultsave-com-data-model.yml
  title: ''
  type: DataModel
  url: data-model/clipvaultsave-com-data-model.yml
- group: auth
  href: https://artifacts.apis.io/clipvaultsave-com/authentication/clipvaultsave-com-authentication.yml
  title: ''
  type: Authentication
  url: authentication/clipvaultsave-com-authentication.yml
- group: design
  href: https://artifacts.apis.io/clipvaultsave-com/errors/clipvaultsave-com-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/clipvaultsave-com-problem-types.yml
- group: design
  href: https://artifacts.apis.io/clipvaultsave-com/conformance/clipvaultsave-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/clipvaultsave-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/clipvaultsave-com/llms/clipvaultsave-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/clipvaultsave-com-llms.txt
- group: other
  href: https://artifacts.apis.io/clipvaultsave-com/hosts/clipvaultsave-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/clipvaultsave-com-hosts.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://clipvaultsave.com/terms.html
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://clipvaultsave.com/privacy.html
- group: auth
  href: https://artifacts.apis.io/clipvaultsave-com/security/clipvaultsave-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/clipvaultsave-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://clipvaultsave.com
- group: docs
  title: ''
  type: Documentation
  url: https://clipvaultsave.com/api
created: '2026-12-14'
description: ClipVault provides a free service that resolves public video links from 31 platforms—including TikTok, Douyin, Instagram, and others—into direct media URLs and metadata. Users can make up to 50 requests per day without registration. The API returns JSON with fields such as video URL, title, thumbnail, and duration, enabling developers to embed video content seamlessly.
json_schemas:
- name: KeyCreated
  property_count: 5
  slug: clipvaultsave-com-key-created
- name: ParseRequest
  property_count: 2
  slug: clipvaultsave-com-parse-request
- name: ParseResponse
  property_count: 12
  slug: clipvaultsave-com-parse-response
- name: Usage
  property_count: 5
  slug: clipvaultsave-com-usage
jsonld:
- class_count: 5
  name: Clipvaultsave Com Context
  property_count: 20
  slug: clipvaultsave-com-context
layout: provider
modified: '2026-12-14'
name: ClipVault
nav: Providers
network: true
overview: 'ClipVault publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 3 APIs: Keys API, Parse API, and Usage API. Tagged areas include Video, Media, Free, and Resolver.


  The ClipVault catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  ClipVault''s developer surface includes authentication, documentation, and 13 more developer resources.'
random_paper: 15
rules:
- authorship: generated
  effective_rule_count: 88
  extends:
  - spectral:oas
  name: ClipVault API Rules
  rule_count: 47
  severity_counts:
    error: 45
    hint: 0
    info: 1
    warn: 1
  slug: clipvaultsave-com-rules
score:
  band: thin
  composite: 33.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.59
      facet: regulatory
      mean: 15.1
      score: 19.0
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 33.82
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 33.69
  coverage:
    artifact_dirs: 20
    catalog_earned: 55.8
    catalog_earned_first_party: 0.0
    catalog_gap: 59.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 17.0
    contract_governance: 22.0
    contract_quality: 70.1
    developer_ergonomics: 20.9
    discoverability: 60.7
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 33.7
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 3
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 19.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
security:
- kind: authentication
  name: ClipVault Authentication
  slug: clipvaultsave-com-authentication
  summary_line: 2 schemes
- kind: domain-security
  name: ClipVault Domain Security
  slug: clipvaultsave-com-domain-security
  summary_line: TLSv1.3 · HSTS
slug: clipvaultsave-com
tags:
- Video
- Media
- Free
- Resolver
website: https://clipvaultsave.com
---
