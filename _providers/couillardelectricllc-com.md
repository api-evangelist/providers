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
  score: 7.2
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Agent-facing tool server ("vera-mcp-server" v1.0.0) published by Couillard Electric LLC and listed in the MCP registry as com.couillardelectricllc.voice/vera - "estimates, scheduling, and code lookups
  name: Couillard Electric Vera MCP Server
  slug: vera-mcp-server
artifact_total: 5
common:
- group: agent
  href: https://artifacts.apis.io/couillardelectricllc-com/llms/couillardelectricllc-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/couillardelectricllc-com-llms.txt
- group: agent
  href: https://artifacts.apis.io/couillardelectricllc-com/mcp/couillardelectricllc-com-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/couillardelectricllc-com-mcp.yml
- group: agent
  href: https://artifacts.apis.io/couillardelectricllc-com/well-known/couillardelectricllc-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/couillardelectricllc-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/couillardelectricllc-com/hosts/couillardelectricllc-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/couillardelectricllc-com-hosts.yml
- group: auth
  href: https://artifacts.apis.io/couillardelectricllc-com/security/couillardelectricllc-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/couillardelectricllc-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://couillardelectricllc.com/
- group: company
  title: ''
  type: Blog
  url: https://couillardelectricllc.com/blog
- group: operate
  title: ''
  type: Support
  url: https://couillardelectricllc.com/contact
- group: operate
  title: ''
  type: FAQ
  url: https://couillardelectricllc.com/faq
- group: start
  title: ''
  type: Login
  url: https://app.couillardelectricllc.com/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://couillardelectricllc.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://couillardelectricllc.com/privacy
- group: company
  title: ''
  type: Instagram
  url: https://www.instagram.com/couillardelectricllc/
- group: commercial
  href: https://artifacts.apis.io/couillardelectricllc-com/terms/couillardelectricllc-com-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/couillardelectricllc-com-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/couillardelectricllc-com/privacy/couillardelectricllc-com-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/couillardelectricllc-com-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/couillardelectricllc-com/eligibility/couillardelectricllc-com-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/couillardelectricllc-com-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/couillardelectricllc-com/data-license/couillardelectricllc-com-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/couillardelectricllc-com-data-license.yml
created: '2026-11-04'
description: Couillard Electric LLC is a family-owned, licensed and insured electrical contractor based in Random Lake, Wisconsin, serving homes and businesses across ten Southeast Wisconsin counties (including Sheboygan, Ozaukee, Washington, Milwaukee and Waukesha). Services include panel upgrades, EV charger installation, generators, lighting, rewiring, home electrical inspections and troubleshooting. It runs internal business applications (an operations dashboard at app.couillardelectricllc.com) and was surfaced via the MCP registry; no public developer API is documented on its website.
image: https://couillardelectricllc.com/og-image.png
layout: provider
mcp_servers:
- description: Licensed electrical contractor serving ten SE Wisconsin counties. Request a free on-site estimate or a callback.
  name: Couillard Electric Vera MCP Server
  slug: couillard-electric
modified: '2026-11-04'
name: Couillard Electric LLC
nav: Providers
network: true
overview: 'Couillard Electric LLC is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Electrical Contractor, Electricians, Home Services, and Residential Services.


  Couillard Electric LLC''s developer surface includes engineering blog, support, FAQ, and 14 more developer resources.'
plans:
- name: Couillard Electric LLC Plans Pricing
  plan_count: 0
  slug: couillardelectricllc-com-plans-pricing
random_paper: 1
rate_limits:
- limit_count: 0
  name: Couillard Electric LLC Rate Limits
  slug: couillardelectricllc-com-rate-limits
score:
  band: emerging
  composite: 17.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.99
      facet: regulatory
      mean: 15.1
      score: 8.5
      weight: 0.15
    base: 18.84
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 17.85
  coverage:
    artifact_dirs: 17
    catalog_earned: 37.0
    catalog_earned_first_party: 0.0
    catalog_gap: 78.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 40.4
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 16.3
    discoverability: 75.0
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-states
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - north-america
  previous_composite: 17.9
  provenance:
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 8.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Couillard Electric LLC Domain Security
  slug: couillardelectricllc-com-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: couillardelectricllc-com
tags:
- Company
- Electrical Contractor
- Electricians
- Home Services
- Residential Services
- Wisconsin
- EV Chargers
- Generators
website: https://couillardelectricllc.com/
---
