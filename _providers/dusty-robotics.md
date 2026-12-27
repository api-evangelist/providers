---
access_model:
  confidence: low
  label: Requires approval
  onboarding: approval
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
  href: https://artifacts.apis.io/dusty-robotics/security/dusty-robotics-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/dusty-robotics-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.dustyrobotics.com
- group: docs
  title: ''
  type: Documentation
  url: https://academy.dustyrobotics.com/
- group: operate
  title: ''
  type: Support
  url: https://support.dustyrobotics.com/hc/en-us
- group: company
  title: ''
  type: Blog
  url: https://www.dustyrobotics.com/blog
- group: company
  title: ''
  type: Partners
  url: https://www.dustyrobotics.com/partners
- group: company
  title: ''
  type: Jobs
  url: https://www.dustyrobotics.com/careers
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.dustyrobotics.com/privacy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.dustyrobotics.com/terms-of-use
- group: commercial
  href: https://artifacts.apis.io/dusty-robotics/terms/dusty-robotics-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/dusty-robotics-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/dusty-robotics/privacy/dusty-robotics-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/dusty-robotics-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/dusty-robotics/eligibility/dusty-robotics-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/dusty-robotics-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/dusty-robotics/ai-preferences/dusty-robotics-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/dusty-robotics-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/dusty-robotics/data-license/dusty-robotics-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/dusty-robotics-data-license.yml
created: '2026-07-17'
description: Dusty Robotics is a construction-technology company building automated layout robotics for the building trades. Its flagship product, the FieldPrinter, is a mobile robot that prints digital BIM models and design drawings directly onto the jobsite floor at full scale, laying out walls, penetrations, and other design intent so field teams build to plan with far less manual measurement and rework. The FieldPrinter platform ingests drawings from tools like Autodesk Revit and AutoCAD via native plugins, translating the digital model into precise physical markings on the deck. Dusty Robotics is headquartered in Mountain View, California and is backed by investors including Canaan Partners. The company does not currently publish a public developer API, SDK, or developer portal; its published surfaces are the product site, a partner program, a support center, and the Dusty Academy training resource.
image: https://cdn.prod.website-files.com/64d2bbdae796ca9291a4c909/6671d39772e4ca0c042b03ff_Dusty%20Robotics%20-%20What%20you%20design%20is%20what%20you%20build%20-%20Open%20Graph.webp
layout: provider
modified: '2026-07-18'
name: Dusty Robotics
nav: Providers
network: true
overview: 'Dusty Robotics is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Construction, Robotics, Automation, and BIM.


  Dusty Robotics'' developer surface includes documentation, support, engineering blog, and 11 more developer resources.'
random_paper: 3
score:
  band: emerging
  composite: 14.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.66
      facet: regulatory
      mean: 15.1
      score: 10.7
      weight: 0.15
    base: 15.18
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 14.52
  coverage:
    artifact_dirs: 11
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
    developer_ergonomics: 16.3
    discoverability: 55.4
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-states
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - north-america
  previous_composite: 14.5
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 10.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/dusty-robotics/dusty-robotics-2026-07-25T212521.png
security:
- kind: domain-security
  name: Dusty Robotics Domain Security
  slug: dusty-robotics-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: dusty-robotics
tags:
- Company
- Construction
- Robotics
- Automation
- BIM
- Construction Technology
- Layout
- Field Service Management
website: https://www.dustyrobotics.com
---
