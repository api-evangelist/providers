---
access_model:
  confidence: low
  label: Paid
  onboarding: unknown
  pricing: paid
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
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 7.5
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Read-only Model Context Protocol exposing property listings and market data.
  name: Evlek MCP
  slug: evlek-mcp
artifact_total: 5
common:
- group: commercial
  href: https://artifacts.apis.io/evlek-app/plans/evlek-app-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/evlek-app-plans-pricing.yml
- group: agent
  href: https://artifacts.apis.io/evlek-app/llms/evlek-app-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/evlek-app-llms.txt
- group: agent
  href: https://artifacts.apis.io/evlek-app/mcp/evlek-app-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/evlek-app-mcp.yml
- group: auth
  href: https://artifacts.apis.io/evlek-app/well-known/evlek-app-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/evlek-app-security.txt
- group: agent
  href: https://artifacts.apis.io/evlek-app/well-known/evlek-app-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/evlek-app-well-known.yml
- group: other
  href: https://artifacts.apis.io/evlek-app/hosts/evlek-app-hosts.yml
  title: ''
  type: Hosts
  url: hosts/evlek-app-hosts.yml
- group: other
  href: https://artifacts.apis.io/evlek-app/vendors/evlek-app-vendors.yml
  title: ''
  type: Vendors
  url: vendors/evlek-app-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://evlek.app/legal/terms
- group: auth
  title: ''
  type: Security
  url: https://evlek.app/legal/security
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://evlek.app/legal/privacy
- group: commercial
  title: ''
  type: Pricing
  url: https://evlek.app/pricing
- group: operate
  title: ''
  type: ChangeLog
  url: https://evlek.app/legal/changelog
- group: company
  title: ''
  type: Blog
  url: https://evlek.app/blog
- group: auth
  href: https://artifacts.apis.io/evlek-app/security/evlek-app-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/evlek-app-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/evlek-app/security/evlek-app-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/evlek-app-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://evlek.app/
created: '2026-11-07'
description: Evlek is a real estate portal for Northern Cyprus, offering listings for sale and rent of houses, apartments, and land across regions such as Girne, Lefkoşa, İskele, and Gazimağusa. The platform provides verified listings approved by Evlek, with detailed property information and images, serving both local and international buyers and renters.
image: https://evlek.app/og-image.png
layout: provider
mcp_servers:
- description: Remote MCP server at evlek.app.
  name: Evlek MCP Server
  slug: evlek-app-mcp-yml
modified: '2026-11-07'
name: Evlek
nav: Providers
network: true
overview: 'Evlek is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Real Estate, Property, Listings, Northern Cyprus, and Marketplace.


  Evlek''s developer surface includes pricing, changelog, engineering blog, and 13 more developer resources.'
plans:
- name: Evlek Plans Pricing
  plan_count: 2
  slug: evlek-app-plans-pricing
random_paper: 21
score:
  band: emerging
  composite: 21.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.02
      facet: regulatory
      mean: 15.1
      score: 21.9
      weight: 0.15
    base: 20.57
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 21.59
  coverage:
    artifact_dirs: 11
    catalog_earned: 45.0
    catalog_earned_first_party: 8.0
    catalog_gap: 70.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 42.6
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 2.3
    discoverability: 85.0
    operational_transparency: 23.8
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 21.6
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
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Evlek Domain Security
  slug: evlek-app-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Evlek Vulnerability Disclosure
  slug: evlek-app-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: evlek-app
tags:
- Real Estate
- Property
- Listings
- Northern Cyprus
- Marketplace
website: https://evlek.app/
---
