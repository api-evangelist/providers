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
api_count: 2
apis:
- description: API for mkdshare platform to manage markdown documents.
  name: mkdshare API
  slug: mkdshare-api
- description: 'mkdshare.DEV API as documented publicly: 7 operations. Contract generated from the documentation by API Evangelist (2026-11-18); not the provider''s own document.'
  name: mkdshare.DEV API
  slug: mkdshare-dev-api
artifact_total: 10
common:
- group: other
  href: https://artifacts.apis.io/mkdshare-dev/capabilities/mkdshare-dev-capability-edges.yml
  title: mkdshare.DEV Business Capability Map
  type: CapabilityMap
  url: capabilities/mkdshare-dev-capability-edges.yml
- group: design
  href: https://artifacts.apis.io/mkdshare-dev/rules/mkdshare-dev-rules.yml
  title: ''
  type: Spectral
  url: rules/mkdshare-dev-rules.yml
- group: design
  href: https://artifacts.apis.io/mkdshare-dev/json-ld/mkdshare-dev-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/mkdshare-dev-context.jsonld
- group: design
  href: https://artifacts.apis.io/mkdshare-dev/vocabulary/mkdshare-dev-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/mkdshare-dev-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/mkdshare-dev/data-model/mkdshare-dev-data-model.yml
  title: ''
  type: DataModel
  url: data-model/mkdshare-dev-data-model.yml
- group: auth
  href: https://artifacts.apis.io/mkdshare-dev/authentication/mkdshare-dev-authentication.yml
  title: ''
  type: Authentication
  url: authentication/mkdshare-dev-authentication.yml
- group: design
  href: https://artifacts.apis.io/mkdshare-dev/conformance/mkdshare-dev-conformance.yml
  title: ''
  type: Conformance
  url: conformance/mkdshare-dev-conformance.yml
- group: agent
  href: https://artifacts.apis.io/mkdshare-dev/llms/mkdshare-dev-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/mkdshare-dev-llms.txt
- group: agent
  href: https://artifacts.apis.io/mkdshare-dev/well-known/mkdshare-dev-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/mkdshare-dev-well-known.yml
- group: other
  href: https://artifacts.apis.io/mkdshare-dev/hosts/mkdshare-dev-hosts.yml
  title: ''
  type: Hosts
  url: hosts/mkdshare-dev-hosts.yml
- group: other
  href: https://artifacts.apis.io/mkdshare-dev/vendors/mkdshare-dev-vendors.yml
  title: ''
  type: Vendors
  url: vendors/mkdshare-dev-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://mkdshare.dev/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://mkdshare.dev/privacy
- group: start
  title: ''
  type: GettingStarted
  url: https://mkdshare.dev/docs/mcp
- group: auth
  href: https://artifacts.apis.io/mkdshare-dev/security/mkdshare-dev-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/mkdshare-dev-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://mkdshare.dev/
coverage:
  checked: '2026-11-18'
  detail: No OpenAPI, AsyncAPI, GraphQL, or gRPC spec found on the provider's documented API host.
  evidence:
  - status: 302
    url: https://api.mkdshare.dev/openapi.json
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-18'
description: mkdshare.DEV provides a platform to publish markdown documents with fine‑grained access control, inline comments, and API access. Users can create, share, and collaborate on markdown files manually or via the API, and integrate with MCP clients such as Claude, Cursor, and Codex. The service emphasizes clean, readable formatting and secure document management.
image: https://mkdshare.dev/og-image.jpg
json_schemas:
- name: PatchApiDocumentsSlugRequest
  property_count: 6
  slug: mkdshare-dev-patch-api-documents-slug-request
- name: PostApiDocumentsRequest
  property_count: 1
  slug: mkdshare-dev-post-api-documents-request
- name: PostApiDocumentsResponse
  property_count: 5
  slug: mkdshare-dev-post-api-documents-response
- name: PostApiDocumentsSlugAnnotationsRequest
  property_count: 2
  slug: mkdshare-dev-post-api-documents-slug-annotations-request
jsonld:
- class_count: 4
  name: Mkdshare Dev Context
  property_count: 12
  slug: mkdshare-dev-context
layout: provider
modified: '2026-11-18'
name: mkdshare.DEV
nav: Providers
network: true
overview: 'mkdshare.DEV is listed with 2 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Company.


  The mkdshare.DEV catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  mkdshare.DEV''s developer surface includes authentication, getting-started guide, and 14 more developer resources.'
random_paper: 11
rules:
- authorship: generated
  effective_rule_count: 81
  extends:
  - spectral:oas
  name: mkdshare.DEV API Rules
  rule_count: 40
  severity_counts:
    error: 38
    hint: 0
    info: 1
    warn: 1
  slug: mkdshare-dev-rules
score:
  band: emerging
  composite: 22.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.54
      facet: regulatory
      mean: 15.1
      score: 18.7
      weight: 0.15
    base: 22.39
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 22.93
  coverage:
    artifact_dirs: 18
    catalog_earned: 49.8
    catalog_earned_first_party: 0.0
    catalog_gap: 65.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 17.0
    contract_governance: 22.0
    contract_quality: 24.6
    developer_ergonomics: 23.3
    discoverability: 55.4
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 22.9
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
    score: 18.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: mkdshare.DEV Authentication
  slug: mkdshare-dev-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: mkdshare.DEV Domain Security
  slug: mkdshare-dev-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: mkdshare-dev
tags:
- Company
website: https://mkdshare.dev/
---
