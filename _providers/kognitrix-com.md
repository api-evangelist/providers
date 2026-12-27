---
access_model:
  confidence: medium
  label: Freemium (free trial)
  onboarding: unknown
  pricing: freemium
  public: false
  source:
  - plans
  - rate-limits
  - security
  trial: true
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
    mcp_server: documented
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
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: true
    well_known_catalog: false
  schema_version: '0.2'
  score: 23.7
  scored_at: '2026-12-26'
api_count: 1
apis:
- baseURL: https://kognitrix.com/api/v1
  baseurl_source: declared
  description: The Credits API from Kognitrix AI — 1 operation(s) for credits.
  name: Kognitrix AI Credits API
  slug: kognitrix-com-credits-api
- baseURL: https://kognitrix.com/api/v1
  baseurl_source: declared
  description: The Generate API from Kognitrix AI — 8 operation(s) for generate.
  name: Kognitrix AI Generate API
  slug: kognitrix-com-generate-api
- baseURL: https://kognitrix.com/api/v1
  baseurl_source: declared
  description: The Services API from Kognitrix AI — 1 operation(s) for services.
  name: Kognitrix AI Services API
  slug: kognitrix-com-services-api
- baseURL: https://kognitrix.com/api/v1
  baseurl_source: declared
  description: The Usage API from Kognitrix AI — 1 operation(s) for usage.
  name: Kognitrix AI Usage API
  slug: kognitrix-com-usage-api
artifact_total: 8
common:
- group: other
  href: https://artifacts.apis.io/kognitrix-com/capabilities/kognitrix-com-capability-edges.yml
  title: Kognitrix AI Business Capability Map
  type: CapabilityMap
  url: capabilities/kognitrix-com-capability-edges.yml
- group: operate
  href: https://artifacts.apis.io/kognitrix-com/rate-limits/kognitrix-com-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/kognitrix-com-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/kognitrix-com/plans/kognitrix-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/kognitrix-com-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/kognitrix-com/data-model/kognitrix-com-data-model.yml
  title: ''
  type: DataModel
  url: data-model/kognitrix-com-data-model.yml
- group: design
  href: https://artifacts.apis.io/kognitrix-com/conformance/kognitrix-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/kognitrix-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/kognitrix-com/mcp/kognitrix-com-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/kognitrix-com-mcp.yml
- group: agent
  href: https://artifacts.apis.io/kognitrix-com/well-known/kognitrix-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/kognitrix-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/kognitrix-com/hosts/kognitrix-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/kognitrix-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/kognitrix-com/vendors/kognitrix-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/kognitrix-com-vendors.yml
- group: start
  title: ''
  type: Login
  url: https://kognitrix.com/login
- group: auth
  href: https://artifacts.apis.io/kognitrix-com/security/kognitrix-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/kognitrix-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://kognitrix.com/
- group: docs
  title: ''
  type: Documentation
  url: https://kognitrix.com/docs
- group: commercial
  title: ''
  type: Pricing
  url: https://kognitrix.com/pricing
- group: commercial
  title: ''
  type: TermsOfService
  url: https://kognitrix.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://kognitrix.com/privacy
created: '2026-11-13'
description: Kognitrix AI provides Intelligence-as-a-Service for humans and AI agents, offering eight powerful AI services accessible via a web dashboard, REST API, and MCP server. Users receive 20 free credits on signup and can pay per use, with transparent pricing plans. The platform emphasizes security with encrypted data at rest, row‑level security, TLS, HSTS, and compliance with GDPR and CCPA. Services include content generation, code assistance, document analysis, image creation, data extraction, translation, SEO optimization, and email writing.
image: https://kognitrix.com/og-image.png
layout: provider
mcp_servers:
- description: Remote MCP server at kognitrix.com requiring an API key.
  name: Kognitrix AI MCP Server
  slug: kognitrix-com-mcp-yml
modified: '2026-11-13'
name: Kognitrix AI
nav: Providers
network: true
overview: 'Kognitrix AI publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 4 APIs, including Credits API, Generate API, Services API, and 1 more. Tagged areas include Artificial Intelligence, Intelligence-as-a-Service, Machine Learning, Platform, and Software-as-a-Service.


  Kognitrix AI''s developer surface includes documentation, pricing, and 14 more developer resources.'
plans:
- name: Kognitrix AI Plans Pricing
  plan_count: 7
  slug: kognitrix-com-plans-pricing
random_paper: 35
rate_limits:
- limit_count: 3
  name: Kognitrix AI Rate Limits
  slug: kognitrix-com-rate-limits
score:
  band: developing
  composite: 39.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.44
      facet: regulatory
      mean: 15.1
      score: 12.2
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 40.76
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 39.62
  coverage:
    artifact_dirs: 14
    catalog_earned: 61.0
    catalog_earned_first_party: 24.0
    catalog_gap: 54.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 61.7
    contract_governance: 18.2
    contract_quality: 55.3
    developer_ergonomics: 9.3
    discoverability: 68.3
    operational_transparency: 28.6
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 39.6
  provenance:
    conformance: first-party
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 4
    mcp: first-party
  regulatory:
    applies: true
    jurisdictions:
    - jurisdiction: EU
      standard: gdpr
    - jurisdiction: US
      standard: ccpa
    jurisdictions_satisfied: 2
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 12.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/kognitrix-com/kognitrix-com-2026-12-08T223240.png
security:
- kind: domain-security
  name: Kognitrix AI Domain Security
  slug: kognitrix-com-domain-security
  summary_line: TLSv1.3 · DNSSEC
slug: kognitrix-com
tags:
- Artificial Intelligence
- Intelligence-as-a-Service
- Machine Learning
- Platform
- Software-as-a-Service
website: https://kognitrix.com/
---
