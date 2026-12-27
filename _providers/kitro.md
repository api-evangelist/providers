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
    markdown_negotiation: true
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
  score: 0.7
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 2
common:
- group: commercial
  href: https://artifacts.apis.io/kitro/plans/kitro-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/kitro-plans-pricing.yml
- group: company
  title: ''
  type: Website
  url: https://www.kitro.ch/
- group: company
  title: ''
  type: About
  url: https://www.kitro.ch/about-us
- group: commercial
  title: ''
  type: Pricing
  url: https://www.kitro.ch/pricing
- group: company
  title: ''
  type: Blog
  url: https://www.kitro.ch/resources
- group: operate
  title: ''
  type: Support
  url: https://www.kitro.ch/contact
- group: start
  title: ''
  type: Login
  url: https://my.kitro.ch/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.kitro.ch/policies/privacy-policy
- group: other
  title: ''
  type: Imprint
  url: https://www.kitro.ch/policies/imprint
- group: company
  title: ''
  type: Careers
  url: https://www.kitro.ch/careers
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/kitro/
- group: company
  title: ''
  type: Instagram
  url: https://www.instagram.com/kitro_foodwaste/
- group: company
  title: ''
  type: Facebook
  url: https://www.facebook.com/KITROFoodWaste/
- group: other
  title: ''
  type: Email
  url: mailto:info@kitro.ch
- group: agent
  href: https://artifacts.apis.io/kitro/llms/kitro-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/kitro-llms.txt
- group: agent
  href: https://artifacts.apis.io/kitro/well-known/kitro-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/kitro-well-known.yml
- group: auth
  href: https://artifacts.apis.io/kitro/security/kitro-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/kitro-domain-security.yml
- group: other
  href: https://artifacts.apis.io/kitro/privacy/kitro-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/kitro-privacy-policy.yml
created: '2026-07-17'
description: KITRO is a Swiss company founded in 2017 in Zurich that helps professional kitchens measure and reduce food waste through AI-powered automation. Its KITRO TARE device pairs an IoT scale with a camera and computer vision to automatically identify, weigh and categorize discarded food with no change to kitchen workflow, feeding a cloud analytics dashboard that surfaces waste trends by time, item and station, compares performance across properties, and exports reports for sustainability and EU food-waste compliance reporting. KITRO serves hotel groups and resorts, hospitals and care homes, corporate canteens, universities and schools, and river and ocean cruise operators in 20+ countries, with customers including Marriott, Hyatt, TUI BLUE, Pestana, 25hours Hotels and Sydney Opera Bar. KITRO publishes no public developer API, SDKs or developer portal — the only customer-facing software surface is the authenticated dashboard at my.kitro.ch — but it does publish an llms.txt agent-readable
  company description at www.kitro.ch/llms.txt.
image: https://framerusercontent.com/assets/cL10my1X0g0ub3ZHWhftT4x7k.png
layout: provider
modified: '2026-07-19'
name: KITRO
nav: Providers
network: true
overview: 'KITRO is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Food Waste, Sustainability, Hospitality, and Food Service.


  KITRO''s developer surface includes pricing, engineering blog, support, and 15 more developer resources.'
plans:
- name: KITRO Plans Pricing
  plan_count: 2
  slug: kitro-plans-pricing
random_paper: 33
score:
  band: emerging
  composite: 15.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.13
      facet: regulatory
      mean: 15.1
      score: 7.6
      weight: 0.15
    base: 16.72
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 15.6
  coverage:
    artifact_dirs: 9
    catalog_earned: 35.0
    catalog_earned_first_party: 8.0
    catalog_gap: 80.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 48.9
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 7.0
    discoverability: 55.4
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - switzerland
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - dach
    - europe
  previous_composite: 15.6
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 7.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/kitro/kitro-2026-07-25T223912.png
security:
- kind: domain-security
  name: KITRO Domain Security
  slug: kitro-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
slug: kitro
tags:
- Company
- Food Waste
- Sustainability
- Hospitality
- Food Service
- Analytics
- Artificial Intelligence
- Computer Vision
- IoT
- Switzerland
website: https://www.kitro.ch/
---
