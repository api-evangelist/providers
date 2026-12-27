---
access_model:
  confidence: medium
  label: Freemium
  onboarding: unknown
  pricing: freemium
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
    operation_distinctiveness: mostly
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: false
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
  score: 15.3
  scored_at: '2026-12-26'
api_count: 2
apis:
- description: API for website performance testing, providing scan results and metrics.
  name: Evenfaster API
  slug: evenfaster-api
- baseURL: https://evenfaster.ai
  baseurl_source: declared
  description: Evenfaster API as documented publicly. Contract generated from the documentation by API Evangelist (2026-12-23); not the provider's own document.
  name: Evenfaster API
  slug: evenfaster-ai-api
artifact_total: 13
common:
- group: commercial
  href: https://artifacts.apis.io/evenfaster-ai/plans/evenfaster-ai-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/evenfaster-ai-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/evenfaster-ai/rules/evenfaster-ai-rules.yml
  title: ''
  type: Spectral
  url: rules/evenfaster-ai-rules.yml
- group: design
  href: https://artifacts.apis.io/evenfaster-ai/json-ld/evenfaster-ai-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/evenfaster-ai-context.jsonld
- group: design
  href: https://artifacts.apis.io/evenfaster-ai/vocabulary/evenfaster-ai-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/evenfaster-ai-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/evenfaster-ai/data-model/evenfaster-ai-data-model.yml
  title: ''
  type: DataModel
  url: data-model/evenfaster-ai-data-model.yml
- group: operate
  href: https://artifacts.apis.io/evenfaster-ai/changelog/evenfaster-ai-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/evenfaster-ai-changelog.yml
- group: auth
  href: https://artifacts.apis.io/evenfaster-ai/authentication/evenfaster-ai-authentication.yml
  title: ''
  type: Authentication
  url: authentication/evenfaster-ai-authentication.yml
- group: design
  href: https://artifacts.apis.io/evenfaster-ai/conformance/evenfaster-ai-conformance.yml
  title: ''
  type: Conformance
  url: conformance/evenfaster-ai-conformance.yml
- group: agent
  href: https://artifacts.apis.io/evenfaster-ai/llms/evenfaster-ai-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/evenfaster-ai-llms.txt
- group: other
  href: https://artifacts.apis.io/evenfaster-ai/hosts/evenfaster-ai-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/evenfaster-ai-hosts.yml
- group: other
  href: https://artifacts.apis.io/evenfaster-ai/vendors/evenfaster-ai-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/evenfaster-ai-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://evenfaster.ai/docs/terms-of-service
- group: operate
  title: ''
  type: Support
  url: https://evenfaster.ai/support
- group: start
  title: ''
  type: Login
  url: https://evenfaster.ai/scan/login
- group: operate
  title: ''
  type: ChangeLog
  url: https://evenfaster.ai/docs/changelog
- group: auth
  href: https://artifacts.apis.io/evenfaster-ai/security/evenfaster-ai-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/evenfaster-ai-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://evenfaster.ai
- group: docs
  title: ''
  type: Documentation
  url: https://evenfaster.ai/docs/api/
- group: commercial
  title: ''
  type: Pricing
  url: https://evenfaster.ai/scan/pricing
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://evenfaster.ai/docs/report-privacy-and-retention
coverage:
  checked: '2026-12-23'
  detail: Documentation pages are publicly reachable but no OpenAPI, AsyncAPI, GraphQL, or other machine‑readable contract was found.
  evidence:
  - status: 200
    url: https://evenfaster.ai/docs/api/
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-12-23'
description: Evenfaster provides a cloud web performance testing service that runs real Chrome browsers on isolated containers with consistent hardware and network conditions. It generates detailed reports including performance scores, build quality metrics, waterfall charts, and Core Web Vitals. Users can start scans via the web UI or API, choose test locations, and compare results across plans. The service offers free and paid tiers, with API keys for paid accounts, and no webhooks; results are polled. Documentation covers getting started, report interpretation, and advanced scan options.
image: https://evenfaster.ai/img/og-image.png
json_schemas:
- name: GetScanV1CompareResponse
  property_count: 5
  slug: evenfaster-ai-get-scan-v1-compare-response
- name: GetScanV1OptionsResponse
  property_count: 5
  slug: evenfaster-ai-get-scan-v1-options-response
- name: GetV1OptionsResponse
  property_count: 4
  slug: evenfaster-ai-get-v1-options-response
- name: GetV1ScansIdResponse
  property_count: 4
  slug: evenfaster-ai-get-v1-scans-id-response
- name: PostScanV1ScansResponse
  property_count: 4
  slug: evenfaster-ai-post-scan-v1-scans-response
- name: PostV1ScansResponse
  property_count: 4
  slug: evenfaster-ai-post-v1-scans-response
jsonld:
- class_count: 19
  name: Evenfaster Ai Context
  property_count: 30
  slug: evenfaster-ai-context
layout: provider
modified: '2026-12-23'
name: Evenfaster
nav: Providers
network: true
overview: 'Evenfaster is listed with 2 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Web Performance, Chrome Testing, Software-as-a-Service, and Performance Metrics.


  The Evenfaster catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Evenfaster''s developer surface includes changelog, authentication, support, documentation, pricing, and 15 more developer resources.'
plans:
- name: Evenfaster Plans Pricing
  plan_count: 5
  slug: evenfaster-ai-plans-pricing
random_paper: 2
rules:
- authorship: generated
  effective_rule_count: 85
  extends:
  - spectral:oas
  name: Evenfaster API Rules
  rule_count: 44
  severity_counts:
    error: 42
    hint: 0
    info: 1
    warn: 1
  slug: evenfaster-ai-rules
score:
  band: thin
  composite: 35.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.54
      facet: regulatory
      mean: 15.1
      score: 18.7
      weight: 0.15
    base: 34.72
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 35.26
  coverage:
    artifact_dirs: 18
    catalog_earned: 64.8
    catalog_earned_first_party: 12.0
    catalog_gap: 50.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 61.7
    contract_governance: 22.0
    contract_quality: 28.9
    developer_ergonomics: 25.6
    discoverability: 55.4
    operational_transparency: 14.3
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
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
    score: 18.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: Evenfaster Authentication
  slug: evenfaster-ai-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: Evenfaster Domain Security
  slug: evenfaster-ai-domain-security
  summary_line: TLSv1.3 · DMARC
slug: evenfaster-ai
tags:
- Web Performance
- Chrome Testing
- Software-as-a-Service
- Performance Metrics
website: https://evenfaster.ai
---
