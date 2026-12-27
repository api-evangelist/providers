---
access_model:
  confidence: medium
  label: Paid
  onboarding: unknown
  pricing: paid
  public: false
  source:
  - plans
  - authentication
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
api_count: 2
apis:
- description: Public web scraping API providing original HTML, rendered HTML, or Markdown of any public web page.
  name: GimmePage API
  slug: gimmepage-api-2
- baseURL: https://gimmepage.com
  baseurl_source: declared
  description: GimmePage API as documented publicly. Contract generated from the documentation by API Evangelist (2026-12-04); not the provider's own document.
  name: GimmePage API
  slug: gimmepage-api
artifact_total: 12
common:
- group: other
  href: https://artifacts.apis.io/gimmepage/capabilities/gimmepage-capability-edges.yml
  title: GimmePage Business Capability Map
  type: CapabilityMap
  url: capabilities/gimmepage-capability-edges.yml
- group: commercial
  href: https://artifacts.apis.io/gimmepage/plans/gimmepage-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/gimmepage-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/gimmepage/rules/gimmepage-rules.yml
  title: ''
  type: Spectral
  url: rules/gimmepage-rules.yml
- group: design
  href: https://artifacts.apis.io/gimmepage/json-ld/gimmepage-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/gimmepage-context.jsonld
- group: design
  href: https://artifacts.apis.io/gimmepage/vocabulary/gimmepage-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/gimmepage-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/gimmepage/data-model/gimmepage-data-model.yml
  title: ''
  type: DataModel
  url: data-model/gimmepage-data-model.yml
- group: auth
  href: https://artifacts.apis.io/gimmepage/authentication/gimmepage-authentication.yml
  title: ''
  type: Authentication
  url: authentication/gimmepage-authentication.yml
- group: design
  href: https://artifacts.apis.io/gimmepage/conformance/gimmepage-conformance.yml
  title: ''
  type: Conformance
  url: conformance/gimmepage-conformance.yml
- group: agent
  href: https://artifacts.apis.io/gimmepage/llms/gimmepage-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/gimmepage-llms.txt
- group: other
  href: https://artifacts.apis.io/gimmepage/hosts/gimmepage-hosts.yml
  title: ''
  type: Hosts
  url: hosts/gimmepage-hosts.yml
- group: other
  href: https://artifacts.apis.io/gimmepage/vendors/gimmepage-vendors.yml
  title: ''
  type: Vendors
  url: vendors/gimmepage-vendors.yml
- group: operate
  title: ''
  type: StatusPage
  url: https://gimmepage.com/status
- group: start
  title: ''
  type: Login
  url: https://gimmepage.com/login
- group: operate
  title: ''
  type: ChangeLog
  url: https://gimmepage.com/changelog
- group: start
  title: ''
  type: GettingStarted
  url: https://gimmepage.com/docs
- group: auth
  href: https://artifacts.apis.io/gimmepage/security/gimmepage-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/gimmepage-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://gimmepage.com/
- group: docs
  title: ''
  type: Documentation
  url: https://gimmepage.com/docs/api
- group: docs
  title: ''
  type: APIReference
  url: https://gimmepage.com/docs/api
- group: commercial
  title: ''
  type: Pricing
  url: https://gimmepage.com/pricing
- group: commercial
  title: ''
  type: TermsOfService
  url: https://gimmepage.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://gimmepage.com/privacy
- group: operate
  title: ''
  type: Support
  url: https://gimmepage.com/contact
coverage:
  detail: the company serves an API surface but requires credentials before any description of it can be read
  evidence:
  - status: 401
    url: https://gimmepage.com/mcp
  - status: 200
    url: https://gimmepage.com/
  reason: partner-login
  state: gated
created: '2026-12-04'
description: GimmePage provides a pay‑as‑you‑go web‑scraping API that returns the original HTML, browser‑rendered HTML, or Markdown of any public web page. Users send a page URL and receive the content along with metadata such as source status, final URL, and request cost. Credits are charged only for successful fetches, never expire, and start at $0.25 per 1,000 pages. The service offers optional residential proxy routing and rendering options, with no subscription fees. Documentation, pricing, and support are publicly available, and the API is accessible via simple GET requests with an API key in the Authorization header.
image: https://gimmepage.com/static/img/og.png?v=403ae53dcf99
json_schemas:
- name: GetV1BalanceResponse
  property_count: 3
  slug: gimmepage-get-v1-balance-response
- name: GetV1FetchResponse
  property_count: 12
  slug: gimmepage-get-v1-fetch-response
- name: PostItemsRequest
  property_count: 2
  slug: gimmepage-post-items-request
- name: PostV1FetchRequest
  property_count: 8
  slug: gimmepage-post-v1-fetch-request
- name: PostV1FetchResponse
  property_count: 9
  slug: gimmepage-post-v1-fetch-response
jsonld:
- class_count: 5
  name: Gimmepage Context
  property_count: 22
  slug: gimmepage-context
layout: provider
modified: '2026-12-04'
name: GimmePage
nav: Providers
network: true
overview: 'GimmePage is listed with 2 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Web Scraping, Pay-as-you-go, and Data Extraction.


  The GimmePage catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  GimmePage''s developer surface includes authentication, changelog, getting-started guide, documentation, API reference, pricing, support, and 16 more developer resources.'
plans:
- name: GimmePage Plans Pricing
  plan_count: 1
  slug: gimmepage-plans-pricing
random_paper: 20
rules:
- authorship: generated
  effective_rule_count: 88
  extends:
  - spectral:oas
  name: GimmePage API Rules
  rule_count: 47
  severity_counts:
    error: 45
    hint: 0
    info: 1
    warn: 1
  slug: gimmepage-rules
score:
  band: developing
  composite: 39.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.87
      facet: regulatory
      mean: 15.1
      score: 20.9
      weight: 0.15
    base: 38.6
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 39.47
  coverage:
    artifact_dirs: 22
    catalog_earned: 60.8
    catalog_earned_first_party: 8.0
    catalog_gap: 54.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 53.2
    contract_governance: 22.0
    contract_quality: 28.9
    developer_ergonomics: 44.2
    discoverability: 55.4
    operational_transparency: 28.6
  previous_composite: 39.5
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
    score: 20.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/gimmepage/gimmepage-2026-12-08T212356.png
security:
- kind: authentication
  name: GimmePage Authentication
  slug: gimmepage-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: GimmePage Domain Security
  slug: gimmepage-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: gimmepage
tags:
- Company
- Web Scraping
- Pay-as-you-go
- Data Extraction
website: https://gimmepage.com/
---
