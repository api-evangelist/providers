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
- group: auth
  href: https://artifacts.apis.io/brain-corp/security/brain-corp-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/brain-corp-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/brain-corp/security/brain-corp-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/brain-corp-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.braincorp.com/
- group: other
  title: ''
  type: BrainOSPlatform
  url: https://www.braincorp.com/brainos
- group: other
  title: ''
  type: SenseSuite
  url: https://www.braincorp.com/sense-suite
- group: other
  title: ''
  type: CleanSuite
  url: https://www.braincorp.com/clean-suite
- group: other
  title: ''
  type: ShelfOptix
  url: https://www.braincorp.com/scanning-as-a-service
- group: other
  title: ''
  type: InventoryManagement
  url: https://www.braincorp.com/inventory-management
- group: other
  title: ''
  type: FloorCare
  url: https://www.braincorp.com/floor-care
- group: other
  title: ''
  type: RFIDLocalization
  url: https://www.braincorp.com/rfid-localization
- group: other
  title: ''
  type: RemoteSiteManagement
  url: https://www.braincorp.com/remote-site-management
- group: other
  title: ''
  type: Retail
  url: https://www.braincorp.com/retail
- group: other
  title: ''
  type: Warehouses
  url: https://www.braincorp.com/warehouses
- group: other
  title: ''
  type: Healthcare
  url: https://www.braincorp.com/healthcare
- group: other
  title: ''
  type: Hospitality
  url: https://www.braincorp.com/hospitality
- group: company
  title: ''
  type: AboutUs
  url: https://www.braincorp.com/about
- group: company
  title: ''
  type: Partners
  url: https://www.braincorp.com/partners
- group: company
  title: ''
  type: Careers
  url: https://www.braincorp.com/careers
- group: other
  title: ''
  type: Resources
  url: https://www.braincorp.com/resources
- group: company
  title: ''
  type: Press
  url: https://www.braincorp.com/resources?type=Press+release
- group: auth
  title: ''
  type: TrustHub
  url: https://www.braincorp.com/trust
- group: auth
  title: ''
  type: Security
  url: https://www.braincorp.com/security
- group: other
  title: ''
  type: Safety
  url: https://www.braincorp.com/safety
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.braincorp.com/privacy
- group: commercial
  title: ''
  type: Legal
  url: https://www.braincorp.com/legal
- group: start
  title: ''
  type: Portal
  url: https://brainos.com/login
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/brain-corp/
- group: company
  title: ''
  type: Blog
  url: https://www.braincorp.com/resources
- group: other
  href: https://artifacts.apis.io/brain-corp/privacy/brain-corp-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/brain-corp-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/brain-corp/compliance/brain-corp-compliance.yml
  title: ''
  type: Attestations
  url: compliance/brain-corp-compliance.yml
created: '2026-05-23'
description: Brain Corp builds BrainOS, an autonomy platform that powers commercial service robots for floor care, inventory scanning, and remote site management across retail, warehouses, education, airports, malls, healthcare, and hospitality. The product portfolio includes the BrainOS Sense Suite, Clean Suite, ShelfOptix scanning-as-a-service, RFID localization, and remote site management tools. Brain Corp integrates with OEM partners and operators rather than offering a public developer portal, and does not publish open APIs.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/brain-corp.png
layout: provider
modified: '2026-05-23'
name: Brain Corp
nav: Providers
network: true
overview: 'Brain Corp is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Autonomous Mobile Robots, Autonomy, BrainOS, Cleaning Robots, and Floor Care.


  Brain Corp''s developer surface includes legal docs, developer portal, engineering blog, and 27 more developer resources.'
random_paper: 5
score:
  band: emerging
  composite: 14.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.31
      facet: regulatory
      mean: 15.1
      score: 17.2
      weight: 0.15
    base: 13.95
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 14.26
  coverage:
    artifact_dirs: 7
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 23.4
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 11.6
    discoverability: 57.1
    operational_transparency: 9.5
  previous_composite: 14.3
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 17.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/brain-corp/brain-corp-2026-06-20T173628.png
security:
- kind: domain-security
  name: Brain Corp Domain Security
  slug: brain-corp-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: trust-center
  name: Brain Corp Trust Center
  slug: brain-corp-trust-center
  summary_line: SOC 2, ISO 27001, GDPR
slug: brain-corp
tags:
- Autonomous Mobile Robots
- Autonomy
- BrainOS
- Cleaning Robots
- Floor Care
- Inventory
- RFID
- Retail Robotics
- Robotics
- Scanning as a Service
website: https://www.braincorp.com/
---
