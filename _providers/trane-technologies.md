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
api_count: 8
apis:
- description: 'Partner-facing developer portal hosted at developer.devops.chvac.trane.com for Trane Commercial HVAC ("CHVAC") cloud and controls APIs. The portal is gated and surfaces API design, documentation, and '
  name: Trane Developer Portal
  slug: trane-developer-portal
- description: Trane Connect is the secure, cloud-based customer portal that lets building owners and service technicians remotely monitor and manage Trane-connected building systems, automate routine maintenance, v
  name: Trane Connect
  slug: trane-connect
- description: 'Tracer SC+ is Trane''s commercial building automation system controller. It is built on open, industry-standard protocols — BACnet/IP, BACnet MS/TP, BACnet Secure Connect, Modbus (RTU and TCP/IP), and '
  name: Tracer SC+ Building Automation System
  slug: tracer-sc-plus
- description: Symbio is Trane's portfolio of digital equipment controllers (chillers, rooftop units, air handlers) providing remote monitoring, diagnostics, and connectivity. Symbio communicates over BACnet (MS/TP,
  name: Trane Symbio Digital Equipment Controllers
  slug: symbio-controllers
- description: Thermo King TracKing is the flagship telematics platform for transport refrigeration units (TRUs) — trailers, trucks, vans, and rail — exposing reefer setpoints, return / supply air temperatures, alar
  name: Thermo King TracKing Telematics
  slug: thermo-king-tracking
- description: ConnectedSuite is Thermo King's umbrella of connected products — TracKing telematics, TracKing Pro (energy usage), TracKing Smart Trailer Telematics, and the Remote Operating Center — that surface fle
  name: Thermo King ConnectedSuite
  slug: thermo-king-connectedsuite
- description: 'Residential connected-home line including ComfortLink II XL1050, ComfortLink II XL850, LINK UX360, XL824, and XR724 smart thermostats. Trane does not publish a public consumer developer API for these '
  name: Trane Residential Connected Thermostats
  slug: trane-residential-connected
- description: BrainBox AI is the autonomous HVAC-optimization AI platform operated under Trane Technologies, which opened the BrainBox AI Lab in Montreal to accelerate AI-driven building optimization. BrainBox AI e
  name: BrainBox AI (Trane Technologies)
  slug: brainbox-ai
artifact_total: 13
common:
- group: agent
  href: https://artifacts.apis.io/trane-technologies/llms/trane-technologies-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/trane-technologies-llms.txt
- group: auth
  href: https://artifacts.apis.io/trane-technologies/well-known/trane-technologies-brainboxai-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/trane-technologies-brainboxai-security.txt
- group: agent
  href: https://artifacts.apis.io/trane-technologies/well-known/trane-technologies-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/trane-technologies-well-known.yml
- group: other
  href: https://artifacts.apis.io/trane-technologies/hosts/trane-technologies-hosts.yml
  title: ''
  type: Hosts
  url: hosts/trane-technologies-hosts.yml
- group: other
  href: https://artifacts.apis.io/trane-technologies/vendors/trane-technologies-vendors.yml
  title: ''
  type: Vendors
  url: vendors/trane-technologies-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.tranetechnologies.com/en/index/terms-of-use.html
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.tranetechnologies.com/en/index/privacy-policy.html
- group: company
  title: ''
  type: Newsroom
  url: https://www.tranetechnologies.com/en/index/news/events.html
- group: other
  title: ''
  type: Leadership
  url: https://www.tranetechnologies.com/en/index/company/leadership/chris-kuehn.html
- group: auth
  href: https://artifacts.apis.io/trane-technologies/security/trane-technologies-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/trane-technologies-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.tranetechnologies.com/
- group: other
  title: Trane Commercial
  type: CommercialSite
  url: https://www.trane.com/commercial/
- group: other
  title: Trane Residential
  type: ResidentialSite
  url: https://www.trane.com/residential/
- group: other
  title: Thermo King
  type: BrandSite
  url: https://www.thermoking.com/na/en.html
- group: other
  title: American Standard
  type: BrandSite
  url: https://www.americanstandardair.com/
- group: start
  title: Trane Developer Portal
  type: DeveloperPortal
  url: https://developer.devops.chvac.trane.com/
- group: docs
  title: Trane Connectivity and Cloud Services
  type: Documentation
  url: https://www.trane.com/commercial/north-america/us/en/services/operate-maintain-repair/connectivity-and-cloud-services.html
- group: build
  title: ''
  type: SystemsIntegration
  url: https://www.trane.com/commercial/north-america/us/en/services/operate-maintain-repair/connectivity-and-cloud-services/systems-integration.html
- group: build
  title: Trane Technologies eLibrary
  type: ELibrary
  url: https://elibrary.tranetechnologies.com/
- group: other
  title: ''
  type: SoftwareDownloads
  url: https://www.trane.com/commercial/north-america/us/en/products-systems/building-management---automation/trane-controls-software-downloads.html
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/Trane-Technologies
- group: company
  title: ''
  type: Twitter
  url: https://twitter.com/TraneTech
- group: other
  title: ''
  type: Sustainability
  url: https://www.tranetechnologies.com/en/index/sustainability.html
- group: company
  title: ''
  type: Careers
  url: https://careers.tranetechnologies.com/
- group: operate
  title: ''
  type: Contact
  url: https://www.tranetechnologies.com/en/index/contact-us.html
- group: commercial
  href: https://artifacts.apis.io/trane-technologies/plans/trane-technologies-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/trane-technologies-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/trane-technologies/rate-limits/trane-technologies-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/trane-technologies-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/trane-technologies/finops/trane-technologies-finops.yml
  title: ''
  type: FinOps
  url: finops/trane-technologies-finops.yml
- group: design
  href: https://artifacts.apis.io/trane-technologies/json-ld/trane-technologies-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/trane-technologies-context.jsonld
- group: design
  href: https://artifacts.apis.io/trane-technologies/vocabulary/trane-technologies-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/trane-technologies-vocabulary.yml
- group: company
  title: ''
  type: Blog
  url: https://www.tranetechnologies.com/en/index/blog.html
coverage:
  checked: '2026-12-11'
  detail: Provider documentation pages are JavaScript-rendered and no machine-readable OpenAPI spec could be retrieved.
  evidence:
  - status: 200
    url: https://www.trane.com/commercial/north-america/us/en/products-systems/smart-building-technology/building-controls-solutions/tracer-sc-plus.html
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-05-23'
description: 'Trane Technologies plc (NYSE: TT) is an Ireland-domiciled global climate innovator that designs, manufactures, sells, and services heating, ventilation, air conditioning (HVAC), transport refrigeration, and building-automation systems. The company operates through two reportable segments — the Americas and EMEA / Asia Pacific — under the Trane, Thermo King, and American Standard Heating & Air Conditioning brands. Spun off from Ingersoll-Rand in 2020, Trane Technologies reported approximately US$23.9B in 2025 revenue, ~45,000 employees, and operations across 61 countries. Its digital surface centers on Trane Connect (cloud building portal), Tracer SC+ / Symbio controllers for commercial building automation, and the Thermo King TracKing / ConnectedSuite telematics platform for transport refrigeration.'
finops:
- has_sources: true
  method: generated
  name: Trane Technologies Finops
  primary_unit: ''
  service_category: HVAC / IoT Platform
  slug: trane-technologies-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/trane-technologies.png
jsonld:
- class_count: 0
  name: Trane Technologies Context
  property_count: 16
  slug: trane-technologies-context
layout: provider
modified: '2026-05-23'
name: Trane Technologies
nav: Providers
network: true
overview: 'Trane Technologies is listed with 8 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include HVAC, Cold Chain, Telematics, Building Automation, and IoT.


  The Trane Technologies catalog on APIs.io includes 1 JSON-LD context.


  Trane Technologies'' developer surface includes documentation, engineering blog, and 29 more developer resources.'
plans:
- name: Trane Technologies Plans Pricing
  plan_count: 4
  slug: trane-technologies-plans-pricing
random_paper: 27
rate_limits:
- limit_count: 3
  name: Trane Technologies Rate Limits
  slug: trane-technologies-rate-limits
score:
  band: thin
  composite: 29.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.87
      facet: regulatory
      mean: 15.1
      score: 20.9
      weight: 0.15
    base: 28.82
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 29.69
  coverage:
    artifact_dirs: 16
    catalog_earned: 53.5
    catalog_earned_first_party: 0.0
    catalog_gap: 61.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 34.0
    contract_governance: 13.6
    contract_quality: 12.7
    developer_ergonomics: 20.9
    discoverability: 83.9
    operational_transparency: 35.7
  previous_composite: 29.7
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 20.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/trane-technologies/trane-technologies-2026-06-20T195537.png
security:
- kind: domain-security
  name: Trane Technologies Domain Security
  slug: trane-technologies-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
slug: trane-technologies
tags:
- HVAC
- Cold Chain
- Telematics
- Building Automation
- IoT
- Refrigeration
- Transport Refrigeration
- BACnet
- Smart Buildings
- Fortune 500
website: https://www.tranetechnologies.com/
---
