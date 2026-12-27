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
api_count: 3
apis:
- description: The AACER API enables real-time bankruptcy case information to be electronically transmitted system-to-system, integrating with the industry's largest servicing applications and proprietary systems. S
  name: Epiq AACER Bankruptcy API
  slug: epiq-aacer-bankruptcy-api
- description: Epiq Discover provides an open API and third-party integration support for eDiscovery workflows, enabling seamless adoption within client tech stacks. Supports preserving, processing, analyzing, revie
  name: Epiq eDiscovery API
  slug: epiq-ediscovery-api
- description: EpiqPay is Epiq's proprietary platform facilitating digital settlement payments. Provides APIs for disbursing class action and settlement funds to claimants via diverse payment networks including PayP
  name: EpiqPay Payment API
  slug: epiqpay-payment-api
artifact_total: 8
common:
- group: company
  title: ''
  type: Blog
  url: https://www.epiqglobal.com/en-us/about-us/newsroom
- group: auth
  href: https://artifacts.apis.io/epiq/security/epiq-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/epiq-domain-security.yml
- group: start
  title: ''
  type: Portal
  url: https://access.epiqglobal.com/
- group: company
  title: ''
  type: Website
  url: https://www.epiqglobal.com/
- group: commercial
  title: ''
  type: ServiceLevelAgreement
  url: https://www.epiqglobal.com/en-us/service-level-agreement
- group: operate
  title: ''
  type: Contact
  url: https://www.epiqglobal.com/en-us/contact-us
- group: commercial
  title: ''
  type: Plans
  url: https://raw.githubusercontent.com/api-evangelist/epiq/refs/heads/main/plans/epiq-plans-pricing.yml
- group: operate
  title: ''
  type: RateLimits
  url: https://raw.githubusercontent.com/api-evangelist/epiq/refs/heads/main/rate-limits/epiq-rate-limits.yml
- group: commercial
  title: ''
  type: FinOps
  url: https://raw.githubusercontent.com/api-evangelist/epiq/refs/heads/main/finops/epiq-finops.yml
- group: company
  title: ''
  type: Investors
  url: https://www.epiqglobal.com/en-us/technologies/class-action-and-mass-tort-technologies/epiqfiling
created: '2026-06-13'
description: Epiq is a global legal operations and technology company providing REST APIs for case management, eDiscovery, settlement administration, bankruptcy services, and class action claims processing. Their API suite includes AACER for real-time bankruptcy case data retrieval and monitoring, EpiqFiling for securities claims management, and EpiqPay for settlement payment disbursement.
finops:
- has_sources: false
  method: generated
  name: Epiq Finops
  primary_unit: ''
  service_category: ''
  slug: epiq-finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/epiq.png
jsonld:
- class_count: 6
  name: Epiq Context
  property_count: 38
  slug: epiq-context
layout: provider
modified: '2026-10-06'
name: Epiq
nav: Providers
network: true
overview: 'Epiq is listed with 3 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Legal, eDiscovery, Bankruptcy, Class Action, and Settlement Administration.


  The Epiq catalog on APIs.io includes 1 JSON-LD context.


  Epiq''s developer surface includes engineering blog, developer portal, and 8 more developer resources.'
plans:
- name: Epiq Plans Pricing
  plan_count: 3
  slug: epiq-plans-pricing
random_paper: 31
rate_limits:
- limit_count: 0
  name: Epiq Rate Limits
  slug: epiq-rate-limits
score:
  band: emerging
  composite: 16.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.41
      facet: regulatory
      mean: 15.1
      score: 5.7
      weight: 0.15
    base: 17.6
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 16.19
  coverage:
    artifact_dirs: 10
    catalog_earned: 54.0
    catalog_earned_first_party: 0.0
    catalog_gap: 61.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 6.4
    contract_governance: 0.0
    contract_quality: 17.5
    developer_ergonomics: 20.9
    discoverability: 71.4
    operational_transparency: 4.8
  previous_composite: 16.2
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 5.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/epiq/epiq-2026-06-20T180757.png
security:
- kind: domain-security
  name: Epiq Domain Security
  slug: epiq-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: epiq
tags:
- Legal
- eDiscovery
- Bankruptcy
- Class Action
- Settlement Administration
- Legal Tech
- Case Management
- Document Review
website: https://www.epiqglobal.com/
---
