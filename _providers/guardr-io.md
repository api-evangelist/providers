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
- description: Guardr REST API for site health checks, scans, account and site management.
  name: Guardr API
  slug: guardr-api
- baseURL: https://api.guardr.io
  baseurl_source: declared
  description: 'Guardr API as documented publicly: 14 operations. Contract generated from the documentation by API Evangelist (2026-11-11); not the provider''s own document.'
  name: Guardr API
  slug: guardr-io-api
artifact_total: 12
common:
- group: commercial
  href: https://artifacts.apis.io/guardr-io/plans/guardr-io-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/guardr-io-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/guardr-io/rules/guardr-io-rules.yml
  title: ''
  type: Spectral
  url: rules/guardr-io-rules.yml
- group: design
  href: https://artifacts.apis.io/guardr-io/json-ld/guardr-io-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/guardr-io-context.jsonld
- group: design
  href: https://artifacts.apis.io/guardr-io/vocabulary/guardr-io-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/guardr-io-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/guardr-io/data-model/guardr-io-data-model.yml
  title: ''
  type: DataModel
  url: data-model/guardr-io-data-model.yml
- group: design
  href: https://artifacts.apis.io/guardr-io/conformance/guardr-io-conformance.yml
  title: ''
  type: Conformance
  url: conformance/guardr-io-conformance.yml
- group: agent
  href: https://artifacts.apis.io/guardr-io/llms/guardr-io-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/guardr-io-llms.txt
- group: other
  href: https://artifacts.apis.io/guardr-io/hosts/guardr-io-hosts.yml
  title: ''
  type: Hosts
  url: hosts/guardr-io-hosts.yml
- group: other
  href: https://artifacts.apis.io/guardr-io/vendors/guardr-io-vendors.yml
  title: ''
  type: Vendors
  url: vendors/guardr-io-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://guardr.io/terms/
- group: operate
  title: ''
  type: Support
  url: https://guardr.io/support/
- group: operate
  title: ''
  type: StatusPage
  url: https://status.guardr.io/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://guardr.io/privacy/
- group: commercial
  title: ''
  type: Pricing
  url: https://guardr.io/pricing/
- group: start
  title: ''
  type: Login
  url: https://guardr.io/sign-in/
- group: docs
  title: ''
  type: Documentation
  url: https://guardr.io/docs/
- group: company
  title: ''
  type: Blog
  url: https://guardr.io/blog/
- group: start
  title: ''
  type: GettingStarted
  url: https://guardr.io/docs/getting-started/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://api.guardr.io</pre
- group: auth
  href: https://artifacts.apis.io/guardr-io/security/guardr-io-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/guardr-io-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://guardr.io/
coverage:
  checked: '2026-11-11'
  detail: API documentation is rendered via JavaScript and no machine‑readable OpenAPI spec is publicly available.
  evidence:
  - status: 200
    url: https://guardr.io/docs/api/
  reason: js-rendered-docs
  state: unreadable
created: '2026-11-10'
description: Guardr provides website health monitoring and uptime checking services. It continuously checks sites for uptime, SSL certificate expiry, performance, security headers, DNS records, and other health indicators, offering real‑time alerts via email or webhooks. The platform includes a public status page and PDF reporting, with a free tier for a single site and paid plans for multiple sites.
image: https://guardr.io/og-image-v2.jpg
json_schemas:
- name: GetApiEnrollmentTokensResponse
  property_count: 1
  slug: guardr-io-get-api-enrollment-tokens-response
- name: GetV1ScanDomainResponse
  property_count: 9
  slug: guardr-io-get-v1-scan-domain-response
- name: PostApiEnrollmentTokensResponse
  property_count: 7
  slug: guardr-io-post-api-enrollment-tokens-response
- name: PostV1EnrollRequest
  property_count: 2
  slug: guardr-io-post-v1-enroll-request
- name: PostV1ScanExampleComResponse
  property_count: 5
  slug: guardr-io-post-v1-scan-example-com-response
- name: PostV1ScanResponse
  property_count: 9
  slug: guardr-io-post-v1-scan-response
jsonld:
- class_count: 16
  name: Guardr Io Context
  property_count: 29
  slug: guardr-io-context
layout: provider
modified: '2026-11-10'
name: Guardr
nav: Providers
network: true
overview: 'Guardr is listed with 2 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Monitoring, Uptime, SSL, Security, and Websites.


  The Guardr catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Guardr''s developer surface includes support, pricing, documentation, engineering blog, getting-started guide, and 16 more developer resources.'
plans:
- name: Guardr Plans Pricing
  plan_count: 2
  slug: guardr-io-plans-pricing
random_paper: 26
rules:
- authorship: generated
  effective_rule_count: 87
  extends:
  - spectral:oas
  name: Guardr API Rules
  rule_count: 46
  severity_counts:
    error: 43
    hint: 0
    info: 2
    warn: 1
  slug: guardr-io-rules
score:
  band: thin
  composite: 36.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.21
      facet: regulatory
      mean: 15.1
      score: 16.5
      weight: 0.15
    base: 36.2
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 36.41
  coverage:
    artifact_dirs: 20
    catalog_earned: 70.8
    catalog_earned_first_party: 8.0
    catalog_gap: 44.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 53.2
    contract_governance: 22.0
    contract_quality: 28.9
    developer_ergonomics: 32.6
    discoverability: 73.2
    operational_transparency: 14.3
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 36.4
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
    score: 16.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/guardr-io/guardr-io-2026-12-08T213538.png
security:
- kind: domain-security
  name: Guardr Domain Security
  slug: guardr-io-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
slug: guardr-io
tags:
- Monitoring
- Uptime
- SSL
- Security
- Websites
website: https://guardr.io/
---
