---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - rate-limits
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
- group: auth
  href: https://artifacts.apis.io/solaren/security/solaren-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/solaren-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.solarenspace.com/
- group: company
  title: ''
  type: Blog
  url: https://www.solarenspace.com/news-events/press-releases/
- group: company
  title: ''
  type: BlogRSS
  url: https://www.solarenspace.com/feed/
- group: operate
  title: ''
  type: Support
  url: https://www.solarenspace.com/contact-us
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.solarenspace.com/privacy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.solarenspace.com/terms-of-use
- group: agent
  href: https://artifacts.apis.io/solaren/llms/solaren-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/solaren-llms.txt
- group: commercial
  href: https://artifacts.apis.io/solaren/plans/solaren-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/solaren-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/solaren/rate-limits/solaren-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/solaren-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/solaren/terms/solaren-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/solaren-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/solaren/privacy/solaren-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/solaren-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/solaren/eligibility/solaren-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/solaren-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/solaren/data-license/solaren-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/solaren-data-license.yml
coverage:
  checked: '2026-08-28'
  detail: Solaren generates and sells electricity from orbiting space solar power plants under utility power purchase agreements, and its single public site is a WordPress marketing brochure with no developer section — every OpenAPI, GraphQL and /.well-known/ path probed returned the theme's HTTP 500 error page, and the only machine-readable endpoint on the domain is the default WordPress core REST API at /wp-json/ (wp/v2 and friends, no company namespace).
  evidence:
  - status: 200
    url: https://www.solarenspace.com/
  - status: 500
    url: https://www.solarenspace.com/openapi.json
  - status: 500
    url: https://www.solarenspace.com/graphql
  - status: 500
    url: https://www.solarenspace.com/.well-known/agent-card.json
  - status: 200
    url: https://www.solarenspace.com/wp-json/
  reason: not-a-software-company
  state: none
created: '2026-08-28'
description: 'Solaren is a combination energy and aerospace company headquartered in Manhattan Beach, California, founded in 2001 by a team of satellite engineers and space scientists. Solaren designs, develops, integrates, deploys and operates space solar power (SSP) plants: solar arrays on a patented lightweight solar power satellite in geosynchronous orbit convert sunlight to electricity, convert that electricity to radio-frequency power, and beam it to an earth receiving station that returns it to the grid as baseload power. The company''s business model is to own and operate its SSP plants and sell continuous, zero-emission electricity to utility and government customers; it signed the world''s first power purchase agreement for space solar electricity, with Pacific Gas & Electric. Solaren is a hardware and energy-generation company and publishes no public developer program, API, or machine-readable API contract.'
image: https://www.solarenspace.com/wp-content/themes/solaren/img/logo.png
layout: provider
modified: '2026-08-28'
name: Solaren
nav: Providers
network: true
overview: 'Solaren is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Energy, Electricity, Renewable Energy, and Space.


  Solaren''s developer surface includes engineering blog, support, and 12 more developer resources.'
plans:
- name: Solaren Plans Pricing
  plan_count: 0
  slug: solaren-plans-pricing
random_paper: 36
rate_limits:
- limit_count: 0
  name: Solaren Rate Limits
  slug: solaren-rate-limits
score:
  band: emerging
  composite: 12.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.9
      facet: regulatory
      mean: 13.2
      score: 7.2
      weight: 0.15
    base: 12.9
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 12.0
  coverage:
    artifact_dirs: 13
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 29.8
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 7.0
    discoverability: 55.4
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-states
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - north-america
  previous_composite: 12.0
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Energy & Utilities
    regime_id: energy_utilities
    score: 7.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/solaren/solaren-2026-09-02T160110.png
security:
- kind: domain-security
  name: Solaren Domain Security
  slug: solaren-domain-security
  summary_line: TLSv1.3
slug: solaren
tags:
- Company
- Energy
- Electricity
- Renewable Energy
- Space
- Aerospace
- Satellite
- Solar Power
- Utilities
website: https://www.solarenspace.com/
---
