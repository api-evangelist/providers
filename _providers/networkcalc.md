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
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: false
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: na
    dynamic_client_registration: false
    error_semantics: false
    event_surface_described: false
    idempotency: na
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
    rate_limit_signal: derived
    ratelimit_headers_declared: na
    reversibility_documented: na
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 19.3
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 0
  human_in_the_loop: 0
  name: NetworkCalc Agentic Access
  operation_count: 6
  slug: networkcalc-agentic-access
  summary_line: 6 operations
api_count: 1
apis:
- baseURL: https://networkcalc.com/api
  baseurl_source: declared
  description: Binary, decimal, and hexadecimal conversions.
  name: NetworkCalc Binary Converter API
  slug: networkcalc-binary-converter-api
- baseURL: https://networkcalc.com/api
  baseurl_source: declared
  description: DNS lookups and record queries.
  name: NetworkCalc DNS API
  slug: networkcalc-dns-api
- baseURL: https://networkcalc.com/api
  baseurl_source: declared
  description: Encoding and decoding helpers.
  name: NetworkCalc Encoder API
  slug: networkcalc-encoder-api
- baseURL: https://networkcalc.com/api
  baseurl_source: declared
  description: TLS/SSL certificate and security utilities.
  name: NetworkCalc Security API
  slug: networkcalc-security-api
- baseURL: https://networkcalc.com/api
  baseurl_source: declared
  description: IPv4 and IPv6 subnet calculations.
  name: NetworkCalc Subnet Calculator API
  slug: networkcalc-subnet-calculator-api
artifact_total: 16
collections:
- collection_type: open
  name: NetworkCalc Binary Converter API
  slug: open-networkcalc-binary-converter-api
- collection_type: open
  name: NetworkCalc Binary Converter DNS API
  slug: open-networkcalc-dns-api
- collection_type: open
  name: NetworkCalc Binary Converter Encoder API
  slug: open-networkcalc-encoder-api
- collection_type: open
  name: NetworkCalc Binary Converter Security API
  slug: open-networkcalc-security-api
- collection_type: open
  name: NetworkCalc Binary Converter Subnet Calculator API
  slug: open-networkcalc-subnet-calculator-api
common:
- group: commercial
  href: https://artifacts.apis.io/networkcalc/plans/networkcalc-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/networkcalc-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/networkcalc/rate-limits/networkcalc-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/networkcalc-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/networkcalc/finops/networkcalc-finops.yml
  title: ''
  type: FinOps
  url: finops/networkcalc-finops.yml
- group: company
  title: ''
  type: Blog
  url: https://networkcalc.com/articles/
- group: agent
  href: https://artifacts.apis.io/networkcalc/agentic-access/networkcalc-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/networkcalc-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/networkcalc/security/networkcalc-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/networkcalc-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://networkcalc.com/
- group: docs
  title: ''
  type: Documentation
  url: https://networkcalc.com/api/docs
created: '2025-02-09'
description: NetworkCalc provides a free RESTful API platform for monitoring and managing business networks and domains. Public APIs include a subnet calculator, DNS tools, security tools, encoder, and binary converter, with additional authenticated APIs for alerts, authorization, domains, reports, and subnets.
finops:
- has_sources: false
  method: generated
  name: NetworkCalc Finops
  primary_unit: request
  service_category: API
  slug: networkcalc-finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/networkcalc.png
layout: provider
modified: '2026-10-06'
name: NetworkCalc
nav: Providers
network: true
overview: 'NetworkCalc publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 5 APIs, including Binary Converter API, DNS API, Encoder API, and 2 more. Tagged areas include Networking, DNS, Security, Subnetting, and Domains.


  The NetworkCalc catalog on APIs.io includes 1 Spectral governance ruleset.


  NetworkCalc''s developer surface includes engineering blog, documentation, and 6 more developer resources.'
plans:
- name: NetworkCalc Plans Pricing
  plan_count: 3
  slug: networkcalc-plans-pricing
random_paper: 21
rate_limits:
- limit_count: 5
  name: NetworkCalc Rate Limits
  slug: networkcalc-rate-limits
rules:
- authorship: generated
  effective_rule_count: 85
  extends:
  - spectral:oas
  name: NetworkCalc API Rules
  rule_count: 44
  severity_counts:
    error: 42
    hint: 0
    info: 1
    warn: 1
  slug: networkcalc-rules
score:
  band: emerging
  composite: 23.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.77
      facet: regulatory
      mean: 15.1
      score: 3.3
      weight: 0.15
    base: 25.3
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 23.53
  coverage:
    artifact_dirs: 14
    catalog_earned: 47.5
    catalog_earned_first_party: 0.0
    catalog_gap: 67.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 6.4
    contract_governance: 13.6
    contract_quality: 47.3
    developer_ergonomics: 11.6
    discoverability: 73.2
    operational_transparency: 7.1
  previous_composite: 23.5
  provenance:
    agentic_access: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 5
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 3.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: this provider''s published contracts declare no write operations, and a read-only API cannot create-or-update. Excluded from the denominator, not zeroed.'
    reason: read_only
screenshot: https://apis.io/screenshots/networkcalc/networkcalc-2026-06-20T190215.png
security:
- kind: domain-security
  name: NetworkCalc Domain Security
  slug: networkcalc-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC
slug: networkcalc
tags:
- Networking
- DNS
- Security
- Subnetting
- Domains
- Calculator
website: https://networkcalc.com/
---
