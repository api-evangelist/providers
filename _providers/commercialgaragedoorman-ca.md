---
access_model:
  confidence: medium
  label: Paid
  onboarding: unknown
  pricing: paid
  public: false
  source:
  - plans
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
    auth_clarity: open
    cli: na
    consent_identity: signal
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: false
    event_surface_described: false
    idempotency: false
    markdown_negotiation: true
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
    well_known_catalog: true
  schema_version: '0.2'
  score: 17.3
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Remote Model Context Protocol server (Streamable HTTP, no sign-in) published by Commercial Garage Doorman at its own host. Its live tools/list (probed 2026-11-04, HTTP 200) returns four tools -- get_b
  name: Commercial Garage Doorman MCP Server
  slug: mcp-server
artifact_total: 7
common:
- group: commercial
  href: https://artifacts.apis.io/commercialgaragedoorman-ca/plans/commercialgaragedoorman-ca-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/commercialgaragedoorman-ca-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/commercialgaragedoorman-ca/conventions/commercialgaragedoorman-ca-conventions.yml
  title: ''
  type: Conventions
  url: conventions/commercialgaragedoorman-ca-conventions.yml
- group: auth
  href: https://artifacts.apis.io/commercialgaragedoorman-ca/authentication/commercialgaragedoorman-ca-authentication.yml
  title: ''
  type: Authentication
  url: authentication/commercialgaragedoorman-ca-authentication.yml
- group: agent
  href: https://artifacts.apis.io/commercialgaragedoorman-ca/llms/commercialgaragedoorman-ca-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/commercialgaragedoorman-ca-llms.txt
- group: agent
  href: https://artifacts.apis.io/commercialgaragedoorman-ca/well-known/commercialgaragedoorman-ca-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/commercialgaragedoorman-ca-well-known.yml
- group: other
  href: https://artifacts.apis.io/commercialgaragedoorman-ca/hosts/commercialgaragedoorman-ca-hosts.yml
  title: ''
  type: Hosts
  url: hosts/commercialgaragedoorman-ca-hosts.yml
- group: other
  href: https://artifacts.apis.io/commercialgaragedoorman-ca/vendors/commercialgaragedoorman-ca-vendors.yml
  title: ''
  type: Vendors
  url: vendors/commercialgaragedoorman-ca-vendors.yml
- group: auth
  href: https://artifacts.apis.io/commercialgaragedoorman-ca/security/commercialgaragedoorman-ca-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/commercialgaragedoorman-ca-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.commercialgaragedoorman.ca/
- group: docs
  title: ''
  type: Documentation
  url: https://www.commercialgaragedoorman.ca/guides/
- group: commercial
  title: ''
  type: Pricing
  url: https://www.commercialgaragedoorman.ca/pricing/
- group: operate
  title: ''
  type: Support
  url: https://www.commercialgaragedoorman.ca/contact/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.commercialgaragedoorman.ca/terms/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.commercialgaragedoorman.ca/privacy/
- group: company
  title: ''
  type: Twitter
  url: https://twitter.com/garagedoormanca
- group: commercial
  href: https://artifacts.apis.io/commercialgaragedoorman-ca/terms/commercialgaragedoorman-ca-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/commercialgaragedoorman-ca-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/commercialgaragedoorman-ca/privacy/commercialgaragedoorman-ca-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/commercialgaragedoorman-ca-privacy-policy.yml
created: '2026-11-04'
description: Commercial Garage Doorman is the commercial division of Garage Doorman, a garage door company based in Grimsby, Ontario, Canada. It repairs, installs and maintains commercial overhead doors and dock equipment -- rolling steel doors, sectional overhead doors, dock levellers and seals, high-cycle spring conversions, high-speed doors and rolling shutters, planned maintenance programs and a 24/7 emergency line -- for businesses from Hamilton to Niagara Region and across the Greater Toronto Area. It publishes its rate card online, an llms.txt index of its site, and a remote Model Context Protocol endpoint at https://www.commercialgaragedoorman.ca/mcp (the reason it surfaced in the MCP registry).
image: https://www.commercialgaragedoorman.ca/img/og-commercial-garage-doorman.png
json_schemas:
- name: Commercialgaragedoorman Ca Mcp Tools List
  property_count: 0
  slug: commercialgaragedoorman-ca-mcp-tools-list
layout: provider
mcp_servers:
- description: ''
  name: Commercial Garage Doorman MCP Server
  slug: mcp
modified: '2026-11-04'
name: Commercial Garage Doorman
nav: Providers
network: true
overview: 'Commercial Garage Doorman is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Garage Doors, Commercial Doors, Dock Equipment, and Facility Maintenance.


  Commercial Garage Doorman''s developer surface includes authentication, documentation, pricing, support, and 13 more developer resources.'
plans:
- name: Commercial Garage Doorman Plans Pricing
  plan_count: 4
  slug: commercialgaragedoorman-ca-plans-pricing
random_paper: 20
rate_limits:
- limit_count: 0
  name: Commercial Garage Doorman Rate Limits
  slug: commercialgaragedoorman-ca-rate-limits
score:
  band: thin
  composite: 26.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.15
      facet: regulatory
      mean: 15.1
      score: 14.1
      weight: 0.15
    base: 26.69
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 26.54
  coverage:
    artifact_dirs: 15
    catalog_earned: 54.4
    catalog_earned_first_party: 12.0
    catalog_gap: 60.6
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 59.6
    contract_governance: 0.0
    contract_quality: 8.6
    developer_ergonomics: 25.6
    discoverability: 75.0
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - canada
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 26.5
  provenance:
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 14.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: Commercial Garage Doorman Authentication
  slug: commercialgaragedoorman-ca-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: Commercial Garage Doorman Domain Security
  slug: commercialgaragedoorman-ca-domain-security
  summary_line: TLSv1.3 · DMARC
slug: commercialgaragedoorman-ca
tags:
- Company
- Garage Doors
- Commercial Doors
- Dock Equipment
- Facility Maintenance
- Ontario
- MCP
website: https://www.commercialgaragedoorman.ca/
---
