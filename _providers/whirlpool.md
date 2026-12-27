---
access_model:
  confidence: low
  label: Enterprise · Requires approval
  onboarding: approval
  pricing: enterprise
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
api_count: 3
apis:
- description: The Whirlpool connected appliances cloud API enables control and monitoring of Whirlpool, Maytag, KitchenAid, and Consul smart appliances including washers, dryers, ovens, refrigerators, and air condi
  name: Whirlpool Connected Appliances API
  slug: connected-appliances
- description: Whirlpool smart appliances integrate with Amazon Alexa to enable voice control of washers, dryers, ovens, and refrigerators across the Whirlpool brand portfolio. Users can start/pause laundry, check c
  name: Whirlpool Alexa Voice Control
  slug: amazon-alexa-integration
- description: Whirlpool was the first appliance company to integrate Amazon Dash Replenishment Service. Whirlpool smart washers monitor laundry detergent levels and automatically reorder supplies via Amazon when ru
  name: Whirlpool Amazon Dash Replenishment
  slug: amazon-dash-replenishment
artifact_total: 11
common:
- group: commercial
  href: https://artifacts.apis.io/whirlpool/plans/whirlpool-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/whirlpool-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/whirlpool/rate-limits/whirlpool-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/whirlpool-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/whirlpool/finops/whirlpool-finops.yml
  title: ''
  type: FinOps
  url: finops/whirlpool-finops.yml
- group: auth
  href: https://artifacts.apis.io/whirlpool/security/whirlpool-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/whirlpool-domain-security.yml
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/whirlpool-corporation
- group: company
  title: ''
  type: Website
  url: https://www.whirlpool.com
- group: company
  title: ''
  type: Website
  url: https://www.whirlpoolcorp.com
- group: other
  title: ''
  type: Smart Appliances
  url: https://www.whirlpool.com/smart-appliances.html
- group: start
  title: ''
  type: DeveloperPortal
  url: https://developer-latam.whirlpool.com
- group: other
  title: ''
  type: Wikipedia
  url: https://en.wikipedia.org/wiki/Whirlpool_Corporation
- group: design
  title: ''
  type: Vocabulary
  url: https://raw.githubusercontent.com/api-evangelist/whirlpool/refs/heads/main/vocabulary/whirlpool-vocabulary.yml
- group: design
  title: ''
  type: JSONLDContext
  url: https://raw.githubusercontent.com/api-evangelist/whirlpool/refs/heads/main/json-ld/whirlpool-context.jsonld
- group: docs
  title: ''
  type: JSONSchema
  url: https://raw.githubusercontent.com/api-evangelist/whirlpool/refs/heads/main/json-schema/whirlpool-appliance-schema.json
- group: company
  title: ''
  type: Blog
  url: https://www.whirlpoolcorp.com/latest-news.html
created: '2026-03-21'
description: Whirlpool Corporation is the world's only major U.S.-based manufacturer of kitchen and laundry appliances, with approximately $16 billion in annual net sales and 41,000 employees globally. Its brand portfolio includes Whirlpool, KitchenAid, JennAir, Maytag, Amana, Brastemp, Consul, and InSinkErator. Whirlpool offers connected smart appliances integrating with Amazon Alexa, Amazon Dash Replenishment, Google Assistant, and Matter for smart home automation, and provides a cloud-connected appliance API used by the Whirlpool mobile app and third-party integrations.
finops:
- has_sources: true
  method: generated
  name: Whirlpool Finops
  primary_unit: ''
  service_category: Connected Appliances
  slug: whirlpool-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/whirlpool.png
json_schemas:
- name: Whirlpool Connected Appliance
  property_count: 15
  slug: whirlpool-appliance
json_structures:
- name: Whirlpool Appliance Structure
  property_count: 0
  slug: whirlpool-appliance-structure
jsonld:
- class_count: 44
  name: Whirlpool Context
  property_count: 0
  slug: whirlpool-context
layout: provider
modified: '2026-05-03'
name: Whirlpool
nav: Providers
network: true
overview: 'Whirlpool is listed with 3 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Appliances, Smart Home, IoT, Connected Devices, and Fortune 500.


  The Whirlpool catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Whirlpool''s developer surface includes engineering blog and 13 more developer resources.'
plans:
- name: Whirlpool Plans Pricing
  plan_count: 1
  slug: whirlpool-plans-pricing
press:
- date: ''
  title: Whirlpool Corporation Migrates SAP Systems to ...
  url: https://www.googlecloudpresscorner.com/2021-06-03-Whirlpool-Corporation-Migrates-SAP-Systems-to-Google-Cloud-for-Sustainable-Growth
- date: ''
  title: Whirlpool Corporation recently held its first ATLAS Data & ...
  url: https://www.instagram.com/p/CyBOb8SO0ic/
- date: ''
  title: Smart Appliances
  url: https://www.whirlpool.com/smart-appliances.html
- date: ''
  title: 'Whirlpool CEO: AI is making kitchens and appliances smarter'
  url: https://fortune.com/videos/watch/Whirlpool-CEO-AI-is-making-kitchens-and-appliances-smarter-/7c21f374-e607-4cb5-845d-f4674a9d6e52
- date: ''
  title: Whirlpool Announces Strategic Recapitalization to ...
  url: https://www.prnewswire.com/news-releases/whirlpool-announces-strategic-recapitalization-to-accelerate-deleveraging-and-strategic-growth-302694986.html
random_paper: 32
rate_limits:
- limit_count: 1
  name: Whirlpool Rate Limits
  slug: whirlpool-rate-limits
rules:
- authorship: generated
  effective_rule_count: 5
  extends: []
  name: Whirlpool — jsonschema rules
  rule_count: 5
  severity_counts:
    error: 0
    hint: 0
    info: 2
    warn: 3
  slug: whirlpool-jsonschema-spectral-rules
score:
  band: emerging
  composite: 15.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.23
      facet: regulatory
      mean: 15.1
      score: 6.9
      weight: 0.15
    base: 16.23
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 15.0
  coverage:
    artifact_dirs: 14
    catalog_earned: 54.8
    catalog_earned_first_party: 0.0
    catalog_gap: 60.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 4.3
    contract_governance: 23.5
    contract_quality: 12.7
    developer_ergonomics: 11.6
    discoverability: 64.3
    operational_transparency: 4.8
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-states
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
  previous_composite: 15.0
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 6.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/whirlpool/whirlpool-2026-06-20T201441.png
security:
- kind: domain-security
  name: Whirlpool Domain Security
  slug: whirlpool-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: whirlpool
tags:
- Appliances
- Smart Home
- IoT
- Connected Devices
- Fortune 500
- Consumer Electronics
website: https://www.whirlpool.com
---
