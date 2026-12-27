---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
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
  score: 5.8
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 5
common:
- group: commercial
  href: https://artifacts.apis.io/shekel-mobility/plans/shekel-mobility-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/shekel-mobility-plans-pricing.yml
- group: agent
  href: https://artifacts.apis.io/shekel-mobility/mcp/shekel-mobility-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/shekel-mobility-mcp.yml
- group: other
  href: https://artifacts.apis.io/shekel-mobility/hosts/shekel-mobility-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/shekel-mobility-hosts.yml
- group: other
  href: https://artifacts.apis.io/shekel-mobility/vendors/shekel-mobility-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/shekel-mobility-vendors.yml
- group: auth
  href: https://artifacts.apis.io/shekel-mobility/security/shekel-mobility-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/shekel-mobility-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/shekel-mobility/security/shekel-mobility-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/shekel-mobility-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.shekelmobility.com/
- group: company
  title: ''
  type: Blog
  url: https://www.shekelmobility.com/ng/blog
- group: operate
  title: ''
  type: Support
  url: https://www.shekelmobility.com/ng/contact-us
- group: operate
  title: ''
  type: FAQ
  url: https://www.shekelmobility.com/ng/faqs
- group: company
  title: ''
  type: About
  url: https://www.shekelmobility.com/ng/about-us
- group: auth
  title: ''
  type: Security
  url: https://www.shekelmobility.com/ng/security
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.shekelmobility.com/ng/privacy-policy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.shekelmobility.com/ng/terms-of-use
- group: start
  title: ''
  type: SignUp
  url: https://app.shekelmobility.com/register
- group: start
  title: ''
  type: Login
  url: https://app.shekelmobility.com/login
- group: other
  title: ''
  type: X
  url: https://twitter.com/ShekelMobility
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/shekel-corporation/
created: '2026-12-23'
description: 'Shekel Mobility is a Y Combinator-backed cross-border infrastructure company for the African auto trade. Its platform lets car dealers in Nigeria and Kenya find, fund and ship vehicles from global suppliers in one place: a global market for bidding on or buying cars from suppliers worldwide, credit for local, import and clearing purchases, shipping, clearing and delivery tracking, a local dealer marketplace, dealership management for inventory, sales and invoicing, and an AI dealer-intelligence tool for pricing, market value and demand. Suppliers can sell into Africa through its verified dealer network, with financing, FX and settlement handled by Shekel.'
image: https://shekelmobility.com/assets/share/shekel-mobility.jpg
layout: provider
mcp_servers:
- description: Local (stdio) MCP server published on PyPI as `shekel-mcp` (summary "MCP server for Shekel Mobility vehicle estimation APIs"). It exposes three tools for vehicle price estimation, social-media caption
  name: Shekel Mobility MCP Server
  slug: shekel-mobility-mcp-server
modified: '2026-12-23'
name: Shekel Mobility
nav: Providers
network: true
overview: 'Shekel Mobility is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Automotive, Fintech, Financing, and Marketplace.


  Shekel Mobility''s developer surface includes engineering blog, support, FAQ, signup flow, and 14 more developer resources.'
plans:
- name: Shekel Mobility Plans Pricing
  plan_count: 1
  slug: shekel-mobility-plans-pricing
random_paper: 34
rate_limits:
- limit_count: 0
  name: Shekel Mobility Rate Limits
  slug: shekel-mobility-rate-limits
score:
  band: emerging
  composite: 17.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.02
      facet: regulatory
      mean: 15.1
      score: 21.9
      weight: 0.15
    base: 16.41
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 17.43
  coverage:
    artifact_dirs: 11
    catalog_earned: 35.0
    catalog_earned_first_party: 8.0
    catalog_gap: 80.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 44.7
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 7.0
    discoverability: 48.3
    operational_transparency: 9.5
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  provenance:
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 21.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Shekel Mobility Domain Security
  slug: shekel-mobility-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
- kind: vulnerability-disclosure
  name: Shekel Mobility Vulnerability Disclosure
  slug: shekel-mobility-vulnerability-disclosure
  summary_line: no policy recorded
slug: shekel-mobility
tags:
- Company
- Automotive
- Fintech
- Financing
- Marketplace
- Logistics
- Africa
- Dealers
website: https://www.shekelmobility.com/
---
