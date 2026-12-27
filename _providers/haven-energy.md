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
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: false
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: false
    delegated_identity: served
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
  score: 13.0
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 3
common:
- group: company
  title: ''
  type: Website
  url: https://havenenergy.com/
- group: company
  title: ''
  type: Blog
  url: https://havenenergy.com/blog
- group: operate
  title: ''
  type: Support
  url: https://resources.havenenergy.com/
- group: operate
  title: ''
  type: HelpCenter
  url: https://resources.havenenergy.com/
- group: start
  title: ''
  type: Login
  url: https://havenenergy.com/documents
- group: commercial
  title: ''
  type: TermsOfService
  url: https://havenenergy.com/terms-and-conditions
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://havenenergy.com/privacy-policy
- group: agent
  href: https://artifacts.apis.io/haven-energy/well-known/haven-energy-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/haven-energy-well-known.yml
- group: auth
  href: https://artifacts.apis.io/haven-energy/security/haven-energy-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/haven-energy-domain-security.yml
- group: commercial
  href: https://artifacts.apis.io/haven-energy/plans/haven-energy-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/haven-energy-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/haven-energy/rate-limits/haven-energy-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/haven-energy-rate-limits.yml
- group: agent
  href: https://artifacts.apis.io/haven-energy/llms/haven-energy-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/haven-energy-llms.txt
- group: commercial
  href: https://artifacts.apis.io/haven-energy/terms/haven-energy-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/haven-energy-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/haven-energy/privacy/haven-energy-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/haven-energy-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/haven-energy/eligibility/haven-energy-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/haven-energy-eligibility.yml
coverage:
  checked: '2026-08-22'
  detail: Haven Energy is a direct-to-consumer home battery and VPP operator whose entire product is a quote-to-install funnel plus utility program enrollment; contract discovery found no developer subdomain at all (api., developer., docs., portal. and app.havenenergy.com have no DNS record), every spec and well-known path 404s on the apex, and the only "partner" program on the site is a channel program for local electrical contractors, not an API integration program.
  evidence:
  - status: 404
    url: https://havenenergy.com/openapi.json
  - status: 404
    url: https://havenenergy.com/docs
  - status: 404
    url: https://havenenergy.com/.well-known/api-catalog
  - status: 404
    url: https://havenenergy.com/.well-known/agent-card.json
  - status: 200
    url: https://landing.havenenergy.com/partners
  reason: no-developer-program
  state: none
created: '2026-08-22'
description: Haven Energy is an Austin, Texas based residential clean-energy company that sells, finances, installs and operates home battery storage and solar systems, and then aggregates those systems into one of the largest virtual power plant (VPP) networks in the United States. Homeowners get an instant online quote, a fixed monthly payment over a ten-year term, end-to-end permitting and certified installation through Haven's Channel Partner network of local electricians, and ongoing remote monitoring. Haven then enrolls the installed batteries into utility and grid programs - California SGIP, PG&E, and Massachusetts ConnectedSolutions among them - so customers can monetize grid participation while utilities and community choice aggregators gain flexible local capacity. Founded in 2022 by Jeff Chapin, Philip Krim and Vinnie Campos, the company raised a $40M Series B in December 2025 led by Giant Ventures. Haven operates as a direct-to-consumer and utility-partner business; it publishes
  no public developer program, API, or machine-readable API contract.
layout: provider
modified: '2026-08-22'
name: Haven Energy
nav: Providers
network: true
overview: 'Haven Energy is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Energy, Energy Storage, Solar, Virtual Power Plant, and Distributed Energy Resources.


  Haven Energy''s developer surface includes engineering blog, support, and 13 more developer resources.'
plans:
- name: Haven Energy Plans Pricing
  plan_count: 0
  slug: haven-energy-plans-pricing
random_paper: 25
rate_limits:
- limit_count: 0
  name: Haven Energy Rate Limits
  slug: haven-energy-rate-limits
score:
  band: emerging
  composite: 14.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.09
      facet: regulatory
      mean: 13.2
      score: 13.8
      weight: 0.15
    base: 14.24
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 14.33
  coverage:
    artifact_dirs: 12
    catalog_earned: 25.0
    catalog_earned_first_party: 0.0
    catalog_gap: 90.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 38.3
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 7.0
    discoverability: 51.8
    operational_transparency: 0.0
  previous_composite: 14.3
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Energy & Utilities
    regime_id: energy_utilities
    score: 13.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/haven-energy/haven-energy-2026-09-02T145708.png
security:
- kind: domain-security
  name: Haven Energy Domain Security
  slug: haven-energy-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: haven-energy
tags:
- Energy
- Energy Storage
- Solar
- Virtual Power Plant
- Distributed Energy Resources
- Home Battery
- Clean Energy
- Utilities
- Climate Tech
- Company
website: https://havenenergy.com/
---
