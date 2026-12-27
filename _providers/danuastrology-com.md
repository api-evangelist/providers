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
    agentic_commerce: platform
    auth_clarity: served
    cli: na
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: false
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: listed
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
    unattended_agent_grants: served
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 26.7
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 3
common:
- group: commercial
  href: https://artifacts.apis.io/danuastrology-com/plans/danuastrology-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/danuastrology-com-plans-pricing.yml
- group: agent
  href: https://artifacts.apis.io/danuastrology-com/llms/danuastrology-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/danuastrology-com-llms.txt
- group: agent
  href: https://artifacts.apis.io/danuastrology-com/mcp/danuastrology-com-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/danuastrology-com-mcp.yml
- group: agent
  href: https://artifacts.apis.io/danuastrology-com/well-known/danuastrology-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/danuastrology-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/danuastrology-com/hosts/danuastrology-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/danuastrology-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/danuastrology-com/vendors/danuastrology-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/danuastrology-com-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://danuastrology.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://danuastrology.com/privacy
- group: commercial
  title: ''
  type: Pricing
  url: https://danuastrology.com/pricing
- group: start
  title: ''
  type: Login
  url: https://danuastrology.com/sign-in
- group: auth
  href: https://artifacts.apis.io/danuastrology-com/security/danuastrology-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/danuastrology-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://danuastrology.com/
coverage:
  checked: '2026-11-05'
  detail: Provider's website renders only a JavaScript shell with no machine-readable docs.
  evidence:
  - status: 200
    url: https://danuastrology.com/
  reason: js-rendered-docs
  state: unreadable
created: '2026-11-04'
description: Danu provides a modern astrology platform that calculates full birth charts using the Swiss Ephemeris, tracks planetary transits, and explains the astrological placements behind each reading. The service offers free access to core features and aims to make accurate, personalized astrology accessible to anyone interested in understanding their sky.
image: https://danuastrology.com/opengraph-image?ad10662b20e1d849
layout: provider
mcp_servers:
- description: Remote MCP server at danuastrology.com.
  name: Danu MCP Server
  slug: danuastrology-com-mcp-yml
modified: '2026-11-04'
name: Danu
nav: Providers
network: true
overview: 'Danu is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Astrology, Birth Chart, and Planetary Transits.


  Danu''s developer surface includes pricing and 11 more developer resources.'
plans:
- name: Danu Plans Pricing
  plan_count: 5
  slug: danuastrology-com-plans-pricing
random_paper: 24
score:
  band: emerging
  composite: 17.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.34
      facet: regulatory
      mean: 15.1
      score: 17.4
      weight: 0.15
    base: 17.34
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 17.69
  coverage:
    artifact_dirs: 9
    catalog_earned: 34.0
    catalog_earned_first_party: 12.0
    catalog_gap: 81.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 61.7
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 50.0
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 17.7
  provenance:
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 17.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Danu Domain Security
  slug: danuastrology-com-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: danuastrology-com
tags:
- Astrology
- Birth Chart
- Planetary Transits
website: https://danuastrology.com/
---
