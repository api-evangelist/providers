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
api_count: 1
apis:
- baseURL: https://app.netlas.io
  baseurl_source: declared
  description: 'Netlas API as documented publicly: 12 operations. Contract generated from the documentation by API Evangelist (2026-11-16); not the provider''s own document.'
  name: Netlas API
  slug: netlas-api
artifact_total: 11
common:
- group: other
  href: https://artifacts.apis.io/netlas/capabilities/netlas-capability-edges.yml
  title: Netlas Business Capability Map
  type: CapabilityMap
  url: capabilities/netlas-capability-edges.yml
- group: commercial
  href: https://artifacts.apis.io/netlas/plans/netlas-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/netlas-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/netlas/rules/netlas-rules.yml
  title: ''
  type: Spectral
  url: rules/netlas-rules.yml
- group: design
  href: https://artifacts.apis.io/netlas/json-ld/netlas-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/netlas-context.jsonld
- group: design
  href: https://artifacts.apis.io/netlas/vocabulary/netlas-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/netlas-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/netlas/data-model/netlas-data-model.yml
  title: ''
  type: DataModel
  url: data-model/netlas-data-model.yml
- group: operate
  href: https://artifacts.apis.io/netlas/changelog/netlas-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/netlas-changelog.yml
- group: design
  href: https://artifacts.apis.io/netlas/conformance/netlas-conformance.yml
  title: ''
  type: Conformance
  url: conformance/netlas-conformance.yml
- group: agent
  href: https://artifacts.apis.io/netlas/llms/netlas-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/netlas-llms.txt
- group: other
  href: https://artifacts.apis.io/netlas/hosts/netlas-hosts.yml
  title: ''
  type: Hosts
  url: hosts/netlas-hosts.yml
- group: other
  href: https://artifacts.apis.io/netlas/vendors/netlas-vendors.yml
  title: ''
  type: Vendors
  url: vendors/netlas-vendors.yml
- group: build
  href: https://artifacts.apis.io/netlas/packages/netlas-packages.yml
  title: ''
  type: SDKs
  url: packages/netlas-packages.yml
- group: build
  href: https://artifacts.apis.io/netlas/packages/netlas-packages.yml
  title: ''
  type: Packages
  url: packages/netlas-packages.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://netlas.io/blog/terms_updated/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://netlas.io/legal/privacy_policy/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/netlas-io
- group: operate
  title: ''
  type: ChangeLog
  url: https://docs.netlas.io/changelog/
- group: company
  title: ''
  type: Blog
  url: https://netlas.io/blog/
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.netlas.io/quick-start/
- group: auth
  href: https://artifacts.apis.io/netlas/security/netlas-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/netlas-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://netlas.io/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.netlas.io/
- group: docs
  title: ''
  type: APIReference
  url: https://docs.netlas.io/api-reference/
- group: commercial
  title: ''
  type: Pricing
  url: https://netlas.io/pricing/
created: '2026-11-16'
description: Netlas LLC provides a comprehensive internet-wide scanning and OSINT platform that enables security researchers and organizations to discover, monitor, and analyze internet assets. The service offers tools for DNS, WHOIS, SSL certificate lookup, IoT device discovery, attack surface mapping, and data export via a web console, API, and CLI. Netlas helps identify vulnerable devices, track shadow IT, and conduct threat hunting across the global internet.
image: https://netlas.io/images/badge.png
json_schemas:
- name: GetApiIndicesResponse
  property_count: 11
  slug: netlas-get-api-indices-response
- name: GetApiScannerIdReportResponse
  property_count: 10
  slug: netlas-get-api-scanner-id-report-response
- name: GetApiScannerIdResponse
  property_count: 11
  slug: netlas-get-api-scanner-id-response
- name: GetApiScannerResponse
  property_count: 11
  slug: netlas-get-api-scanner-response
- name: GetApiScanner1RescanResponse
  property_count: 11
  slug: netlas-get-api-scanner1-rescan-response
- name: GetApiUsersCurrentResponse
  property_count: 22
  slug: netlas-get-api-users-current-response
jsonld:
- class_count: 7
  name: Netlas Context
  property_count: 48
  slug: netlas-context
layout: provider
modified: '2026-11-16'
name: Netlas
nav: Providers
network: true
overview: 'Netlas is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Security, OSINT, Internet Scanning, and Threat Intelligence.


  The Netlas catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Netlas'' developer surface includes changelog, engineering blog, getting-started guide, documentation, API reference, pricing, and 18 more developer resources.'
plans:
- name: Netlas Plans Pricing
  plan_count: 6
  slug: netlas-plans-pricing
random_paper: 7
rules:
- authorship: generated
  effective_rule_count: 83
  extends:
  - spectral:oas
  name: Netlas API Rules
  rule_count: 42
  severity_counts:
    error: 40
    hint: 0
    info: 1
    warn: 1
  slug: netlas-rules
score:
  band: thin
  composite: 37.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.05
      facet: regulatory
      mean: 15.1
      score: 15.4
      weight: 0.15
    base: 37.12
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 37.16
  coverage:
    artifact_dirs: 22
    catalog_earned: 74.8
    catalog_earned_first_party: 12.0
    catalog_gap: 40.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 51.1
    contract_governance: 22.0
    contract_quality: 28.1
    developer_ergonomics: 37.2
    discoverability: 73.2
    operational_transparency: 19.0
  previous_composite: 37.2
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
  name: Netlas Domain Security
  slug: netlas-domain-security
  summary_line: TLSv1.3 · DNSSEC · DMARC
slug: netlas
tags:
- Company
- Security
- OSINT
- Internet Scanning
- Threat Intelligence
website: https://netlas.io/
---
