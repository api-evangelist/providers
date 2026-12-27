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
artifact_total: 21
common:
- group: commercial
  href: https://artifacts.apis.io/albemarle/plans/albemarle-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/albemarle-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/albemarle/rate-limits/albemarle-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/albemarle-rate-limits.yml
- group: auth
  href: https://artifacts.apis.io/albemarle/security/albemarle-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/albemarle-domain-security.yml
- group: agent
  href: https://artifacts.apis.io/albemarle/llms/albemarle-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/albemarle-llms.txt
- group: company
  title: ''
  type: Website
  url: https://www.albemarle.com
- group: company
  title: ''
  type: Blog
  url: https://www.albemarle.com/news
- group: other
  title: ''
  type: Products
  url: https://www.albemarle.com/us/en/what-we-offer
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/albemarlecorp
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.albemarle.com/us/en/terms-use
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.albemarle.com/us/en/privacy-policy
- group: operate
  title: ''
  type: Contact
  url: https://www.albemarle.com/us/en/contact-us
- group: commercial
  href: https://artifacts.apis.io/albemarle/terms/albemarle-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/albemarle-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/albemarle/privacy/albemarle-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/albemarle-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/albemarle/eligibility/albemarle-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/albemarle-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/albemarle/ai-preferences/albemarle-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/albemarle-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/albemarle/data-license/albemarle-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/albemarle-data-license.yml
coverage:
  checked: '2026-08-30'
  detail: 'Albemarle is a lithium and bromine specialty-chemicals manufacturer selling physical product under negotiated supply agreements, and it operates no developer surface at all: api.albemarle.com resolves to an unconfigured vhost serving "Web Site Not Found", developer.albemarle.com and developers.albemarle.com both 404, and the Drupal corporate site returns its standard 404 page for /openapi.json, /swagger.json and /api-docs. The one machine-readable document Albemarle does publish is an llms.txt at the site root, which is agent context about the company, not an API contract.'
  evidence:
  - status: 404
    url: https://api.albemarle.com/
  - status: 404
    url: https://developer.albemarle.com/
  - status: 404
    url: https://www.albemarle.com/openapi.json
  - status: 200
    url: https://www.albemarle.com/llms.txt
  reason: not-a-software-company
  state: none
created: '2026-03-23'
description: Albemarle Corporation is a global specialty chemicals company and leading provider of lithium, bromine, and other essential elements. Operating from its global headquarters in Charlotte, NC, Albemarle serves customers in approximately 70 countries with world-class hard-rock and brine lithium resources, state-of-the-art lithium conversion facilities, advanced lithium material and process development, bromine production facilities, and the US's only producing lithium resource in Silver Peak, NV. The company serves critical markets including electric vehicle batteries, energy storage, flame retardants, pharmaceutical ingredients, catalysts, and specialty chemicals, employing approximately 7,800 people and holding over 1,500 active patents worldwide.
features:
- description: World-class hard-rock and brine lithium resources, including the US's only producing lithium resource at Silver Peak, NV, supporting battery materials for electric vehicles and energy storage.
  name: Lithium Production
- description: Bromine production and specialty chemical formulations for flame retardants, pharmaceuticals, agriculture, and water treatment applications.
  name: Bromine Specialty Chemicals
- description: Advanced lithium materials and process development for battery-grade lithium hydroxide and carbonate serving energy storage and EV markets.
  name: Energy Storage Materials
- description: Active pharmaceutical ingredients (API), organometallics, and specialty reagents for drug synthesis and nutritional chemistry.
  name: Pharmaceutical Ingredients
- description: Annual sustainability reports tracking environmental footprint, resource management, and ESG metrics across global operations.
  name: Sustainability Reporting
- description: Geographic diversity across lithium and bromine production facilities providing reliable supply to customers in approximately 70 countries.
  name: Global Supply Chain
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/albemarle.png
integrations:
- description: Direct material supply partnerships with automotive manufacturers and battery cell producers in the EV supply chain.
  name: Electric Vehicle OEMs
- description: Integration with grid-scale battery storage project developers and utilities for long-term lithium supply agreements.
  name: Energy Storage Developers
- description: Supply agreements with pharmaceutical companies for specialty reagents and active pharmaceutical ingredients.
  name: Pharmaceutical Manufacturers
- description: Flame retardant chemical supply to PCB fabricators and electronics component manufacturers globally.
  name: Electronics Manufacturers
- description: Catalyst supply and technical service partnerships with refining and petrochemical customers worldwide.
  name: Petroleum Refiners
layout: provider
modified: '2026-08-30'
name: Albemarle
nav: Providers
network: true
overview: 'Albemarle is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Chemicals, Lithium, Bromine, Energy Storage, and Electric Vehicles.


  Albemarle''s developer surface includes engineering blog and 15 more developer resources.'
plans:
- name: Albemarle Plans Pricing
  plan_count: 0
  slug: albemarle-plans-pricing
press:
- date: ''
  title: Albemarle Reports Fourth Quarter and Full Year 2025 ...
  url: https://www.prnewswire.com/news-releases/albemarle-reports-fourth-quarter-and-full-year-2025-results-302685449.html
- date: ''
  title: Press Statement December 11, 2025
  url: https://albemarle-cvillenaacp.org/news/press-statement-december-11-2025/
- date: ''
  title: Albemarle Corp. to Pay SEC More Than $103 Million ...
  url: https://www.sec.gov/newsroom/press-releases/2023-209
- date: ''
  title: Artificial Intelligence (AI)
  url: https://www.k12albemarle.org/our-departments/technology/ai
- date: ''
  title: Innovation
  url: https://www.albemarle.com/us/en/who-we-are/innovation
random_paper: 13
rate_limits:
- limit_count: 0
  name: Albemarle Rate Limits
  slug: albemarle-rate-limits
score:
  band: emerging
  composite: 11.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.76
      facet: regulatory
      mean: 13.2
      score: 8.1
      weight: 0.15
    base: 12.38
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 11.61
  coverage:
    artifact_dirs: 17
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 31.9
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 2.3
    discoverability: 55.4
    operational_transparency: 0.0
  previous_composite: 11.6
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
screenshot: https://apis.io/screenshots/albemarle/albemarle-2026-06-20T171503.png
security:
- kind: domain-security
  name: Albemarle Domain Security
  slug: albemarle-domain-security
  summary_line: TLSv1.3 · DMARC
slug: albemarle
tags:
- Chemicals
- Lithium
- Bromine
- Energy Storage
- Electric Vehicles
- Specialty Chemicals
- Pharmaceuticals
- Sustainability
- Materials Science
- Manufacturing
- Fortune 1000
use_cases:
- description: Lithium hydroxide and carbonate for cathode active materials in lithium-ion batteries powering passenger and commercial electric vehicles.
  name: Electric Vehicle Batteries
- description: Battery materials for stationary energy storage systems enabling grid reliability and renewable energy integration.
  name: Grid-Scale Energy Storage
- description: Bromine-based flame retardants providing fire safety for printed circuit boards, cables, and electronic enclosures.
  name: Flame Retardants for Electronics
- description: High-purity organometallics and specialty reagents supporting drug discovery and active pharmaceutical ingredient manufacturing.
  name: Pharmaceutical Synthesis
- description: Catalyst solutions for petroleum refining and petrochemical processing using proprietary alumina and zeolite technologies.
  name: Industrial Catalysts
- description: Bromine-based biocides and disinfectants for industrial cooling water, recreational water, and municipal treatment applications.
  name: Water Treatment
- description: Clear brine fluids and specialty chemicals for completion, drilling, and workover operations in oil and gas production.
  name: Oilfield Services
website: https://www.albemarle.com
---
