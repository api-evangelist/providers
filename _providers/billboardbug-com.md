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
    error_semantics: derived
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
    pagination_ratio: partial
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
  score: 20.3
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 8
  human_in_the_loop: 0
  name: BillboardBug Agentic Access
  operation_count: 16
  slug: billboardbug-com-agentic-access
  summary_line: 16 operations · 8 acting
api_count: 1
apis:
- baseURL: https://east-us-api.billboardbug.com/public-api
  baseurl_source: declared
  description: The Ai API from BillboardBug — 1 operation(s) for ai.
  name: BillboardBug AI API
  slug: billboardbug-com-ai-api
- baseURL: https://east-us-api.billboardbug.com/public-api
  baseurl_source: declared
  description: The Blob API from BillboardBug — 1 operation(s) for blob.
  name: BillboardBug Blob API
  slug: billboardbug-com-blob-api
- baseURL: https://east-us-api.billboardbug.com/public-api
  baseurl_source: declared
  description: The Business API from BillboardBug — 6 operation(s) for business.
  name: BillboardBug Business API
  slug: billboardbug-com-business-api
- baseURL: https://east-us-api.billboardbug.com/public-api
  baseurl_source: declared
  description: The GlobalConfig API from BillboardBug — 1 operation(s) for globalconfig.
  name: BillboardBug Global Config API
  slug: billboardbug-com-globalconfig-api
- baseURL: https://east-us-api.billboardbug.com/public-api
  baseurl_source: declared
  description: The Post API from BillboardBug — 2 operation(s) for post.
  name: BillboardBug Post API
  slug: billboardbug-com-post-api
artifact_total: 16
common:
- group: other
  href: https://artifacts.apis.io/billboardbug-com/capabilities/billboardbug-com-capability-edges.yml
  title: BillboardBug Business Capability Map
  type: CapabilityMap
  url: capabilities/billboardbug-com-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/billboardbug-com/agentic-access/billboardbug-com-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/billboardbug-com-agentic-access.yml
- group: design
  href: https://artifacts.apis.io/billboardbug-com/rules/billboardbug-com-rules.yml
  title: ''
  type: Spectral
  url: rules/billboardbug-com-rules.yml
- group: design
  href: https://artifacts.apis.io/billboardbug-com/json-ld/billboardbug-com-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/billboardbug-com-context.jsonld
- group: design
  href: https://artifacts.apis.io/billboardbug-com/vocabulary/billboardbug-com-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/billboardbug-com-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/billboardbug-com/data-model/billboardbug-com-data-model.yml
  title: ''
  type: DataModel
  url: data-model/billboardbug-com-data-model.yml
- group: design
  href: https://artifacts.apis.io/billboardbug-com/errors/billboardbug-com-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/billboardbug-com-problem-types.yml
- group: design
  href: https://artifacts.apis.io/billboardbug-com/conformance/billboardbug-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/billboardbug-com-conformance.yml
- group: other
  href: https://artifacts.apis.io/billboardbug-com/hosts/billboardbug-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/billboardbug-com-hosts.yml
- group: docs
  title: ''
  type: APIReference
  url: https://east-us-api.billboardbug.com/public-api/docs/
- group: auth
  href: https://artifacts.apis.io/billboardbug-com/authentication/billboardbug-com-authentication.yml
  title: ''
  type: Authentication
  url: authentication/billboardbug-com-authentication.yml
- group: auth
  href: https://artifacts.apis.io/billboardbug-com/security/billboardbug-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/billboardbug-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://billboardbug.com
- group: commercial
  title: ''
  type: TermsOfService
  url: https://app.billboardbug.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://app.billboardbug.com/privacy
- group: docs
  title: ''
  type: Documentation
  url: https://east-us-api.billboardbug.com/public-api/docs
created: '2026-11-12'
description: BillboardBug provides a local digital billboard platform that enables small businesses to create location‑based advertising campaigns instantly. Users can design billboards with ready‑made templates, publish them to real‑world zones, and reach nearby customers in real time via the mobile app. The service includes credit‑based pricing, day‑pass and monthly plans, and a public API for programmatic billboard creation and deal posting across North America, Europe and Asia.
json_schemas:
- name: AiImageRequest
  property_count: 4
  slug: billboardbug-com-ai-image-request
- name: DealResponseDetails
  property_count: 54
  slug: billboardbug-com-deal-response-details
- name: DealResponse
  property_count: 26
  slug: billboardbug-com-deal-response
- name: GlobalConfigResponse
  property_count: 11
  slug: billboardbug-com-global-config-response
- name: PostRequest
  property_count: 7
  slug: billboardbug-com-post-request
- name: QuickUpdateDealRequest
  property_count: 42
  slug: billboardbug-com-quick-update-deal-request
jsonld:
- class_count: 9
  name: Billboardbug Com Context
  property_count: 82
  slug: billboardbug-com-context
layout: provider
modified: '2026-11-12'
name: BillboardBug
nav: Providers
network: true
overview: 'BillboardBug publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 5 APIs, including AI API, Blob API, Business API, and 2 more. Tagged areas include Advertising, Local Business, Mobile App, and Small Business.


  The BillboardBug catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  BillboardBug''s developer surface includes API reference, authentication, documentation, and 13 more developer resources.'
random_paper: 21
rules:
- authorship: generated
  effective_rule_count: 85
  extends:
  - spectral:oas
  name: BillboardBug API Rules
  rule_count: 44
  severity_counts:
    error: 39
    hint: 0
    info: 4
    warn: 1
  slug: billboardbug-com-rules
score:
  band: thin
  composite: 28.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.24
      facet: regulatory
      mean: 15.1
      score: 13.5
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 29.06
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 28.11
  coverage:
    artifact_dirs: 20
    catalog_earned: 55.8
    catalog_earned_first_party: 0.0
    catalog_gap: 59.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 0.0
    contract_governance: 22.0
    contract_quality: 61.9
    developer_ergonomics: 27.9
    discoverability: 53.6
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 28.1
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 0.0
      derived: 0
      marker_coverage: 0.0
      total: 5
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 13.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
security:
- kind: authentication
  name: BillboardBug Authentication
  slug: billboardbug-com-authentication
  summary_line: apiKey · 1 scheme
- kind: domain-security
  name: BillboardBug Domain Security
  slug: billboardbug-com-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
slug: billboardbug-com
tags:
- Advertising
- Local Business
- Mobile App
- Small Business
website: https://billboardbug.com
---
