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
api_count: 5
apis:
- description: 'Comprehensive list of DLA business applications used to work with the agency, including supply, contracting, distribution, disposition, fuel, and energy systems. The catalog provides links, contacts, '
  name: DLA Applications Catalog
  slug: defense-logistics-agency-applications
- description: 'Web-based application used by the Defense Logistics Agency to post requests for quote, solicitations, awards, and modifications for contracted supplies. Suppliers register for accounts and respond to '
  name: DLA Internet Bid Board System (DIBBS)
  slug: defense-logistics-agency-dibbs
- description: Online presence and storefronts for DLA Disposition Services that handle the reuse, transfer, donation, sale, and disposal of excess Department of Defense property, including the GovPlanet sales partn
  name: DLA Disposition Services
  slug: defense-logistics-agency-disposition-services
- description: 'DoD procurement marketplace operated by DLA where authorized buyers from federal, state, local, tribal, and authorized contractor communities purchase commercial off-the-shelf goods. FedMall provides '
  name: FedMall
  slug: defense-logistics-agency-fedmall
- description: DLA business unit that supplies fuel and aerospace energy products to the U.S. military and federal customers. Public-facing surfaces include the Energy customer portal and contracting bulletins.
  name: DLA Energy
  slug: defense-logistics-agency-energy
artifact_total: 9
common:
- group: commercial
  href: https://artifacts.apis.io/defense-logistics-agency/plans/defense-logistics-agency-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/defense-logistics-agency-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/defense-logistics-agency/rate-limits/defense-logistics-agency-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/defense-logistics-agency-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/defense-logistics-agency/finops/defense-logistics-agency-finops.yml
  title: ''
  type: FinOps
  url: finops/defense-logistics-agency-finops.yml
- group: auth
  href: https://artifacts.apis.io/defense-logistics-agency/security/defense-logistics-agency-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/defense-logistics-agency-domain-security.yml
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/defense-logistics-agency
- group: company
  title: ''
  type: Website
  url: https://www.dla.mil
- group: docs
  title: ''
  type: Documentation
  url: https://www.dla.mil/Working-With-DLA/Applications
- group: company
  title: ''
  type: News
  url: https://www.dla.mil/News
- group: operate
  title: ''
  type: ContactUs
  url: https://www.dla.mil/Contact
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.dla.mil/Site-Notices/Privacy-and-Security
- group: other
  title: ''
  type: FOIA
  url: https://www.dla.mil/Info/FOIA
created: '2024-12-03'
description: The Defense Logistics Agency (DLA) is the U.S. Department of Defense combat support agency that manages a global supply chain spanning roughly five million items in nine supply chains plus storage, distribution, fuel, construction, and disposition missions. DLA operates an extensive catalog of business applications used by suppliers, the military services, and federal partners. Most DLA applications require account registration and operate behind authentication; public-facing surfaces include the DLA Internet Bid Board System (DIBBS), the DLA Disposition Services storefront, the FedMall procurement marketplace, and federated logistics search tools.
finops:
- has_sources: false
  method: generated
  name: Defense Logistics Agency Finops
  primary_unit: request
  service_category: API
  slug: defense-logistics-agency-finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/defense-logistics-agency.png
layout: provider
modified: '2026-04-28'
name: Defense Logistics Agency
nav: Providers
network: true
overview: 'Defense Logistics Agency is listed with 5 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Acquisition, Defense, Department of Defense, DLA, and Federal Government.


  Defense Logistics Agency''s developer surface includes documentation, product news, and 9 more developer resources.'
plans:
- name: Defense Logistics Agency Plans Pricing
  plan_count: 3
  slug: defense-logistics-agency-plans-pricing
random_paper: 28
rate_limits:
- limit_count: 5
  name: Defense Logistics Agency Rate Limits
  slug: defense-logistics-agency-rate-limits
score:
  band: emerging
  composite: 11.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.95
      facet: regulatory
      mean: 13.3
      score: 7.0
      weight: 0.15
    base: 12.19
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 11.25
  coverage:
    artifact_dirs: 6
    catalog_earned: 41.0
    catalog_earned_first_party: 0.0
    catalog_gap: 74.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 14.9
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 9.3
    discoverability: 64.3
    operational_transparency: 7.1
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - north-america
  previous_composite: 11.2
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Government & Public Sector
    regime_id: government
    score: 7.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/defense-logistics-agency/defense-logistics-agency-2026-06-20T175840.png
security:
- kind: domain-security
  name: Defense Logistics Agency Domain Security
  slug: defense-logistics-agency-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
slug: defense-logistics-agency
tags:
- Acquisition
- Defense
- Department of Defense
- DLA
- Federal Government
- Logistics
- Procurement
- Supply Chain
website: https://www.dla.mil
---
