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
artifact_total: 1
common:
- group: auth
  href: https://artifacts.apis.io/arx/security/arx-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/arx-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.arx-robotics.com
- group: company
  title: ''
  type: About
  url: https://www.arx-robotics.com/about-us
- group: company
  title: ''
  type: Blog
  url: https://www.arx-robotics.com/news
- group: company
  title: ''
  type: Press
  url: https://www.arx-robotics.com/press
- group: operate
  title: ''
  type: Support
  url: https://www.arx-robotics.com/contact
- group: company
  title: ''
  type: Careers
  url: https://www.arx-robotics.com/careers
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.arx-robotics.com/legal/terms-of-service
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.arx-robotics.com/legal/privacy
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/arx-robotics
- group: agent
  href: https://artifacts.apis.io/arx/llms/arx-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/arx-llms.txt
- group: company
  title: ''
  type: Website
  url: https://arx-robotics.com
- group: company
  title: ''
  type: Blog
  url: https://arx-robotics.com/news
- group: commercial
  href: https://artifacts.apis.io/arx/terms/arx-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/arx-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/arx/privacy/arx-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/arx-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/arx/eligibility/arx-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/arx-eligibility.yml
created: '2026-07-17'
description: ARX Robotics is a European defense technology company building autonomous unmanned ground systems and the software that runs them. Its flagship Mithra OS is an AI-driven autonomy platform that turns legacy and modern military vehicles into software-defined, autonomous units, while its Gereon RCS line delivers scalable robotic ground vehicles for reconnaissance, firepower, clearance, surveillance, cargo, and casualty evacuation across defense and commercial missions. Headquartered in Munich with offices in Berlin, the UK, and Ukraine, ARX operates one of Europe's largest autonomous defense systems production facilities and has delivered unmanned ground systems to Ukraine. The company is venture-backed (a €31M Series A extended by €11M, with HV Capital among its investors) and partners with RENK, DEUTZ, Helsing, and Quantum Systems to strengthen Europe's technological resilience and defense sovereignty. ARX publishes no public developer API; this profile captures the company's
  public web presence and an llms.txt it publishes for AI agents.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/arx.png
layout: provider
modified: '2026-07-18'
name: ARX Robotics
nav: Providers
network: true
overview: 'ARX Robotics is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Resilience Defence, Robotics, Autonomous Systems, and Defense Technology.


  ARX Robotics'' developer surface includes engineering blog, support, and 14 more developer resources.'
random_paper: 11
score:
  band: emerging
  composite: 11.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.76
      facet: regulatory
      mean: 15.1
      score: 10.0
      weight: 0.15
    base: 12.65
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 11.89
  coverage:
    artifact_dirs: 10
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 27.7
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 7.0
    discoverability: 57.1
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - germany
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - dach
    - europe
  previous_composite: 11.9
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 10.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/arx/arx-2026-07-25T201353.png
security:
- kind: domain-security
  name: ARX Robotics Domain Security
  slug: arx-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: arx
tags:
- Company
- Resilience Defence
- Robotics
- Autonomous Systems
- Defense Technology
- Unmanned Ground Vehicles
- Artificial Intelligence
- Europe
website: https://www.arx-robotics.com
---
