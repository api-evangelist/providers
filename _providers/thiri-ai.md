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
  score: 14.5
  scored_at: '2026-12-26'
api_count: 1
apis:
- baseURL: https://chords.thiri.ai/v2
  baseurl_source: declared
  description: THIRI API as documented publicly. Contract generated from the documentation by API Evangelist (2026-11-26); not the provider's own document.
  name: THIRI API
  slug: thiri-ai-api
artifact_total: 10
common:
- group: design
  href: https://artifacts.apis.io/thiri-ai/rules/thiri-ai-rules.yml
  title: ''
  type: Spectral
  url: rules/thiri-ai-rules.yml
- group: design
  href: https://artifacts.apis.io/thiri-ai/json-ld/thiri-ai-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/thiri-ai-context.jsonld
- group: design
  href: https://artifacts.apis.io/thiri-ai/vocabulary/thiri-ai-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/thiri-ai-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/thiri-ai/data-model/thiri-ai-data-model.yml
  title: ''
  type: DataModel
  url: data-model/thiri-ai-data-model.yml
- group: design
  href: https://artifacts.apis.io/thiri-ai/conformance/thiri-ai-conformance.yml
  title: ''
  type: Conformance
  url: conformance/thiri-ai-conformance.yml
- group: agent
  href: https://artifacts.apis.io/thiri-ai/llms/thiri-ai-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/thiri-ai-llms.txt
- group: other
  href: https://artifacts.apis.io/thiri-ai/hosts/thiri-ai-hosts.yml
  title: ''
  type: Hosts
  url: hosts/thiri-ai-hosts.yml
- group: other
  href: https://artifacts.apis.io/thiri-ai/vendors/thiri-ai-vendors.yml
  title: ''
  type: Vendors
  url: vendors/thiri-ai-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://thiri.ai/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://thiri.ai/privacy
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/BluesPrince
- group: auth
  href: https://artifacts.apis.io/thiri-ai/security/thiri-ai-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/thiri-ai-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://thiri.ai/
coverage:
  checked: '2026-11-26'
  detail: The provider's website https://thiri.ai returns HTML but no machine‑readable API specification was found.
  evidence:
  - status: 200
    url: https://thiri.ai
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-26'
description: THIRI provides an agentic harmony layer for music creation, offering deterministic and accountable music AI that understands music theory. It enables developers to integrate music generation with predictable chord progressions, supports real‑time vocal input, and offers tools for composers and producers to create complex harmonies without installing software.
image: https://thiri.ai/og-thiri.png
json_schemas:
- name: PostV2AnalyzeResponse
  property_count: 12
  slug: thiri-ai-post-v2-analyze-response
- name: PostV2ConductResponse
  property_count: 2
  slug: thiri-ai-post-v2-conduct-response
- name: PostV2ReharmonizeResponse
  property_count: 4
  slug: thiri-ai-post-v2-reharmonize-response
- name: PostV2ResolveResponse
  property_count: 8
  slug: thiri-ai-post-v2-resolve-response
- name: PostV2VoicingRequest
  property_count: 4
  slug: thiri-ai-post-v2-voicing-request
- name: PostV2VoicingResponse
  property_count: 7
  slug: thiri-ai-post-v2-voicing-response
jsonld:
- class_count: 10
  name: Thiri Ai Context
  property_count: 30
  slug: thiri-ai-context
layout: provider
modified: '2026-11-26'
name: THIRI
nav: Providers
network: true
overview: 'THIRI is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Music, Artificial Intelligence, Music Theory, and Developer Tools.


  The THIRI catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.'
random_paper: 31
rules:
- authorship: generated
  effective_rule_count: 77
  extends:
  - spectral:oas
  name: THIRI API Rules
  rule_count: 36
  severity_counts:
    error: 34
    hint: 0
    info: 1
    warn: 1
  slug: thiri-ai-rules
score:
  band: emerging
  composite: 19.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.59
      facet: regulatory
      mean: 15.1
      score: 11.2
      weight: 0.15
    base: 19.99
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 19.41
  coverage:
    artifact_dirs: 18
    catalog_earned: 57.8
    catalog_earned_first_party: 0.0
    catalog_gap: 57.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 17.0
    contract_governance: 22.0
    contract_quality: 27.6
    developer_ergonomics: 0.0
    discoverability: 64.3
    operational_transparency: 4.8
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 19.4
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
    score: 11.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: THIRI Domain Security
  slug: thiri-ai-domain-security
  summary_line: TLSv1.3 · HSTS
slug: thiri-ai
tags:
- Music
- Artificial Intelligence
- Music Theory
- Developer Tools
website: https://thiri.ai/
---
