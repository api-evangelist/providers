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
  band: agent-ready
  dimensions:
    agent_card: conformant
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
    error_semantics: verified
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: verified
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
    usage_api: true
    well_known_catalog: true
  schema_version: '0.2'
  score: 36.4
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: IP geolocation, network and ISP data, IP blacklist status and MAC vendor lookup.
  name: IPWhois.net API
  slug: ipwhoisnet-api
- baseURL: https://ipwhois.net/api/v1
  baseurl_source: declared
  description: One key works for all three services. Every call needs an API key; a free key (1,000 IP, 1,000 blacklist and 1,000 MAC lookups a day, 1 request per second, basic fields) is created at https://ipwhois.
  name: IPWhois.net API API
  slug: ipwhois-net-api-api
artifact_total: 11
common:
- group: design
  href: https://artifacts.apis.io/ipwhois-net/rules/ipwhois-net-rules.yml
  title: ''
  type: Spectral
  url: rules/ipwhois-net-rules.yml
- group: design
  href: https://artifacts.apis.io/ipwhois-net/json-ld/ipwhois-net-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/ipwhois-net-context.jsonld
- group: design
  href: https://artifacts.apis.io/ipwhois-net/vocabulary/ipwhois-net-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/ipwhois-net-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/ipwhois-net/data-model/ipwhois-net-data-model.yml
  title: ''
  type: DataModel
  url: data-model/ipwhois-net-data-model.yml
- group: design
  href: https://artifacts.apis.io/ipwhois-net/errors/ipwhois-net-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/ipwhois-net-problem-types.yml
- group: design
  href: https://artifacts.apis.io/ipwhois-net/conformance/ipwhois-net-conformance.yml
  title: ''
  type: Conformance
  url: conformance/ipwhois-net-conformance.yml
- group: agent
  href: https://artifacts.apis.io/ipwhois-net/llms/ipwhois-net-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/ipwhois-net-llms.txt
- group: other
  href: https://artifacts.apis.io/ipwhois-net/a2a/ipwhois-net-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/ipwhois-net-a2a.yml
- group: agent
  href: https://artifacts.apis.io/ipwhois-net/well-known/ipwhois-net-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/ipwhois-net-well-known.yml
- group: other
  href: https://artifacts.apis.io/ipwhois-net/hosts/ipwhois-net-hosts.yml
  title: ''
  type: Hosts
  url: hosts/ipwhois-net-hosts.yml
- group: other
  href: https://artifacts.apis.io/ipwhois-net/vendors/ipwhois-net-vendors.yml
  title: ''
  type: Vendors
  url: vendors/ipwhois-net-vendors.yml
- group: auth
  href: https://artifacts.apis.io/ipwhois-net/security/ipwhois-net-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/ipwhois-net-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://ipwhois.net
- group: docs
  title: ''
  type: Documentation
  url: https://ipwhois.net/api-docs
- group: commercial
  title: ''
  type: Pricing
  url: https://ipwhois.net/pricing
- group: company
  title: ''
  type: About
  url: https://ipwhois.net/about
- group: operate
  title: ''
  type: Contact
  url: https://ipwhois.net/contact
- group: commercial
  title: ''
  type: TermsOfService
  url: https://ipwhois.net/terms-of-use
created: '2026-11-21'
description: IPWhois.net provides a simple REST API for IP address lookup, delivering geolocation, ASN, carrier, and threat data. The service is built and run by Ivan B., an electrical engineer from Croatia, and operates its own databases with EU hosting. It offers no sign‑up or paywall, focusing on straightforward, privacy‑respectful queries for developers and businesses.
json_schemas:
- name: BlacklistBatch
  property_count: 4
  slug: ipwhois-net-blacklist-batch
- name: BlacklistResult
  property_count: 4
  slug: ipwhois-net-blacklist-result
- name: Generic
  property_count: 1
  slug: ipwhois-net-generic
- name: IpBatch
  property_count: 4
  slug: ipwhois-net-ip-batch
- name: IpResult
  property_count: 10
  slug: ipwhois-net-ip-result
- name: MacResult
  property_count: 13
  slug: ipwhois-net-mac-result
jsonld:
- class_count: 8
  name: Ipwhois Net Context
  property_count: 28
  slug: ipwhois-net-context
layout: provider
modified: '2026-11-21'
name: IPWhois.net
nav: Providers
network: true
overview: 'IPWhois.net publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 2 APIs, including API API, and 1 more. Tagged areas include Company, IP, Geolocation, ASN, and threat.


  The IPWhois.net catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  IPWhois.net''s developer surface includes documentation, pricing, and 16 more developer resources.'
random_paper: 23
rules:
- authorship: generated
  effective_rule_count: 99
  extends:
  - spectral:oas
  name: IPWhois.net API Rules
  rule_count: 58
  severity_counts:
    error: 56
    hint: 0
    info: 1
    warn: 1
  slug: ipwhois-net-rules
score:
  band: thin
  composite: 30.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.68
      facet: regulatory
      mean: 15.1
      score: 10.6
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 31.74
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 30.35
  coverage:
    artifact_dirs: 19
    catalog_earned: 60.8
    catalog_earned_first_party: 0.0
    catalog_gap: 54.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 17.0
    contract_governance: 22.0
    contract_quality: 67.5
    developer_ergonomics: 9.3
    discoverability: 69.6
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 30.4
  provenance:
    conformance: derived
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 10.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/ipwhois-net/ipwhois-net-2026-12-08T221236.png
security:
- kind: domain-security
  name: IPWhois.net Domain Security
  slug: ipwhois-net-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: ipwhois-net
tags:
- Company
- IP
- Geolocation
- ASN
- threat
website: https://ipwhois.net
---
