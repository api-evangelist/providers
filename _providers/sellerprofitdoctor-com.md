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
    auth_clarity: served
    cli: na
    consent_identity: signal
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: false
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: hosted
    mcp_server: documented
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: na
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 26.6
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Provides profit check‑up data for online sellers via a public API (no authentication required).
  name: Seller Profit Doctor API
  slug: seller-profit-doctor-api
artifact_total: 5
common:
- group: commercial
  href: https://artifacts.apis.io/sellerprofitdoctor-com/plans/sellerprofitdoctor-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/sellerprofitdoctor-com-plans-pricing.yml
- group: auth
  title: ''
  type: Security
  url: https://sellerprofitdoctor.com/support#security
- group: agent
  href: https://artifacts.apis.io/sellerprofitdoctor-com/llms/sellerprofitdoctor-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/sellerprofitdoctor-com-llms.txt
- group: agent
  href: https://artifacts.apis.io/sellerprofitdoctor-com/mcp/sellerprofitdoctor-com-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/sellerprofitdoctor-com-mcp.yml
- group: auth
  href: https://artifacts.apis.io/sellerprofitdoctor-com/well-known/sellerprofitdoctor-com-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/sellerprofitdoctor-com-security.txt
- group: auth
  href: https://artifacts.apis.io/sellerprofitdoctor-com/well-known/sellerprofitdoctor-com-app-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/sellerprofitdoctor-com-app-security.txt
- group: agent
  href: https://artifacts.apis.io/sellerprofitdoctor-com/well-known/sellerprofitdoctor-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/sellerprofitdoctor-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/sellerprofitdoctor-com/hosts/sellerprofitdoctor-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/sellerprofitdoctor-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/sellerprofitdoctor-com/vendors/sellerprofitdoctor-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/sellerprofitdoctor-com-vendors.yml
- group: auth
  href: https://artifacts.apis.io/sellerprofitdoctor-com/security/sellerprofitdoctor-com-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/sellerprofitdoctor-com-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/sellerprofitdoctor-com/security/sellerprofitdoctor-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/sellerprofitdoctor-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://sellerprofitdoctor.com/
- group: company
  title: ''
  type: Blog
  url: https://sellerprofitdoctor.com/blog
- group: commercial
  title: ''
  type: Pricing
  url: https://sellerprofitdoctor.com/pricing
- group: commercial
  title: ''
  type: TermsOfService
  url: https://sellerprofitdoctor.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://sellerprofitdoctor.com/privacy
- group: operate
  title: ''
  type: Support
  url: https://sellerprofitdoctor.com/support
coverage:
  checked: '2026-11-24'
  detail: No OpenAPI, AsyncAPI, GraphQL, or other machine-readable spec found; /api returns 404.
  evidence:
  - status: 404
    url: https://sellerprofitdoctor.com/api
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-24'
description: Seller Profit Doctor provides free profit check‑ups for online sellers on Etsy, Shopify and Amazon. It shows where each dollar goes, highlights fees and losses, and suggests fixes, all without requiring a login or shop connection. Founded by Felix S. Pavel, the service aims to help independent e‑commerce merchants understand and improve their margins.
image: https://sellerprofitdoctor.com/og.png
layout: provider
mcp_servers:
- description: Remote MCP server at sellerprofitdoctor.com.
  name: Seller Profit Doctor MCP Server
  slug: sellerprofitdoctor-com-mcp-yml
modified: '2026-11-24'
name: Seller Profit Doctor
nav: Providers
network: true
overview: 'Seller Profit Doctor is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, E-Commerce, Profitability, Analytics, and Shopify.


  Seller Profit Doctor''s developer surface includes engineering blog, pricing, support, and 14 more developer resources.'
plans:
- name: Seller Profit Doctor Plans Pricing
  plan_count: 4
  slug: sellerprofitdoctor-com-plans-pricing
random_paper: 2
score:
  band: emerging
  composite: 22.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.84
      facet: regulatory
      mean: 15.1
      score: 27.4
      weight: 0.15
    base: 20.53
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 22.37
  coverage:
    artifact_dirs: 12
    catalog_earned: 44.0
    catalog_earned_first_party: 12.0
    catalog_gap: 71.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 51.1
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 7.0
    discoverability: 76.7
    operational_transparency: 9.5
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 22.4
  provenance:
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 27.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Seller Profit Doctor Domain Security
  slug: sellerprofitdoctor-com-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Seller Profit Doctor Vulnerability Disclosure
  slug: sellerprofitdoctor-com-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: sellerprofitdoctor-com
tags:
- Company
- E-Commerce
- Profitability
- Analytics
- Shopify
- Etsy
- Amazon
website: https://sellerprofitdoctor.com/
---
