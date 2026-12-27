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
api_count: 1
apis:
- description: Amply Power provides software solutions for heat‑pump contractors, enabling accurate load calculations and design experiences.
  name: Amply Power API
  slug: amply-power-api
artifact_total: 3
common:
- group: commercial
  href: https://artifacts.apis.io/amply-power/plans/amply-power-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/amply-power-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/amply-power/changelog/amply-power-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/amply-power-changelog.yml
- group: agent
  href: https://artifacts.apis.io/amply-power/llms/amply-power-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/amply-power-llms.txt
- group: auth
  href: https://artifacts.apis.io/amply-power/well-known/amply-power-help-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/amply-power-help-security.txt
- group: agent
  href: https://artifacts.apis.io/amply-power/well-known/amply-power-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/amply-power-well-known.yml
- group: other
  href: https://artifacts.apis.io/amply-power/hosts/amply-power-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/amply-power-hosts.yml
- group: other
  href: https://artifacts.apis.io/amply-power/vendors/amply-power-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/amply-power-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.amply.energy/terms
- group: start
  title: ''
  type: SignUp
  url: https://app.amply.energy/users/register_3J1i0
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.amply.energy/privacy?hsLang=en
- group: commercial
  title: ''
  type: Pricing
  url: https://www.amply.energy/pricing
- group: company
  title: ''
  type: Blog
  url: https://info.amply.energy/blog/tag/blog
- group: start
  title: ''
  type: GettingStarted
  url: https://help.amply.energy/en/collections/9594391-getting-started
- group: docs
  title: ''
  type: Documentation
  url: https://help.amply.energy/
- group: auth
  href: https://artifacts.apis.io/amply-power/security/amply-power-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/amply-power-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.amply.energy
created: '2026-07-17'
description: Amply Power provides software solutions for heat‑pump contractors, enabling accurate load calculations and design experiences that help homeowners visualize energy projects. Their platform streamlines quoting, sizing, and installation planning, aiming to improve efficiency and customer satisfaction in the residential heating market.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/amply-power.png
layout: provider
modified: '2026-07-18'
name: Amply Power
nav: Providers
network: true
overview: 'Amply Power is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Energy, Heat Pump, Software, and Residential.


  Amply Power''s developer surface includes changelog, signup flow, pricing, engineering blog, getting-started guide, documentation, and 10 more developer resources.'
plans:
- name: Amply Power Plans Pricing
  plan_count: 2
  slug: amply-power-plans-pricing
random_paper: 29
score:
  band: emerging
  composite: 26.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.22
      facet: regulatory
      mean: 13.2
      score: 14.7
      weight: 0.15
    base: 25.89
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 26.12
  coverage:
    artifact_dirs: 12
    catalog_earned: 40.0
    catalog_earned_first_party: 8.0
    catalog_gap: 75.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 25.1
  facets:
    access_clarity: 53.2
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 23.3
    discoverability: 75.0
    operational_transparency: 23.8
  previous_composite: 1.0
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Energy & Utilities
    regime_id: energy_utilities
    score: 14.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: rising
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Amply Power Domain Security
  slug: amply-power-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
slug: amply-power
tags:
- Company
- Energy
- Heat Pump
- Software
- Residential
website: https://www.amply.energy
---
