---
access_model:
  confidence: low
  label: Freemium
  onboarding: unknown
  pricing: freemium
  public: false
  source:
  - plans
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-ready
  band_gated_from: agent-native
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
    mcp_registry_listing: hosted
    mcp_server: documented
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
    well_known_catalog: true
  schema_version: '0.2'
  score: 39.3
  scored_at: '2026-12-26'
api_count: 2
apis:
- description: Doseedo provides a session suite for music creators with tools for audio conversion, separation, transcription, and editing across DAWs.
  name: Doseedo API
  slug: doseedo-api
- baseURL: https://api.doseedo.com
  baseurl_source: declared
  description: 'Doseedo API as documented publicly: 8 operations. Contract generated from the documentation by API Evangelist (2026-11-05); not the provider''s own document.'
  name: Doseedo API
  slug: doseedo-com-api
artifact_total: 12
common:
- group: other
  href: https://artifacts.apis.io/doseedo-com/capabilities/doseedo-com-capability-edges.yml
  title: Doseedo Business Capability Map
  type: CapabilityMap
  url: capabilities/doseedo-com-capability-edges.yml
- group: commercial
  href: https://artifacts.apis.io/doseedo-com/plans/doseedo-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/doseedo-com-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/doseedo-com/rules/doseedo-com-rules.yml
  title: ''
  type: Spectral
  url: rules/doseedo-com-rules.yml
- group: design
  href: https://artifacts.apis.io/doseedo-com/json-ld/doseedo-com-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/doseedo-com-context.jsonld
- group: design
  href: https://artifacts.apis.io/doseedo-com/vocabulary/doseedo-com-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/doseedo-com-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/doseedo-com/data-model/doseedo-com-data-model.yml
  title: ''
  type: DataModel
  url: data-model/doseedo-com-data-model.yml
- group: auth
  title: ''
  type: Security
  url: https://doseedo.com/terms
- group: design
  href: https://artifacts.apis.io/doseedo-com/conformance/doseedo-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/doseedo-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/doseedo-com/llms/doseedo-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/doseedo-com-llms.txt
- group: agent
  href: https://artifacts.apis.io/doseedo-com/mcp/doseedo-com-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/doseedo-com-mcp.yml
- group: auth
  href: https://artifacts.apis.io/doseedo-com/well-known/doseedo-com-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/doseedo-com-security.txt
- group: auth
  href: https://artifacts.apis.io/doseedo-com/well-known/doseedo-com-api-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/doseedo-com-api-security.txt
- group: agent
  href: https://artifacts.apis.io/doseedo-com/well-known/doseedo-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/doseedo-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/doseedo-com/hosts/doseedo-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/doseedo-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/doseedo-com/vendors/doseedo-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/doseedo-com-vendors.yml
- group: operate
  title: ''
  type: Support
  url: https://doseedo.com/help
- group: auth
  href: https://artifacts.apis.io/doseedo-com/security/doseedo-com-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/doseedo-com-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/doseedo-com/security/doseedo-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/doseedo-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://doseedo.com/
- group: docs
  title: ''
  type: Documentation
  url: https://doseedo.com/docs
- group: commercial
  title: ''
  type: Pricing
  url: https://doseedo.com/pricing
- group: company
  title: ''
  type: Blog
  url: https://doseedo.com/blog
- group: start
  title: ''
  type: SignUp
  url: https://doseedo.com/sign-up
- group: commercial
  title: ''
  type: TermsOfService
  url: https://doseedo.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://doseedo.com/privacy
coverage:
  checked: '2026-11-06'
  detail: Documentation is a JavaScript-rendered site with no accessible OpenAPI or other machine-readable contract.
  evidence:
  - status: 200
    url: https://doseedo.com/docs
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-05'
description: Doseedo provides a session suite for music creators, offering tools to convert, separate, transcribe, and edit audio sessions across popular DAWs. Users can convert audio files into stems, extract MIDI, and remix tracks using web‑based and desktop applications. The platform includes a studio environment, film‑scoring tools, and a pricing model with free credits and paid plans, supporting multiple languages and platforms.
image: https://doseedo.com/og/home.jpg
json_schemas:
- name: GetApiJobsIdEventsResponse
  property_count: 1
  slug: doseedo-com-get-api-jobs-id-events-response
- name: GetApiJobsIdResponse
  property_count: 4
  slug: doseedo-com-get-api-jobs-id-response
- name: GetApiJobsKindsRenderMidiResponse
  property_count: 1
  slug: doseedo-com-get-api-jobs-kinds-render-midi-response
- name: PostApiJobsRequest
  property_count: 2
  slug: doseedo-com-post-api-jobs-request
jsonld:
- class_count: 4
  name: Doseedo Com Context
  property_count: 6
  slug: doseedo-com-context
layout: provider
mcp_servers:
- description: Remote MCP server at api.doseedo.com.
  name: Doseedo MCP Server
  slug: doseedo-com-mcp-yml
modified: '2026-11-05'
name: Doseedo
nav: Providers
network: true
overview: 'Doseedo is listed with 2 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Music, Audio, Production, and Tools.


  The Doseedo catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Doseedo''s developer surface includes support, documentation, pricing, engineering blog, signup flow, and 20 more developer resources.'
plans:
- name: Doseedo Plans Pricing
  plan_count: 4
  slug: doseedo-com-plans-pricing
random_paper: 23
rules:
- authorship: generated
  effective_rule_count: 86
  extends:
  - spectral:oas
  name: Doseedo API Rules
  rule_count: 45
  severity_counts:
    error: 43
    hint: 0
    info: 1
    warn: 1
  slug: doseedo-com-rules
score:
  band: thin
  composite: 37.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.7
      facet: regulatory
      mean: 15.1
      score: 33.1
      weight: 0.15
    base: 34.75
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 37.45
  coverage:
    artifact_dirs: 20
    catalog_earned: 63.8
    catalog_earned_first_party: 12.0
    catalog_gap: 51.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 61.7
    contract_governance: 35.6
    contract_quality: 23.9
    developer_ergonomics: 16.3
    discoverability: 76.7
    operational_transparency: 9.5
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 37.5
  provenance:
    conformance: first-party
    contracts:
      callable: 100.0
      derived: 1
      marker_coverage: 100.0
      total: 1
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 33.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Doseedo Domain Security
  slug: doseedo-com-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Doseedo Vulnerability Disclosure
  slug: doseedo-com-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: doseedo-com
tags:
- Company
- Music
- Audio
- Production
- Tools
- Software-as-a-Service
website: https://doseedo.com/
---
