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
  band_gated_from: agent-native
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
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
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: false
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
  score: 43.0
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 8
  human_in_the_loop: 0
  name: SVG Icons Agentic Access
  operation_count: 17
  slug: svgicons-com-agentic-access
  summary_line: 17 operations · 8 acting
api_count: 1
apis:
- baseURL: https://svgicons.com
  baseurl_source: declared
  description: Token status and scope discovery.
  name: SVG Icons Auth API
  slug: svgicons-com-auth-api
- baseURL: https://svgicons.com
  baseurl_source: declared
  description: Queued Icon Collection ZIP exports.
  name: SVG Icons Exports API
  slug: svgicons-com-exports-api
- baseURL: https://svgicons.com
  baseurl_source: declared
  description: Project icon collections backed by ProjectKit.
  name: SVG Icons Icon Collections API
  slug: svgicons-com-icon-collections-api
- baseURL: https://svgicons.com
  baseurl_source: declared
  description: Icon metadata, SVG payloads, and single-icon PNG export.
  name: SVG Icons Icons API
  slug: svgicons-com-icons-api
- baseURL: https://svgicons.com
  baseurl_source: declared
  description: Authenticated icon search.
  name: SVG Icons Search API
  slug: svgicons-com-search-api
artifact_total: 16
common:
- group: other
  href: https://artifacts.apis.io/svgicons-com/capabilities/svgicons-com-capability-edges.yml
  title: SVG Icons Business Capability Map
  type: CapabilityMap
  url: capabilities/svgicons-com-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/svgicons-com/agentic-access/svgicons-com-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/svgicons-com-agentic-access.yml
- group: design
  href: https://artifacts.apis.io/svgicons-com/rules/svgicons-com-rules.yml
  title: ''
  type: Spectral
  url: rules/svgicons-com-rules.yml
- group: design
  href: https://artifacts.apis.io/svgicons-com/json-ld/svgicons-com-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/svgicons-com-context.jsonld
- group: design
  href: https://artifacts.apis.io/svgicons-com/vocabulary/svgicons-com-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/svgicons-com-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/svgicons-com/data-model/svgicons-com-data-model.yml
  title: ''
  type: DataModel
  url: data-model/svgicons-com-data-model.yml
- group: design
  href: https://artifacts.apis.io/svgicons-com/errors/svgicons-com-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/svgicons-com-problem-types.yml
- group: design
  href: https://artifacts.apis.io/svgicons-com/conformance/svgicons-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/svgicons-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/svgicons-com/llms/svgicons-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/svgicons-com-llms.txt
- group: agent
  href: https://artifacts.apis.io/svgicons-com/well-known/svgicons-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/svgicons-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/svgicons-com/hosts/svgicons-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/svgicons-com-hosts.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://svgicons.com/terms-of-use
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://svgicons.com/privacy-policy
- group: commercial
  title: ''
  type: Pricing
  url: https://svgicons.com/pricing
- group: docs
  title: ''
  type: Documentation
  url: https://svgicons.com/docs
- group: start
  title: ''
  type: DeveloperPortal
  url: https://svgicons.com/developers
- group: docs
  title: ''
  type: APIReference
  url: https://svgicons.com/llms.txt
- group: auth
  href: https://artifacts.apis.io/svgicons-com/authentication/svgicons-com-authentication.yml
  title: ''
  type: Authentication
  url: authentication/svgicons-com-authentication.yml
- group: auth
  href: https://artifacts.apis.io/svgicons-com/security/svgicons-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/svgicons-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://svgicons.com/
created: '2026-11-25'
description: SVG Icons provides a searchable library of over 312,000 free, open‑source SVG icons across 227 icon sets. Users can browse, copy clean SVG markup, or integrate icons directly via API, CLI, or the MCP platform. The service includes an Icon Studio for restyling, and supports React and Vue components, making it easy for developers to incorporate vector graphics into web and mobile applications.
image: https://svgicons.com/og_image.png
json_schemas:
- name: CreateExportRequest
  property_count: 2
  slug: svgicons-com-create-export-request
- name: IconPngExportRequest
  property_count: 11
  slug: svgicons-com-icon-png-export-request
- name: IconSearchResponse
  property_count: 2
  slug: svgicons-com-icon-search-response
- name: MeResponse
  property_count: 1
  slug: svgicons-com-me-response
- name: ProjectKitDetailResponse
  property_count: 2
  slug: svgicons-com-project-kit-detail-response
- name: ProjectKitWriteRequest
  property_count: 7
  slug: svgicons-com-project-kit-write-request
jsonld:
- class_count: 33
  name: Svgicons Com Context
  property_count: 102
  slug: svgicons-com-context
layout: provider
modified: '2026-11-25'
name: SVG Icons
nav: Providers
network: true
overview: 'SVG Icons publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 5 APIs, including Auth API, Exports API, Icon Collections API, and 2 more. Tagged areas include Company, Icons, SVG, and Open Source.


  The SVG Icons catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  SVG Icons'' developer surface includes pricing, documentation, API reference, authentication, and 16 more developer resources.'
random_paper: 0
rules:
- authorship: generated
  effective_rule_count: 99
  extends:
  - spectral:oas
  name: SVG Icons API Rules
  rule_count: 58
  severity_counts:
    error: 47
    hint: 0
    info: 3
    warn: 8
  slug: svgicons-com-rules
score:
  band: developing
  composite: 45.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.54
      facet: regulatory
      mean: 15.1
      score: 18.7
      weight: 0.15
    - against: peer mean
      contribution: 3.18
      facet: upsert
      mean: 7.06
      score: 38.9
      weight: 0.1
    base: 41.79
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 45.51
  coverage:
    artifact_dirs: 20
    catalog_earned: 57.8
    catalog_earned_first_party: 0.0
    catalog_gap: 57.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 25.5
    contract_governance: 22.0
    contract_quality: 80.7
    developer_ergonomics: 37.2
    discoverability: 64.3
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 45.5
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 100.0
      total: 5
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 18.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 38.9
security:
- kind: authentication
  name: SVG Icons Authentication
  slug: svgicons-com-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: SVG Icons Domain Security
  slug: svgicons-com-domain-security
  summary_line: TLSv1.3 · DMARC
slug: svgicons-com
tags:
- Company
- Icons
- SVG
- Open Source
website: https://svgicons.com/
---
