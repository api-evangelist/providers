---
access_model:
  confidence: low
  label: Paid
  onboarding: unknown
  pricing: paid
  public: false
  source:
  - plans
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
    operation_distinctiveness: distinct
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
  score: 16.9
  scored_at: '2026-12-26'
api_count: 2
apis:
- description: MusicAtlas provides REST APIs for music search, discovery, and analytics.
  name: MusicAtlas API
  slug: musicatlas-api
- description: 'MusicAtlas API as documented publicly: 10 operations. Contract generated from the documentation by API Evangelist (2026-11-18); not the provider''s own document.'
  name: MusicAtlas API
  slug: musicatlas-ai-api
artifact_total: 11
common:
- group: other
  href: https://artifacts.apis.io/musicatlas-ai/capabilities/musicatlas-ai-capability-edges.yml
  title: MusicAtlas Business Capability Map
  type: CapabilityMap
  url: capabilities/musicatlas-ai-capability-edges.yml
- group: commercial
  href: https://artifacts.apis.io/musicatlas-ai/plans/musicatlas-ai-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/musicatlas-ai-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/musicatlas-ai/rules/musicatlas-ai-rules.yml
  title: ''
  type: Spectral
  url: rules/musicatlas-ai-rules.yml
- group: design
  href: https://artifacts.apis.io/musicatlas-ai/json-ld/musicatlas-ai-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/musicatlas-ai-context.jsonld
- group: design
  href: https://artifacts.apis.io/musicatlas-ai/vocabulary/musicatlas-ai-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/musicatlas-ai-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/musicatlas-ai/data-model/musicatlas-ai-data-model.yml
  title: ''
  type: DataModel
  url: data-model/musicatlas-ai-data-model.yml
- group: auth
  href: https://artifacts.apis.io/musicatlas-ai/security/musicatlas-ai-vulnerability-disclosure.yml
  title: ''
  type: Security
  url: security/musicatlas-ai-vulnerability-disclosure.yml
- group: design
  href: https://artifacts.apis.io/musicatlas-ai/conformance/musicatlas-ai-conformance.yml
  title: ''
  type: Conformance
  url: conformance/musicatlas-ai-conformance.yml
- group: agent
  href: https://artifacts.apis.io/musicatlas-ai/llms/musicatlas-ai-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/musicatlas-ai-llms.txt
- group: other
  href: https://artifacts.apis.io/musicatlas-ai/hosts/musicatlas-ai-hosts.yml
  title: ''
  type: Hosts
  url: hosts/musicatlas-ai-hosts.yml
- group: other
  href: https://artifacts.apis.io/musicatlas-ai/vendors/musicatlas-ai-vendors.yml
  title: ''
  type: Vendors
  url: vendors/musicatlas-ai-vendors.yml
- group: start
  title: ''
  type: SignUp
  url: https://musicatlas.ai/account/signup-login
- group: company
  title: ''
  type: Newsroom
  url: https://musicatlas.ai/press/
- group: docs
  title: ''
  type: Documentation
  url: https://musicatlas.ai/guides/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://musicatlas.ai/developer/
- group: auth
  href: https://artifacts.apis.io/musicatlas-ai/security/musicatlas-ai-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/musicatlas-ai-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/musicatlas-ai/security/musicatlas-ai-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/musicatlas-ai-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://musicatlas.ai/
- group: commercial
  title: ''
  type: Pricing
  url: https://musicatlas.ai/pricing
- group: commercial
  title: ''
  type: TermsOfService
  url: https://musicatlas.ai/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://musicatlas.ai/privacy
coverage:
  checked: '2026-11-18'
  detail: No OpenAPI, AsyncAPI, GraphQL, or other machine‑readable contract was found on the provider's documented API host.
  evidence:
  - status: 0
    url: https://api.musicatlas.ai/openapi.json
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-18'
description: MusicAtlas provides an open music search and discovery infrastructure that powers sonic search, sync discovery, and catalog intelligence. It enables developers to integrate comprehensive music metadata, audio fingerprinting, and recommendation capabilities into applications, supporting a wide range of use cases from streaming services to research platforms. The platform emphasizes open data, scalability, and robust APIs for seamless integration.
image: https://musicatlas.ai/images/musicatlas_preview.jpg
json_schemas:
- name: GetApiSimilarTracksResponse
  property_count: 5
  slug: musicatlas-ai-get-api-similar-tracks-response
- name: PostApiSimilarTracksRequest
  property_count: 2
  slug: musicatlas-ai-post-api-similar-tracks-request
- name: PostPartnerMatchRequest
  property_count: 3
  slug: musicatlas-ai-post-partner-match-request
- name: PostPartnerMatchResponse
  property_count: 1
  slug: musicatlas-ai-post-partner-match-response
jsonld:
- class_count: 4
  name: Musicatlas Ai Context
  property_count: 8
  slug: musicatlas-ai-context
layout: provider
modified: '2026-11-18'
name: MusicAtlas
nav: Providers
network: true
overview: 'MusicAtlas is listed with 2 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Music, Search, Discovery, and Open Data.


  The MusicAtlas catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  MusicAtlas'' developer surface includes signup flow, documentation, pricing, and 18 more developer resources.'
plans:
- name: MusicAtlas Plans Pricing
  plan_count: 8
  slug: musicatlas-ai-plans-pricing
random_paper: 5
rules:
- authorship: generated
  effective_rule_count: 76
  extends:
  - spectral:oas
  name: MusicAtlas API Rules
  rule_count: 35
  severity_counts:
    error: 33
    hint: 0
    info: 1
    warn: 1
  slug: musicatlas-ai-rules
score:
  band: thin
  composite: 32.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.65
      facet: regulatory
      mean: 13.3
      score: 24.3
      weight: 0.15
    base: 31.25
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 32.9
  coverage:
    artifact_dirs: 20
    catalog_earned: 58.8
    catalog_earned_first_party: 12.0
    catalog_gap: 56.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 61.7
    contract_governance: 22.0
    contract_quality: 22.4
    developer_ergonomics: 18.6
    discoverability: 57.1
    operational_transparency: 9.5
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 32.9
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
    regime: Government & Public Sector
    regime_id: government
    score: 24.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: MusicAtlas Domain Security
  slug: musicatlas-ai-domain-security
  summary_line: TLSv1.3 · DMARC
- kind: vulnerability-disclosure
  name: MusicAtlas Vulnerability Disclosure
  slug: musicatlas-ai-vulnerability-disclosure
  summary_line: no policy recorded
slug: musicatlas-ai
tags:
- Music
- Search
- Discovery
- Open Data
website: https://musicatlas.ai/
---
