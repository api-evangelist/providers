---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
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
    auth_clarity: false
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
  score: 12.0
  scored_at: '2026-12-26'
api_count: 2
apis:
- description: Provides threat intelligence endpoints such as IP, domain, asset reports and more, as listed on the developer integration page.
  name: Criminal IP API
  slug: criminal-ip-api-2
- baseURL: https://api.criminalip.io
  baseurl_source: declared
  description: 'Criminal IP API as documented publicly: 45 operations. Contract generated from the documentation by API Evangelist (2026-11-16); not the provider''s own document.'
  name: Criminal IP API
  slug: criminal-ip-api
artifact_total: 9
common:
- group: other
  href: https://artifacts.apis.io/criminal-ip/capabilities/criminal-ip-capability-edges.yml
  title: Criminal IP Business Capability Map
  type: CapabilityMap
  url: capabilities/criminal-ip-capability-edges.yml
- group: design
  href: https://artifacts.apis.io/criminal-ip/rules/criminal-ip-rules.yml
  title: ''
  type: Spectral
  url: rules/criminal-ip-rules.yml
- group: design
  href: https://artifacts.apis.io/criminal-ip/json-ld/criminal-ip-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/criminal-ip-context.jsonld
- group: design
  href: https://artifacts.apis.io/criminal-ip/vocabulary/criminal-ip-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/criminal-ip-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/criminal-ip/data-model/criminal-ip-data-model.yml
  title: ''
  type: DataModel
  url: data-model/criminal-ip-data-model.yml
- group: design
  href: https://artifacts.apis.io/criminal-ip/conformance/criminal-ip-conformance.yml
  title: ''
  type: Conformance
  url: conformance/criminal-ip-conformance.yml
- group: other
  href: https://artifacts.apis.io/criminal-ip/hosts/criminal-ip-hosts.yml
  title: ''
  type: Hosts
  url: hosts/criminal-ip-hosts.yml
- group: other
  href: https://artifacts.apis.io/criminal-ip/vendors/criminal-ip-vendors.yml
  title: ''
  type: Vendors
  url: vendors/criminal-ip-vendors.yml
- group: build
  href: https://artifacts.apis.io/criminal-ip/packages/criminal-ip-packages.yml
  title: ''
  type: SDKs
  url: packages/criminal-ip-packages.yml
- group: build
  href: https://artifacts.apis.io/criminal-ip/packages/criminal-ip-packages.yml
  title: ''
  type: Packages
  url: packages/criminal-ip-packages.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.criminalip.io/about/terms-of-service
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.criminalip.io/about/privacy
- group: company
  title: ''
  type: Newsroom
  url: https://search.criminalip.io/en/news
- group: start
  title: ''
  type: DeveloperPortal
  url: https://search.criminalip.io/en/developer/api-integrations
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/criminalip
- group: auth
  href: https://artifacts.apis.io/criminal-ip/security/criminal-ip-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/criminal-ip-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://criminalip.io/
coverage:
  checked: '2026-11-16'
  detail: API documentation requires contacting support and does not provide a public machine‑readable spec.
  evidence:
  - status: 200
    url: https://search.criminalip.io/developer/api-integrations
  reason: auth-required
  state: gated
created: '2026-11-16'
description: Criminal IP provides a comprehensive threat intelligence platform that aggregates, analyzes, and delivers real‑time cyber threat data. Its services include a search engine for IPs, domains, and other assets, attack surface monitoring (ASM), and fraud detection solutions (FDS). The platform helps security teams across financial services, government, healthcare, gaming, and manufacturing sectors to uncover exposed assets, detect malicious activity, and reduce risk through enriched context and AI‑powered insights.
image: https://www.criminalip.io/assets/logo.png
json_schemas:
- name: GetIpVpnResponse
  property_count: 1
  slug: criminal-ip-get-ip-vpn-response
- name: GetV1AssetSearchResponse
  property_count: 4
  slug: criminal-ip-get-v1-asset-search-response
- name: GetV1BannerStatsResponse
  property_count: 1
  slug: criminal-ip-get-v1-banner-stats-response
- name: PostV1UserMeResponse
  property_count: 1
  slug: criminal-ip-post-v1-user-me-response
jsonld:
- class_count: 4
  name: Criminal Ip Context
  property_count: 3
  slug: criminal-ip-context
layout: provider
modified: '2026-11-16'
name: Criminal IP
nav: Providers
network: true
overview: 'Criminal IP is listed with 2 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Threat Intelligence, Cybersecurity, and Data.


  The Criminal IP catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.'
random_paper: 29
rules:
- authorship: generated
  effective_rule_count: 78
  extends:
  - spectral:oas
  name: Criminal IP API Rules
  rule_count: 37
  severity_counts:
    error: 35
    hint: 0
    info: 1
    warn: 1
  slug: criminal-ip-rules
score:
  band: emerging
  composite: 20.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.12
      facet: regulatory
      mean: 15.1
      score: 14.3
      weight: 0.15
    base: 20.57
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 20.45
  coverage:
    artifact_dirs: 18
    catalog_earned: 46.8
    catalog_earned_first_party: 0.0
    catalog_gap: 68.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 17.0
    contract_governance: 22.0
    contract_quality: 22.6
    developer_ergonomics: 16.3
    discoverability: 50.0
    operational_transparency: 4.8
  previous_composite: 20.5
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
    score: 14.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Criminal IP Domain Security
  slug: criminal-ip-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
slug: criminal-ip
tags:
- Company
- Threat Intelligence
- Cybersecurity
- Data
website: https://criminalip.io/
---
