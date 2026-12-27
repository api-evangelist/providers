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
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: false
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
  score: 21.7
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 3
  human_in_the_loop: 0
  name: V2JSON (SkyV2X) Agentic Access
  operation_count: 6
  slug: v2json-agentic-access
  summary_line: 6 operations · 3 acting
api_count: 2
apis:
- baseURL: https://v2json.skyv2x.com
  baseurl_source: declared
  description: Supported message types and reference samples.
  name: V2JSON (SkyV2X) Catalog API
  slug: v2json-catalog-api
- baseURL: https://v2json.skyv2x.com
  baseurl_source: declared
  description: The decode API from V2JSON (SkyV2X), for decode.
  name: V2JSON (SkyV2X) Decode API
  slug: v2json-decode-api
- baseURL: https://v2json.skyv2x.com
  baseurl_source: declared
  description: Decoded JSON back to UPER hex.
  name: V2JSON (SkyV2X) Encode API
  slug: v2json-encode-api
- baseURL: https://v2json.skyv2x.com
  baseurl_source: declared
  description: Liveness probe and binary version.
  name: V2JSON (SkyV2X) Operations API
  slug: v2json-operations-api
- baseURL: https://v2json.skyv2x.com
  baseurl_source: declared
  description: Round-trip a hex and report byte-exactness.
  name: V2JSON (SkyV2X) Verify API
  slug: v2json-verify-api
artifact_total: 16
common:
- group: operate
  href: https://artifacts.apis.io/v2json/changelog/v2json-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/v2json-changelog.yml
- group: design
  href: https://artifacts.apis.io/v2json/lifecycle/v2json-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/v2json-lifecycle.yml
- group: auth
  href: https://artifacts.apis.io/v2json/well-known/v2json-skyv2x-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/v2json-skyv2x-security.txt
- group: agent
  href: https://artifacts.apis.io/v2json/well-known/v2json-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/v2json-well-known.yml
- group: auth
  href: https://artifacts.apis.io/v2json/security/v2json-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/v2json-vulnerability-disclosure.yml
- group: operate
  title: ''
  type: StatusPage
  url: https://v2json.skyv2x.com/status
- group: operate
  title: ''
  type: ChangeLog
  url: https://v2json.skyv2x.com/changelog
- group: operate
  title: ''
  type: Deprecation
  url: https://v2json.skyv2x.com/deprecation
- group: auth
  title: ''
  type: Security
  url: https://skyv2x.com/.well-known/security.txt
- group: agent
  href: https://artifacts.apis.io/v2json/agentic-access/v2json-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/v2json-agentic-access.yml
- group: design
  href: https://artifacts.apis.io/v2json/rules/v2json-rules.yml
  title: ''
  type: Spectral
  url: rules/v2json-rules.yml
- group: design
  href: https://artifacts.apis.io/v2json/json-ld/v2json-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/v2json-context.jsonld
- group: design
  href: https://artifacts.apis.io/v2json/vocabulary/v2json-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/v2json-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/v2json/data-model/v2json-data-model.yml
  title: ''
  type: DataModel
  url: data-model/v2json-data-model.yml
- group: design
  href: https://artifacts.apis.io/v2json/errors/v2json-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/v2json-problem-types.yml
- group: design
  href: https://artifacts.apis.io/v2json/conformance/v2json-conformance.yml
  title: ''
  type: Conformance
  url: conformance/v2json-conformance.yml
- group: agent
  href: https://artifacts.apis.io/v2json/llms/v2json-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/v2json-llms.txt
- group: other
  href: https://artifacts.apis.io/v2json/hosts/v2json-hosts.yml
  title: ''
  type: Hosts
  url: hosts/v2json-hosts.yml
- group: auth
  href: https://artifacts.apis.io/v2json/security/v2json-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/v2json-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://v2json.skyv2x.com/
- group: docs
  title: ''
  type: Documentation
  url: https://v2json.skyv2x.com/docs
created: '2026-10-11'
description: V2JSON (SkyV2X) offers a free, public‑access online codec that translates ETSI C‑ITS UPER binary streams used in vehicle‑to‑everything (V2X) communications into human‑readable JSON and back again. The service supports a broad set of standardized message types such as CAM, DENM, CPM, VAM, MAPEM, SPATEM, SREM, SSEM, IVIM and RTCMEM, providing byte‑exact round‑trip verification. It is delivered via a simple REST API with endpoints for decode, encode and verify, requiring no API key or authentication. Comprehensive documentation is hosted through a Swagger UI at /docs, and an interactive web‑based interface lets users experiment with encoding and decoding directly in the browser.
image: https://v2json.skyv2x.com/v2json-asn1-to-json-decoder-v3.jpg
json_schemas:
- name: DecodeRequest
  property_count: 3
  slug: v2json-decode-request
- name: DecodeResponse
  property_count: 5
  slug: v2json-decode-response
- name: EncodeRequest
  property_count: 2
  slug: v2json-encode-request
- name: EncodeResponse
  property_count: 4
  slug: v2json-encode-response
- name: HealthResponse
  property_count: 3
  slug: v2json-health-response
- name: VerifyResponse
  property_count: 5
  slug: v2json-verify-response
jsonld:
- class_count: 11
  name: V2Json Context
  property_count: 25
  slug: v2json-context
layout: provider
modified: '2026-10-11'
name: V2JSON (SkyV2X)
nav: Providers
network: true
overview: 'V2JSON (SkyV2X) publishes 2 API contracts, indexed on the [APIs.io](https://apis.io/) network as 5 APIs, including Catalog API, Decode API, Encode API, and 2 more. Tagged areas include V2X, C-ITS, ETSI, Codec, and Free.


  The V2JSON (SkyV2X) catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  V2JSON (SkyV2X)''s developer surface includes changelog, documentation, and 19 more developer resources.'
random_paper: 10
rules:
- authorship: generated
  effective_rule_count: 95
  extends:
  - spectral:oas
  name: V2JSON (SkyV2X) API Rules
  rule_count: 54
  severity_counts:
    error: 50
    hint: 0
    info: 3
    warn: 1
  slug: v2json-rules
score:
  band: thin
  composite: 35.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.6
      facet: regulatory
      mean: 15.1
      score: 19.1
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 35.89
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 35.78
  coverage:
    artifact_dirs: 23
    catalog_earned: 62.8
    catalog_earned_first_party: 0.0
    catalog_gap: 52.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 0.0
    contract_governance: 22.0
    contract_quality: 65.6
    developer_ergonomics: 9.3
    discoverability: 91.1
    operational_transparency: 45.2
  previous_composite: 35.8
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 5
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 19.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/v2json/v2json-2026-11-03T145554.png
security:
- kind: domain-security
  name: V2JSON (SkyV2X) Domain Security
  slug: v2json-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: V2JSON (SkyV2X) Vulnerability Disclosure
  slug: v2json-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: v2json
tags:
- V2X
- C-ITS
- ETSI
- Codec
- Free
- Decoder
- Encoder
- REST API
website: https://v2json.skyv2x.com/
---
