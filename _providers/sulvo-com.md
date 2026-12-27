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
    cli: half
    consent_identity: signal
    delegated_identity: false
    dns_aid_index: true
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: false
    event_surface_described: false
    idempotency: false
    markdown_negotiation: true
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
    well_known_catalog: true
  schema_version: '0.2'
  score: 23.7
  scored_at: '2026-12-26'
api_count: 1
apis:
- baseURL: https://surge.sulvo.com
  baseurl_source: declared
  description: 'Sulvo API as documented publicly: 17 operations. Contract generated from the documentation by API Evangelist (2026-11-25); not the provider''s own document.'
  name: Sulvo API
  slug: sulvo-com-api
artifact_total: 11
common:
- group: commercial
  href: https://artifacts.apis.io/sulvo-com/plans/sulvo-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/sulvo-com-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/sulvo-com/rules/sulvo-com-rules.yml
  title: ''
  type: Spectral
  url: rules/sulvo-com-rules.yml
- group: design
  href: https://artifacts.apis.io/sulvo-com/json-ld/sulvo-com-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/sulvo-com-context.jsonld
- group: design
  href: https://artifacts.apis.io/sulvo-com/vocabulary/sulvo-com-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/sulvo-com-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/sulvo-com/data-model/sulvo-com-data-model.yml
  title: ''
  type: DataModel
  url: data-model/sulvo-com-data-model.yml
- group: build
  href: https://artifacts.apis.io/sulvo-com/cli/sulvo-com-cli.yml
  title: ''
  type: CLI
  url: cli/sulvo-com-cli.yml
- group: design
  href: https://artifacts.apis.io/sulvo-com/conformance/sulvo-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/sulvo-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/sulvo-com/llms/sulvo-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/sulvo-com-llms.txt
- group: agent
  href: https://artifacts.apis.io/sulvo-com/well-known/sulvo-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/sulvo-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/sulvo-com/hosts/sulvo-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/sulvo-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/sulvo-com/vendors/sulvo-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/sulvo-com-vendors.yml
- group: build
  href: https://artifacts.apis.io/sulvo-com/packages/sulvo-com-packages.yml
  title: ''
  type: SDKs
  url: packages/sulvo-com-packages.yml
- group: build
  href: https://artifacts.apis.io/sulvo-com/packages/sulvo-com-packages.yml
  title: ''
  type: Packages
  url: packages/sulvo-com-packages.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://sulvo.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://sulvo.com/privacy
- group: commercial
  title: ''
  type: Pricing
  url: https://sulvo.com/pricing
- group: start
  title: ''
  type: DeveloperPortal
  url: https://sulvo.com/developers
- group: start
  title: ''
  type: GettingStarted
  url: https://sulvo.com/publisher-revenue-audit
- group: docs
  title: ''
  type: Documentation
  url: https://help.sulvo.com/
- group: auth
  href: https://artifacts.apis.io/sulvo-com/security/sulvo-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/sulvo-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://sulvo.com/
created: '2026-11-25'
description: Sulvo provides a platform that helps publishers diagnose, optimize, and recover lost ad revenue. Their tools include free diagnostics, impression recovery, and enterprise solutions to improve ad performance across display and video. Sulvo aims to give independent web publishers clearer insights and better monetization strategies through a suite of analytics and optimization services.
image: https://sulvo.com/og-sulvo-platform.jpg
json_schemas:
- name: GetApiV1ReportsBotScoringResponse
  property_count: 3
  slug: sulvo-com-get-api-v1-reports-bot-scoring-response
- name: PostApiV2ReportsSaveAdvancedReportRequest
  property_count: 8
  slug: sulvo-com-post-api-v2-reports-save-advanced-report-request
- name: PostV1PublisherRevenueAuditsRequest
  property_count: 2
  slug: sulvo-com-post-v1-publisher-revenue-audits-request
- name: PutApiV2InventoryAutoStickyUnitsRequest
  property_count: 3
  slug: sulvo-com-put-api-v2-inventory-auto-sticky-units-request
- name: PutApiV2InventoryInterstitialUnitsRequest
  property_count: 3
  slug: sulvo-com-put-api-v2-inventory-interstitial-units-request
- name: PutApiV2InventoryUnitRequest
  property_count: 6
  slug: sulvo-com-put-api-v2-inventory-unit-request
jsonld:
- class_count: 6
  name: Sulvo Com Context
  property_count: 18
  slug: sulvo-com-context
layout: provider
modified: '2026-11-25'
name: Sulvo
nav: Providers
network: true
overview: 'Sulvo is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Advertising, Revenue, Analytics, and Publishers.


  The Sulvo catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Sulvo''s developer surface includes CLI, pricing, getting-started guide, documentation, and 17 more developer resources.'
plans:
- name: Sulvo Plans Pricing
  plan_count: 2
  slug: sulvo-com-plans-pricing
random_paper: 13
rules:
- authorship: generated
  effective_rule_count: 86
  extends:
  - spectral:oas
  name: Sulvo API Rules
  rule_count: 45
  severity_counts:
    error: 43
    hint: 0
    info: 1
    warn: 1
  slug: sulvo-com-rules
score:
  band: thin
  composite: 35.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.05
      facet: regulatory
      mean: 15.1
      score: 15.4
      weight: 0.15
    base: 35.85
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 35.89
  coverage:
    artifact_dirs: 19
    catalog_earned: 70.8
    catalog_earned_first_party: 8.0
    catalog_gap: 44.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 42.6
    contract_governance: 35.6
    contract_quality: 28.9
    developer_ergonomics: 37.2
    discoverability: 83.9
    operational_transparency: 0.0
  previous_composite: 35.9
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
    score: 15.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Sulvo Domain Security
  slug: sulvo-com-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
slug: sulvo-com
tags:
- Company
- Advertising
- Revenue
- Analytics
- Publishers
website: https://sulvo.com/
---
