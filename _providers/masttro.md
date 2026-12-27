---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - authentication
  - rate-limits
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
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 34.8
  scored_at: '2026-12-26'
api_count: 2
apis:
- description: API for Masttro wealth platform, providing data aggregation and wealth management operations.
  name: Masttro API
  slug: masttro-api-2
- baseURL: https://openapi.masttro.com
  baseurl_source: declared
  description: Masttro API as documented publicly. Contract generated from the documentation by API Evangelist (2026-12-15); not the provider's own document.
  name: Masttro API
  slug: masttro-api
artifact_total: 13
common:
- group: operate
  href: https://artifacts.apis.io/masttro/rate-limits/masttro-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/masttro-rate-limits.yml
- group: design
  href: https://artifacts.apis.io/masttro/rules/masttro-rules.yml
  title: ''
  type: Spectral
  url: rules/masttro-rules.yml
- group: design
  href: https://artifacts.apis.io/masttro/json-ld/masttro-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/masttro-context.jsonld
- group: design
  href: https://artifacts.apis.io/masttro/vocabulary/masttro-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/masttro-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/masttro/data-model/masttro-data-model.yml
  title: ''
  type: DataModel
  url: data-model/masttro-data-model.yml
- group: operate
  href: https://artifacts.apis.io/masttro/changelog/masttro-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/masttro-changelog.yml
- group: auth
  href: https://artifacts.apis.io/masttro/authentication/masttro-authentication.yml
  title: ''
  type: Authentication
  url: authentication/masttro-authentication.yml
- group: design
  href: https://artifacts.apis.io/masttro/conformance/masttro-conformance.yml
  title: ''
  type: Conformance
  url: conformance/masttro-conformance.yml
- group: agent
  href: https://artifacts.apis.io/masttro/llms/masttro-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/masttro-llms.txt
- group: agent
  href: https://artifacts.apis.io/masttro/well-known/masttro-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/masttro-well-known.yml
- group: other
  href: https://artifacts.apis.io/masttro/hosts/masttro-hosts.yml
  title: ''
  type: Hosts
  url: hosts/masttro-hosts.yml
- group: other
  href: https://artifacts.apis.io/masttro/vendors/masttro-vendors.yml
  title: ''
  type: Vendors
  url: vendors/masttro-vendors.yml
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://masttro.com/privacy-policy
- group: commercial
  title: ''
  type: Pricing
  url: https://masttro.com/pricing
- group: start
  title: ''
  type: Login
  url: https://masttro.com/log-in
- group: operate
  title: ''
  type: ChangeLog
  url: https://masttro.com/whats-new
- group: docs
  title: ''
  type: APIReference
  url: https://developer.masttro.com/reference/index.html
- group: docs
  title: ''
  type: Documentation
  url: https://developer.masttro.com/
- group: auth
  href: https://artifacts.apis.io/masttro/security/masttro-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/masttro-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://masttro.com
coverage:
  checked: '2026-12-15'
  detail: Developer documentation is rendered via JavaScript, preventing machine‑readable spec discovery.
  evidence:
  - status: 200
    url: https://developer.masttro.com/reference/index.html
  reason: js-rendered-docs
  state: unreadable
created: '2026-12-15'
description: Masttro is a leading wealth technology company providing family office software and data aggregation solutions. Established in 2010, it offers a platform that consolidates, visualizes, and manages ultra‑high‑net‑worth assets across real‑estate, private equity, collectibles, and more, with AI‑powered analytics, secure communications, and compliance tools for single‑family offices, multi‑family offices, wealth advisors, and financial institutions worldwide.
image: https://cdn.prod.website-files.com/64620aa1a64b0e487fc8a77d/649bfc8f790a27e89e429f65_OG-Image_1200x630px.png
json_schemas:
- name: GetCefIdResponse
  property_count: 40
  slug: masttro-get-cef-id-response
- name: GetDatafeedupdatesIdResponse
  property_count: 1
  slug: masttro-get-datafeedupdates-id-response
- name: GetDocumentsDocumentidResponse
  property_count: 1
  slug: masttro-get-documents-documentid-response
- name: GetGwmIdResponse
  property_count: 11
  slug: masttro-get-gwm-id-response
- name: GetPublishedreportsIdResponse
  property_count: 1
  slug: masttro-get-publishedreports-id-response
- name: PostAuthTokenResponse
  property_count: 3
  slug: masttro-post-auth-token-response
jsonld:
- class_count: 7
  name: Masttro Context
  property_count: 53
  slug: masttro-context
layout: provider
modified: '2026-12-15'
name: Masttro
nav: Providers
network: true
overview: 'Masttro is listed with 2 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include WealthTech, Family Office, Software, Asset Management, and Financial Services.


  The Masttro catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Masttro''s developer surface includes changelog, authentication, pricing, API reference, documentation, and 15 more developer resources.'
random_paper: 18
rate_limits:
- limit_count: 3
  name: Masttro Rate Limits
  slug: masttro-rate-limits
rules:
- authorship: generated
  effective_rule_count: 86
  extends:
  - spectral:oas
  name: Masttro API Rules
  rule_count: 45
  severity_counts:
    error: 42
    hint: 0
    info: 1
    warn: 2
  slug: masttro-rules
score:
  band: thin
  composite: 35.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.45
      facet: regulatory
      mean: 15.1
      score: 18.1
      weight: 0.15
    base: 34.62
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 35.07
  coverage:
    artifact_dirs: 19
    catalog_earned: 69.8
    catalog_earned_first_party: 12.0
    catalog_gap: 45.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 27.7
    contract_governance: 35.6
    contract_quality: 28.9
    developer_ergonomics: 27.9
    discoverability: 64.3
    operational_transparency: 42.9
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 35.1
  provenance:
    conformance: first-party
    contracts:
      callable: 100.0
      derived: 1
      marker_coverage: 100.0
      total: 1
    mcp: derived
  regulatory:
    applies: true
    jurisdictions:
    - jurisdiction: EU
      standard: gdpr
    jurisdictions_satisfied: 1
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 18.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: Masttro Authentication
  slug: masttro-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: Masttro Domain Security
  slug: masttro-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: masttro
tags:
- WealthTech
- Family Office
- Software
- Asset Management
- Financial Services
website: https://masttro.com
---
