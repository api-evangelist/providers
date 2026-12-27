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
  band: agent-native
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: signal
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: na
    dynamic_client_registration: true
    error_semantics: verified
    event_surface_described: false
    idempotency: na
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: na
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: na
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 47.2
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 0
  human_in_the_loop: 0
  name: NetAPI Telecom Agentic Access
  operation_count: 3
  slug: netapi-com-agentic-access
  summary_line: 3 operations
api_count: 1
apis:
- baseURL: https://netapi.com
  baseurl_source: declared
  description: Free datasets served outside /api2/
  name: NetAPI Telecom Free Datasets API
  slug: netapi-com-free-datasets-api
- baseURL: https://netapi.com
  baseurl_source: declared
  description: The JSON API (/api-json/) for integrations and AI tools
  name: NetAPI Telecom JSON API
  slug: netapi-com-json-api-api
- baseURL: https://netapi.com
  baseurl_source: declared
  description: Free lists of zones, DNS providers and registrars
  name: NetAPI Telecom Reference API
  slug: netapi-com-reference-api
artifact_total: 9
common:
- group: agent
  href: https://artifacts.apis.io/netapi-com/agentic-access/netapi-com-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/netapi-com-agentic-access.yml
- group: commercial
  href: https://artifacts.apis.io/netapi-com/plans/netapi-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/netapi-com-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/netapi-com/rules/netapi-com-rules.yml
  title: ''
  type: Spectral
  url: rules/netapi-com-rules.yml
- group: design
  href: https://artifacts.apis.io/netapi-com/json-ld/netapi-com-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/netapi-com-context.jsonld
- group: design
  href: https://artifacts.apis.io/netapi-com/vocabulary/netapi-com-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/netapi-com-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/netapi-com/data-model/netapi-com-data-model.yml
  title: ''
  type: DataModel
  url: data-model/netapi-com-data-model.yml
- group: design
  href: https://artifacts.apis.io/netapi-com/errors/netapi-com-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/netapi-com-problem-types.yml
- group: design
  href: https://artifacts.apis.io/netapi-com/conformance/netapi-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/netapi-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/netapi-com/llms/netapi-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/netapi-com-llms.txt
- group: agent
  href: https://artifacts.apis.io/netapi-com/well-known/netapi-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/netapi-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/netapi-com/hosts/netapi-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/netapi-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/netapi-com/vendors/netapi-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/netapi-com-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://netapi.com/tos/
- group: operate
  title: ''
  type: Support
  url: https://netapi.com/help/api/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://netapi.com/privacy/
- group: commercial
  title: ''
  type: Pricing
  url: https://netapi.com/plans/
- group: auth
  href: https://artifacts.apis.io/netapi-com/authentication/netapi-com-authentication.yml
  title: ''
  type: Authentication
  url: authentication/netapi-com-authentication.yml
- group: auth
  href: https://artifacts.apis.io/netapi-com/security/netapi-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/netapi-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://netapi.com/
created: '2026-11-19'
description: NetAPI Telecom provides downloadable domain lists, WHOIS and DNS datasets, and newly registered domain information via API. Updated daily, it covers over 499 million domains across 1,584 TLDs, offering services such as domain lookup, IP lookup, compromised IPs and URLs, and various research reports.
image: https://netapi.com/static/icons/android-chrome-512x512.png?v=2026-11
jsonld:
- class_count: 1
  name: Netapi Com Context
  property_count: 1
  slug: netapi-com-context
layout: provider
modified: '2026-11-19'
name: NetAPI Telecom
nav: Providers
network: true
overview: 'NetAPI Telecom publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 3 APIs: Free Datasets API, JSON API, and Reference API. Tagged areas include Domain Lists, DNS Data, WHOIS, Threat Intelligence, and Data Feed.


  The NetAPI Telecom catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  NetAPI Telecom''s developer surface includes support, pricing, authentication, and 16 more developer resources.'
plans:
- name: NetAPI Telecom Plans Pricing
  plan_count: 3
  slug: netapi-com-plans-pricing
random_paper: 5
rules:
- authorship: generated
  effective_rule_count: 100
  extends:
  - spectral:oas
  name: NetAPI Telecom API Rules
  rule_count: 59
  severity_counts:
    error: 57
    hint: 0
    info: 1
    warn: 1
  slug: netapi-com-rules
score:
  band: thin
  composite: 38.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.54
      facet: regulatory
      mean: 15.1
      score: 18.7
      weight: 0.15
    base: 37.82
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 38.36
  coverage:
    artifact_dirs: 20
    catalog_earned: 59.8
    catalog_earned_first_party: 12.0
    catalog_gap: 55.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 51.1
    contract_governance: 22.0
    contract_quality: 57.5
    developer_ergonomics: 16.3
    discoverability: 73.2
    operational_transparency: 0.0
  previous_composite: 38.4
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 3
    mcp: unknown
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
    note: 'Not scored: this provider''s published contracts declare no write operations, and a read-only API cannot create-or-update. Excluded from the denominator, not zeroed.'
    reason: read_only
security:
- kind: authentication
  name: NetAPI Telecom Authentication
  slug: netapi-com-authentication
  summary_line: apiKey/http · 2 schemes
- kind: domain-security
  name: NetAPI Telecom Domain Security
  slug: netapi-com-domain-security
  summary_line: TLSv1.3 · DMARC
slug: netapi-com
tags:
- Domain Lists
- DNS Data
- WHOIS
- Threat Intelligence
- Data Feed
website: https://netapi.com/
---
