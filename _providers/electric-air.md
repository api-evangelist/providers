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
  band: human-only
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
    mcp_server: false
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
  score: 2.5
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 3
common:
- group: commercial
  href: https://artifacts.apis.io/electric-air/plans/electric-air-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/electric-air-plans-pricing.yml
- group: other
  href: https://artifacts.apis.io/electric-air/hosts/electric-air-hosts.yml
  title: ''
  type: Hosts
  url: hosts/electric-air-hosts.yml
- group: other
  href: https://artifacts.apis.io/electric-air/vendors/electric-air-vendors.yml
  title: ''
  type: Vendors
  url: vendors/electric-air-vendors.yml
- group: start
  title: ''
  type: Login
  url: https://api.electricair.io/auth/login
- group: docs
  title: ''
  type: Documentation
  url: https://docs.electricair.io/
- group: auth
  href: https://artifacts.apis.io/electric-air/security/electric-air-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/electric-air-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.electricair.io/
- group: company
  title: ''
  type: Blog
  url: https://www.electricair.io/resources
- group: company
  title: ''
  type: AboutUs
  url: https://www.electricair.io/about-us
- group: operate
  title: ''
  type: FAQ
  url: https://www.electricair.io/faq
- group: company
  title: ''
  type: Careers
  url: https://www.electricair.io/careers
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.electricair.io/legal
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.electricair.io/legal
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/90573720
coverage:
  checked: '2026-12-15'
  detail: Electric Air sells Redwood heat pumps and installs; its site and 78-URL sitemap name no API or developer docs, docs.electricair.io is an internal Outline team knowledge base, and api.electricair.io is the undocumented backend of its customer app (root is a bare branded page; /api/graphql and /api/mcp answer 401 to every request, control included), so no public contract exists.
  evidence:
  - status: 200
    url: https://www.electricair.io/
  - status: 200
    url: https://www.electricair.io/sitemap.xml
  - status: 404
    url: https://www.electricair.io/llms.txt
  - status: 200
    url: https://docs.electricair.io/
  - status: 200
    url: https://api.electricair.io/
  - status: 401
    url: https://api.electricair.io/api/graphql
  reason: no-developer-program
  state: none
created: '2026-12-15'
description: Electric Air, Inc. is a Y Combinator-backed, tech-enabled HVAC company in the San Francisco Bay Area (Redwood City) that designs and builds Redwood, a variable-speed ducted heat pump made to replace a gas furnace. It sells Redwood installed by its own crews as a licensed California C-20 HVAC contractor and direct to HVAC contractors, offers free online quotes, and is founded by engineers from Tesla, SpaceX and Blue Origin. It publishes no public developer API; its docs subdomain is an internal team knowledge base and its app host serves a customer login.
image: https://www.electricair.io/seo/og-default.jpg
layout: provider
modified: '2026-12-15'
name: Electric Air
nav: Providers
network: true
overview: 'Electric Air is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, HVAC, Heat Pumps, Climate Tech, and Home Electrification.


  Electric Air''s developer surface includes documentation, engineering blog, FAQ, and 11 more developer resources.'
plans:
- name: Electric Air Plans Pricing
  plan_count: 1
  slug: electric-air-plans-pricing
random_paper: 4
rate_limits:
- limit_count: 0
  name: Electric Air Rate Limits
  slug: electric-air-rate-limits
score:
  band: emerging
  composite: 15.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.69
      facet: regulatory
      mean: 13.2
      score: 8.6
      weight: 0.15
    base: 16.08
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 15.39
  coverage:
    artifact_dirs: 11
    catalog_earned: 35.0
    catalog_earned_first_party: 8.0
    catalog_gap: 80.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.6
  facets:
    access_clarity: 44.7
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 11.6
    discoverability: 48.2
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 14.8
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Energy & Utilities
    regime_id: energy_utilities
    score: 8.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Electric Air Domain Security
  slug: electric-air-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: electric-air
tags:
- Company
- HVAC
- Heat Pumps
- Climate Tech
- Home Electrification
- Clean Energy
- Y Combinator
website: https://www.electricair.io/
---
