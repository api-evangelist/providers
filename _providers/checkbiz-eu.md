---
access_model:
  confidence: high
  gated: none
  gated_source:
  - onboarding
  label: Free · Self-serve signup
  onboarding: self-serve
  pricing: free
  public: false
  source:
  - plans
  - authentication
  - rate-limits
  - security
  trial: false
  try_now: true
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
    protected_resource_metadata: false
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 9.6
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: 'Merchant Check answers whether the shop on a domain is a real, active company in a European business register and whether the domain belongs to that company, returning verified, partial, not_found or '
  name: CheckBiz Merchant Check API
  slug: merchant-check-api
artifact_total: 7
common:
- group: operate
  href: https://artifacts.apis.io/checkbiz-eu/rate-limits/checkbiz-eu-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/checkbiz-eu-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/checkbiz-eu/plans/checkbiz-eu-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/checkbiz-eu-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/checkbiz-eu/conventions/checkbiz-eu-conventions.yml
  title: ''
  type: Conventions
  url: conventions/checkbiz-eu-conventions.yml
- group: auth
  href: https://artifacts.apis.io/checkbiz-eu/authentication/checkbiz-eu-authentication.yml
  title: ''
  type: Authentication
  url: authentication/checkbiz-eu-authentication.yml
- group: agent
  href: https://artifacts.apis.io/checkbiz-eu/llms/checkbiz-eu-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/checkbiz-eu-llms.txt
- group: agent
  href: https://artifacts.apis.io/checkbiz-eu/mcp/checkbiz-eu-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/checkbiz-eu-mcp.yml
- group: other
  href: https://artifacts.apis.io/checkbiz-eu/hosts/checkbiz-eu-hosts.yml
  title: ''
  type: Hosts
  url: hosts/checkbiz-eu-hosts.yml
- group: company
  title: ''
  type: Website
  url: https://checkbiz.eu/
- group: auth
  href: https://artifacts.apis.io/checkbiz-eu/security/checkbiz-eu-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/checkbiz-eu-domain-security.yml
- group: docs
  title: ''
  type: Documentation
  url: https://checkbiz.eu/how-it-works/
- group: commercial
  title: ''
  type: Pricing
  url: https://checkbiz.eu/pricing/
- group: company
  title: ''
  type: Blog
  url: https://checkbiz.eu/blog/
- group: operate
  title: ''
  type: Support
  url: https://checkbiz.eu/contact/
- group: company
  title: ''
  type: About
  url: https://checkbiz.eu/about/
- group: start
  title: ''
  type: Portal
  url: https://platform.checkbiz.eu/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://checkbiz.eu/terms/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://checkbiz.eu/privacy/
- group: commercial
  href: https://artifacts.apis.io/checkbiz-eu/terms/checkbiz-eu-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/checkbiz-eu-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/checkbiz-eu/privacy/checkbiz-eu-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/checkbiz-eu-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/checkbiz-eu/eligibility/checkbiz-eu-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/checkbiz-eu-eligibility.yml
created: '2026-11-03'
description: CheckBiz.eu is a European company-verification and brand-protection service operated by AddonNordic ApS (Denmark, CVR 46495985). Brand Watch scans for copycat websites of an online store and files takedown requests with registrars, hosts and payment providers (from EUR 39/month); the company check returns a report on any European company from official national business registers, EU VIES, GLEIF and public sanctions lists (EUR 1.99). Merchant Check lets AI shopping agents verify, via a REST API (api.checkbiz.eu/v1/merchant-check) or a remote MCP server with a check_merchant tool, that a shop's domain belongs to a registered, active EU company.
image: https://checkbiz.eu/wp-content/themes/checkbiz/assets/brand/checkbiz-logo-192.png
json_schemas:
- name: check_merchant input
  property_count: 4
  slug: checkbiz-eu-check-merchant-input
layout: provider
mcp_servers:
- description: Official remote MCP server for CheckBiz.eu Merchant Check (AddonNordic ApS). Exposes one tool, check_merchant, that verifies whether the shop on a domain is a real, active company in a European busine
  name: CheckBiz Merchant Check MCP Server
  slug: checkbiz-merchant-check-mcp-server
modified: '2026-11-03'
name: CheckBiz.eu
nav: Providers
network: true
overview: 'CheckBiz.eu is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Company Verification, Business Registers, VAT, and Brand Protection.


  CheckBiz.eu''s developer surface includes authentication, documentation, pricing, engineering blog, support, developer portal, and 14 more developer resources.'
plans:
- name: CheckBiz.eu Plans Pricing
  plan_count: 2
  slug: checkbiz-eu-plans-pricing
random_paper: 18
rate_limits:
- limit_count: 1
  name: CheckBiz.eu Rate Limits
  slug: checkbiz-eu-rate-limits
score:
  band: thin
  composite: 28.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.18
      facet: regulatory
      mean: 15.1
      score: 16.3
      weight: 0.15
    base: 28.05
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 28.23
  coverage:
    artifact_dirs: 20
    catalog_earned: 53.0
    catalog_earned_first_party: 16.0
    catalog_gap: 62.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 53.2
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 37.2
    discoverability: 75.0
    operational_transparency: 19.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - europe
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 28.2
  provenance:
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 16.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/checkbiz-eu/checkbiz-eu-2026-12-08T195856.png
security:
- kind: authentication
  name: CheckBiz.eu Authentication
  slug: checkbiz-eu-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: CheckBiz.eu Domain Security
  slug: checkbiz-eu-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
slug: checkbiz-eu
tags:
- Company
- Company Verification
- Business Registers
- VAT
- Brand Protection
- Fraud Prevention
- E-Commerce
- AI Agents
- MCP
- Europe
website: https://checkbiz.eu/
---
