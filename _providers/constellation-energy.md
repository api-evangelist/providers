---
access_model:
  confidence: low
  gated: private
  gated_source:
  - x-api-posture
  label: Free
  onboarding: unknown
  pricing: free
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
    rate_limit_signal: derived
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 0.6
  scored_at: '2026-12-26'
api_count: 1
artifact_total: 5
collections:
- collection_type: open
  name: Constellation Energy API
  slug: open-constellation-energy
common:
- group: commercial
  href: https://artifacts.apis.io/constellation-energy/plans/constellation-energy-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/constellation-energy-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/constellation-energy/rate-limits/constellation-energy-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/constellation-energy-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/constellation-energy/finops/constellation-energy-finops.yml
  title: ''
  type: FinOps
  url: finops/constellation-energy-finops.yml
- group: auth
  href: https://artifacts.apis.io/constellation-energy/security/constellation-energy-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/constellation-energy-domain-security.yml
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/constellation-energy
- group: company
  title: ''
  type: Website
  url: https://www.constellationenergy.com
- group: other
  title: ''
  type: Customer Site
  url: https://www.constellation.com
- group: start
  title: ''
  type: My Constellation Portal
  url: https://my-account.constellationconnect.com
- group: other
  title: ''
  type: Energy Manager
  url: https://energymanager.constellation.com
- group: build
  title: ''
  type: Energy Management Tools
  url: https://www.constellation.com/why/energy-management-tools.html
- group: company
  title: ''
  type: Investor Relations
  url: https://investors.constellationenergy.com
- group: company
  title: ''
  type: Careers
  url: https://jobs.constellationenergy.com
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.constellationenergy.com/privacy.html
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.constellation.com/terms-of-use.html
- group: operate
  title: ''
  type: Support
  url: https://www.constellation.com/about-us/contact-us.html
created: '2026-03-21'
description: Constellation Energy Corporation is a Fortune 500 clean-energy producer and competitive retail electricity and natural gas supplier in the United States, generating power from a fleet of nuclear, hydro, wind, and solar facilities. Constellation does not publish a public developer portal; programmatic interactions are delivered to enterprise and large commercial customers through the Energy Manager platform (account-managed onboarding, no public API specifications) and consumer interactions are handled through the My Constellation account portal. EDI 867 (usage) and 810 (invoice) remain the most common machine-to-machine integration paths and are arranged on a contract-by-contract basis.
finops:
- has_sources: false
  method: generated
  name: Constellation Energy Finops
  primary_unit: ''
  service_category: API
  slug: constellation-energy-finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/constellation-energy.png
layout: provider
modified: '2026-04-29'
name: Constellation Energy
nav: Providers
network: true
overview: 'Constellation Energy publishes 1 API contract indexed on the [APIs.io](https://apis.io/) network. Tagged areas include Clean Energy, Electricity, Energy, Fortune 500, and Hydro.


  Constellation Energy''s developer surface includes support and 14 more developer resources.'
plans:
- name: Constellation Energy Plans Pricing
  plan_count: 1
  slug: constellation-energy-plans-pricing
random_paper: 22
rate_limits:
- limit_count: 2
  name: Constellation Energy Rate Limits
  slug: constellation-energy-rate-limits
score:
  band: minimal
  composite: 5.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.84
      facet: regulatory
      mean: 13.2
      score: 0.9
      weight: 0.15
    base: 7.24
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 5.4
  coverage:
    artifact_dirs: 9
    catalog_earned: 31.0
    catalog_earned_first_party: 0.0
    catalog_gap: 84.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 4.3
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 4.7
    discoverability: 48.2
    operational_transparency: 4.8
  previous_composite: 5.4
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Energy & Utilities
    regime_id: energy_utilities
    score: 0.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: this provider''s published contracts declare no write operations, and a read-only API cannot create-or-update. Excluded from the denominator, not zeroed.'
    reason: read_only
screenshot: https://apis.io/screenshots/constellation-energy/constellation-energy-2026-06-20T174911.png
security:
- kind: domain-security
  name: Constellation Energy Domain Security
  slug: constellation-energy-domain-security
  summary_line: TLSv1.3 · HSTS
slug: constellation-energy
tags:
- Clean Energy
- Electricity
- Energy
- Fortune 500
- Hydro
- Natural Gas
- Nuclear
- Solar
- Utility
- Wind
website: https://www.constellationenergy.com
---
