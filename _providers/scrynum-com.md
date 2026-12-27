---
access_model:
  confidence: medium
  label: Freemium
  onboarding: unknown
  pricing: freemium
  public: false
  source:
  - plans
  - rate-limits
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
    pagination_ratio: partial
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 20.3
  scored_at: '2026-12-26'
api_count: 1
apis:
- baseURL: https://api.scrynum.com
  baseurl_source: declared
  description: Scrynum API as documented publicly. Contract generated from the documentation by API Evangelist (2026-12-21); not the provider's own document.
  name: Scrynum API
  slug: scrynum-com-api
artifact_total: 13
common:
- group: operate
  href: https://artifacts.apis.io/scrynum-com/rate-limits/scrynum-com-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/scrynum-com-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/scrynum-com/plans/scrynum-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/scrynum-com-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/scrynum-com/rules/scrynum-com-rules.yml
  title: ''
  type: Spectral
  url: rules/scrynum-com-rules.yml
- group: design
  href: https://artifacts.apis.io/scrynum-com/json-ld/scrynum-com-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/scrynum-com-context.jsonld
- group: design
  href: https://artifacts.apis.io/scrynum-com/vocabulary/scrynum-com-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/scrynum-com-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/scrynum-com/data-model/scrynum-com-data-model.yml
  title: ''
  type: DataModel
  url: data-model/scrynum-com-data-model.yml
- group: operate
  href: https://artifacts.apis.io/scrynum-com/changelog/scrynum-com-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/scrynum-com-changelog.yml
- group: design
  href: https://artifacts.apis.io/scrynum-com/conventions/scrynum-com-conventions.yml
  title: ''
  type: Conventions
  url: conventions/scrynum-com-conventions.yml
- group: auth
  title: ''
  type: Security
  url: https://scrynum.com/terms#security
- group: design
  href: https://artifacts.apis.io/scrynum-com/lifecycle/scrynum-com-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/scrynum-com-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/scrynum-com/conformance/scrynum-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/scrynum-com-conformance.yml
- group: auth
  href: https://artifacts.apis.io/scrynum-com/well-known/scrynum-com-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/scrynum-com-security.txt
- group: agent
  href: https://artifacts.apis.io/scrynum-com/well-known/scrynum-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/scrynum-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/scrynum-com/hosts/scrynum-com-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/scrynum-com-hosts.yml
- group: build
  href: https://artifacts.apis.io/scrynum-com/packages/scrynum-com-packages.yml
  title: ''
  type: SDKs
  url: packages/scrynum-com-packages.yml
- group: build
  href: https://artifacts.apis.io/scrynum-com/packages/scrynum-com-packages.yml
  title: ''
  type: Packages
  url: packages/scrynum-com-packages.yml
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/scrynum
- group: auth
  href: https://artifacts.apis.io/scrynum-com/security/scrynum-com-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/scrynum-com-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/scrynum-com/security/scrynum-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/scrynum-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://scrynum.com/
- group: docs
  title: ''
  type: Documentation
  url: https://scrynum.com/docs
- group: docs
  title: ''
  type: APIReference
  url: https://scrynum.com/docs/api-reference
- group: start
  title: ''
  type: GettingStarted
  url: https://scrynum.com/docs/quickstart
- group: commercial
  title: ''
  type: Pricing
  url: https://scrynum.com/pricing
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://scrynum.com/privacy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://scrynum.com/terms
- group: start
  title: ''
  type: SignUp
  url: https://scrynum.com/signup-free
- group: operate
  title: ''
  type: StatusPage
  url: https://status.scrynum.com/
- group: operate
  title: ''
  type: ChangeLog
  url: https://scrynum.com/changelog
coverage:
  detail: the company publishes developer documentation but serves no machine-readable contract from it
  evidence:
  - status: 200
    url: https://scrynum.com/
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-12-17'
description: 'Scrynum is a bulk domain-intelligence service: a searchable infrastructure database of the web with DNS, HTTP, TLS certificate, GeoIP, CMS-detection, web-server and hosting fields per domain. It offers a REST JSON API (domain lookup, batch lookup, filtered search, stats, aggregations such as CMS adoption, export jobs) authenticated with an X-API-Key, an open unauthenticated CMS aggregate sample, and downloadable CSV/JSONL datasets.'
image: https://scrynum.com/opengraph-image?84c3804abaa67b76
json_schemas:
- name: GetGwV1ApiDomainsDomainResponse
  property_count: 6
  slug: scrynum-com-get-gw-v1-api-domains-domain-response
- name: GetGwV1ApiSearchResponse
  property_count: 4
  slug: scrynum-com-get-gw-v1-api-search-response
- name: GetGwV1ApiStatsResponse
  property_count: 5
  slug: scrynum-com-get-gw-v1-api-stats-response
- name: PostGwV1ApiDomainsExampleComRequest
  property_count: 2
  slug: scrynum-com-post-gw-v1-api-domains-example-com-request
- name: PostGwV1ApiExportRequest
  property_count: 3
  slug: scrynum-com-post-gw-v1-api-export-request
- name: PostGwV1ApiExportResponse
  property_count: 4
  slug: scrynum-com-post-gw-v1-api-export-response
jsonld:
- class_count: 10
  name: Scrynum Com Context
  property_count: 19
  slug: scrynum-com-context
layout: provider
modified: '2026-12-21'
name: Scrynum
nav: Providers
network: true
overview: 'Scrynum is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Domains, Web Intelligence, CMS Detection, and TLS Certificates.


  The Scrynum catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Scrynum''s developer surface includes changelog, documentation, API reference, getting-started guide, pricing, signup flow, and 23 more developer resources.'
plans:
- name: Scrynum Plans Pricing
  plan_count: 5
  slug: scrynum-com-plans-pricing
random_paper: 29
rate_limits:
- limit_count: 5
  name: Scrynum Rate Limits
  slug: scrynum-com-rate-limits
rules:
- authorship: generated
  effective_rule_count: 88
  extends:
  - spectral:oas
  name: Scrynum API Rules
  rule_count: 47
  severity_counts:
    error: 45
    hint: 0
    info: 1
    warn: 1
  slug: scrynum-com-rules
score:
  band: developing
  composite: 47.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.54
      facet: regulatory
      mean: 15.1
      score: 25.4
      weight: 0.15
    base: 46.15
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 47.69
  coverage:
    artifact_dirs: 20
    catalog_earned: 86.8
    catalog_earned_first_party: 24.0
    catalog_gap: 28.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 15.7
  facets:
    access_clarity: 61.7
    contract_governance: 22.0
    contract_quality: 28.9
    developer_ergonomics: 34.9
    discoverability: 76.8
    operational_transparency: 71.4
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 32.0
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
    score: 25.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: rising
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Scrynum Domain Security
  slug: scrynum-com-domain-security
  summary_line: TLSv1.3 · HSTS
- kind: vulnerability-disclosure
  name: Scrynum Vulnerability Disclosure
  slug: scrynum-com-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: scrynum-com
tags:
- Company
- Domains
- Web Intelligence
- CMS Detection
- TLS Certificates
- DNS
- Datasets
website: https://scrynum.com/
---
