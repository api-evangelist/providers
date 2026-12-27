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
api_count: 0
artifact_total: 4
common:
- group: commercial
  href: https://artifacts.apis.io/bwx-technologies/plans/bwx-technologies-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/bwx-technologies-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/bwx-technologies/rate-limits/bwx-technologies-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/bwx-technologies-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/bwx-technologies/finops/bwx-technologies-finops.yml
  title: ''
  type: FinOps
  url: finops/bwx-technologies-finops.yml
- group: auth
  href: https://artifacts.apis.io/bwx-technologies/security/bwx-technologies-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/bwx-technologies-domain-security.yml
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/bwx-technologies
- group: company
  title: ''
  type: Website
  url: https://www.bwxt.com
- group: operate
  title: ''
  type: Contact
  url: https://www.bwxt.com/contact/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.bwxt.com/privacy-policy/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.bwxt.com/terms-of-use/
- group: company
  title: ''
  type: Investor Relations
  url: https://investors.bwxt.com
- group: company
  title: ''
  type: Careers
  url: https://www.bwxt.com/careers/
- group: company
  title: ''
  type: Newsroom
  url: https://www.bwxt.com/media/
- group: company
  title: ''
  type: Blog
  url: https://www.bwxt.com/feed/
- group: commercial
  href: https://artifacts.apis.io/bwx-technologies/terms/bwx-technologies-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/bwx-technologies-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/bwx-technologies/privacy/bwx-technologies-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/bwx-technologies-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/bwx-technologies/eligibility/bwx-technologies-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/bwx-technologies-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/bwx-technologies/data-license/bwx-technologies-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/bwx-technologies-data-license.yml
created: '2026-03-23'
description: BWX Technologies is a manufacturer of nuclear components and provider of nuclear services to the U.S. government and commercial customers worldwide. The company delivers innovative nuclear solutions across naval propulsion, small modular reactors, nuclear fuel, medical isotopes, and complex site operations.
finops:
- has_sources: false
  method: generated
  name: BWX Technologies Finops
  primary_unit: request
  service_category: API
  slug: bwx-technologies-finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/bwx-technologies.png
layout: provider
modified: '2026-07-25'
name: BWX Technologies
nav: Providers
network: true
overview: 'BWX Technologies is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Nuclear, Nuclear Components, Nuclear Services, Defense, and Energy.


  BWX Technologies'' developer surface includes engineering blog and 16 more developer resources.'
plans:
- name: BWX Technologies Plans Pricing
  plan_count: 3
  slug: bwx-technologies-plans-pricing
press:
- date: ''
  title: Form 10-K for BWX Technologies INC filed 02/23/2026
  url: https://investors.bwxt.com/static-files/1f0aba30-45d0-48cb-9c4e-d9e36be06584
- date: ''
  title: Executive Leadership and Board of Directors
  url: https://investors.bwxt.com/corporate-governance/executive-leadership-board-of-directors
- date: ''
  title: Purdue, BWXT Partner to Advance Research in Next-Gen ...
  url: https://www.executivegov.com/articles/purdue-bwxt-nuclear-smr-microreactors
- date: ''
  title: BWX Technologies, Inc. (BWXT) Drops Over 10% Amid ...
  url: https://finance.yahoo.com/news/bwx-technologies-inc-bwxt-drops-222300278.html
- date: ''
  title: BWXT Unveils Innovative Digital Center to Drive ...
  url: https://www.businesswire.com/news/home/20260204002672/en/BWXT-Unveils-Innovative-Digital-Center-to-Drive-Improvements
random_paper: 26
rate_limits:
- limit_count: 5
  name: BWX Technologies Rate Limits
  slug: bwx-technologies-rate-limits
score:
  band: emerging
  composite: 13.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.76
      facet: regulatory
      mean: 13.2
      score: 8.1
      weight: 0.15
    base: 14.33
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 13.57
  coverage:
    artifact_dirs: 14
    catalog_earned: 33.0
    catalog_earned_first_party: 0.0
    catalog_gap: 82.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 36.2
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 2.3
    discoverability: 57.1
    operational_transparency: 7.1
  previous_composite: 13.6
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Energy & Utilities
    regime_id: energy_utilities
    score: 8.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/bwx-technologies/bwx-technologies-2026-06-20T173824.png
security:
- kind: domain-security
  name: BWX Technologies Domain Security
  slug: bwx-technologies-domain-security
  summary_line: TLSv1.3 · DMARC
slug: bwx-technologies
tags:
- Nuclear
- Nuclear Components
- Nuclear Services
- Defense
- Energy
- Nuclear Medicine
- Manufacturing
- Company
website: https://www.bwxt.com
---
