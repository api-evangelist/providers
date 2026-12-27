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
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 0.0
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 2
common:
- group: commercial
  href: https://artifacts.apis.io/renovationroute-com/plans/renovationroute-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/renovationroute-com-plans-pricing.yml
- group: agent
  href: https://artifacts.apis.io/renovationroute-com/llms/renovationroute-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/renovationroute-com-llms.txt
- group: other
  href: https://artifacts.apis.io/renovationroute-com/hosts/renovationroute-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/renovationroute-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/renovationroute-com/vendors/renovationroute-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/renovationroute-com-vendors.yml
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://renovationroute.com/privacy
- group: auth
  href: https://artifacts.apis.io/renovationroute-com/security/renovationroute-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/renovationroute-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://renovationroute.com/
- group: commercial
  title: ''
  type: Pricing
  url: https://renovationroute.com/pricing
- group: commercial
  title: ''
  type: TermsOfService
  url: https://renovationroute.com/terms
- group: company
  title: ''
  type: Blog
  url: https://renovationroute.com/blog
- group: operate
  title: ''
  type: Support
  url: https://renovationroute.com/contact
coverage:
  detail: the company publishes no developer documentation host and no machine-readable contract on its own domain
  evidence:
  - status: 200
    url: https://renovationroute.com/
  reason: no-developer-program
  state: none
created: '2026-11-23'
description: RenovationRoute is a construction software platform that connects homeowners and contractors, offering AI-driven project estimation, transparent bidding, milestone payments held until approval, and federal contract intelligence tools such as SAM.gov bid analysis and compliance detection. The service provides automated quoting, in‑app messaging, project tracking, and tools to unlock homeowner contact details for contractors, aiming to streamline residential renovation projects across the United States.
image: https://renovationroute.com/_astro/default.C5iKbm7G_Z29AkNf.jpg
layout: provider
modified: '2026-11-23'
name: RenovationRoute
nav: Providers
network: true
overview: 'RenovationRoute is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Construction, Software, Artificial Intelligence, Renovation, and Marketplace.


  RenovationRoute''s developer surface includes pricing, engineering blog, support, and 8 more developer resources.'
plans:
- name: RenovationRoute Plans Pricing
  plan_count: 7
  slug: renovationroute-com-plans-pricing
random_paper: 16
score:
  band: emerging
  composite: 16.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.91
      facet: regulatory
      mean: 15.1
      score: 9.0
      weight: 0.15
    base: 17.16
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 16.25
  coverage:
    artifact_dirs: 11
    catalog_earned: 39.0
    catalog_earned_first_party: 12.0
    catalog_gap: 76.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 51.1
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 7.0
    discoverability: 55.4
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 16.2
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 9.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: RenovationRoute Domain Security
  slug: renovationroute-com-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: renovationroute-com
tags:
- Construction
- Software
- Artificial Intelligence
- Renovation
- Marketplace
website: https://renovationroute.com/
---
