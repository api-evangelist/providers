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
    well_known_catalog: true
  schema_version: '0.2'
  score: 5.3
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 3
common:
- group: agent
  href: https://artifacts.apis.io/vacatia/well-known/vacatia-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/vacatia-well-known.yml
- group: other
  href: https://artifacts.apis.io/vacatia/hosts/vacatia-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/vacatia-hosts.yml
- group: build
  href: https://artifacts.apis.io/vacatia/integrations/vacatia-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/vacatia-integration-edges.yml
- group: start
  title: ''
  type: Login
  url: https://vacatia.com/login
- group: auth
  href: https://artifacts.apis.io/vacatia/security/vacatia-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/vacatia-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://vacatia.com/
- group: company
  title: ''
  type: About
  url: https://vacatia.com/company/about-vacatia
- group: commercial
  title: ''
  type: TermsOfService
  url: https://vacatia.com/terms-of-use
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://vacatia.com/privacy-policy
- group: company
  title: ''
  type: Careers
  url: https://vacatia.com/careers
- group: company
  title: ''
  type: PartnerServices
  url: https://vacatiapartnerservices.com/
- group: company
  title: ''
  type: Twitter
  url: https://x.com/vacatia
- group: company
  title: ''
  type: Facebook
  url: https://www.facebook.com/vacatia
- group: company
  title: ''
  type: Instagram
  url: https://www.instagram.com/vacatia/
created: '2026-12-24'
description: Vacatia is a San Francisco Bay Area hospitality company, founded in 2013 and venture-backed, that is reinventing the timeshare experience across discovery, booking and stay. It runs a resort marketplace where families rent resort residences with the space of a home and the service of a hotel, a timeshare resale business for buying and selling Disney Vacation Club points, Royal Resorts and Westgate weeks, and Vacatia Partner Services for timeshare homeowner associations and resort operators. Its website links to no public developer API or developer portal.
image: https://vacatia.com/assets/1148/apple-touch-icon-152x152.png
layout: provider
modified: '2026-12-24'
name: Vacatia
nav: Providers
network: true
overview: Vacatia is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Travel, Hospitality, Vacation Rentals, and Timeshare.
plans:
- name: Vacatia Plans Pricing
  plan_count: 0
  slug: vacatia-plans-pricing
random_paper: 9
rate_limits:
- limit_count: 0
  name: Vacatia Rate Limits
  slug: vacatia-rate-limits
score:
  band: minimal
  composite: 10.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.83
      facet: regulatory
      mean: 15.1
      score: 9.6
      weight: 0.15
    base: 11.43
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 10.61
  coverage:
    artifact_dirs: 10
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 27.7
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 58.9
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 9.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Vacatia Domain Security
  slug: vacatia-domain-security
  summary_line: TLSv1.3 · DMARC
slug: vacatia
tags:
- Company
- Travel
- Hospitality
- Vacation Rentals
- Timeshare
- Resorts
- Marketplace
website: https://vacatia.com/
---
