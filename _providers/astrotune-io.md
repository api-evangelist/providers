---
access_model:
  confidence: low
  gated: none
  gated_source:
  - onboarding
  label: Open access
  onboarding: open
  pricing: unknown
  public: true
  source:
  - authentication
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
    cli: false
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
  score: 6.8
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: MCP tool list providing various astrology calculation tools.
  name: AstroTune MCP
  slug: astrotune-mcp
artifact_total: 6
common:
- group: agent
  href: https://artifacts.apis.io/astrotune-io/mcp/astrotune-io-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/astrotune-io-mcp.yml
- group: other
  href: https://artifacts.apis.io/astrotune-io/hosts/astrotune-io-hosts.yml
  title: ''
  type: Hosts
  url: hosts/astrotune-io-hosts.yml
- group: other
  href: https://artifacts.apis.io/astrotune-io/vendors/astrotune-io-vendors.yml
  title: ''
  type: Vendors
  url: vendors/astrotune-io-vendors.yml
- group: start
  title: ''
  type: Login
  url: https://astrotune.io/en/sign-in
- group: auth
  href: https://artifacts.apis.io/astrotune-io/security/astrotune-io-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/astrotune-io-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://astrotune.io/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://astrotune.io/en/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://astrotune.io/en/privacy
- group: operate
  title: ''
  type: Support
  url: https://astrotune.io/en/contact
- group: commercial
  href: https://artifacts.apis.io/astrotune-io/terms/astrotune-io-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/astrotune-io-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/astrotune-io/privacy/astrotune-io-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/astrotune-io-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/astrotune-io/eligibility/astrotune-io-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/astrotune-io-eligibility.yml
created: '2026-11-01'
description: AstroTune provides a web-based Vedic astrology platform that calculates natal charts using traditional Jyotish methods. Users input birth date, time, and location to receive detailed charts, including ayanamsa, house systems, and planetary positions. The service emphasizes transparency about data handling and offers tools for learning about zodiac signs, nakshatras, and planetary influences.
image: https://astrotune.io/assets/logo.svg
layout: provider
mcp_servers:
- description: Remote MCP server at astrotune.io.
  name: AstroTune MCP Server
  slug: astrotune-io-mcp-yml
modified: '2026-11-01'
name: AstroTune
nav: Providers
network: true
overview: 'AstroTune is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Astrology, Vedic, Natal Chart, Horoscope, and Web App.


  AstroTune''s developer surface includes support and 11 more developer resources.'
plans:
- name: AstroTune Plans Pricing
  plan_count: 0
  slug: astrotune-io-plans-pricing
random_paper: 18
rate_limits:
- limit_count: 0
  name: AstroTune Rate Limits
  slug: astrotune-io-rate-limits
score:
  band: emerging
  composite: 14.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.66
      facet: regulatory
      mean: 15.1
      score: 10.7
      weight: 0.15
    base: 15.43
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 14.77
  coverage:
    artifact_dirs: 24
    catalog_earned: 37.0
    catalog_earned_first_party: 0.0
    catalog_gap: 78.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 38.3
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 4.7
    discoverability: 68.3
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 14.8
  provenance:
    conformance: unknown
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 10.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/astrotune-io/astrotune-io-2026-12-08T193120.png
security:
- kind: authentication
  name: AstroTune Authentication
  slug: astrotune-io-authentication
  summary_line: 0 schemes
- kind: domain-security
  name: AstroTune Domain Security
  slug: astrotune-io-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: astrotune-io
tags:
- Astrology
- Vedic
- Natal Chart
- Horoscope
- Web App
website: https://astrotune.io/
---
