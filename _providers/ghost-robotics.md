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
  href: https://artifacts.apis.io/ghost-robotics/security/ghost-robotics-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/ghost-robotics-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.ghostrobotics.io/
- group: other
  title: ''
  type: ProductPage
  url: https://www.ghostrobotics.io/vision-60
- group: other
  title: ''
  type: Defense
  url: https://www.ghostrobotics.io/defense
- group: other
  title: ''
  type: Commercial
  url: https://www.ghostrobotics.io/commercial
- group: other
  title: ''
  type: MilitaryApplications
  url: https://www.ghostrobotics.io/military-applications
- group: other
  title: ''
  type: PublicSafety
  url: https://www.ghostrobotics.io/public-safety
- group: other
  title: ''
  type: LawEnforcement
  url: https://www.ghostrobotics.io/law-enforcement
- group: start
  title: ''
  type: IndustrialApplications
  url: https://www.ghostrobotics.io/industrial-applications
- group: other
  title: ''
  type: ConstructionApplications
  url: https://www.ghostrobotics.io/construction-applications
- group: other
  title: ''
  type: Education
  url: https://www.ghostrobotics.io/education
- group: other
  title: ''
  type: Enterprise
  url: https://www.ghostrobotics.io/enterprise
- group: other
  title: ''
  type: CaseStudies
  url: https://www.ghostrobotics.io/case-studies
- group: company
  title: ''
  type: News
  url: https://www.ghostrobotics.io/news
- group: other
  title: ''
  type: Events
  url: https://www.ghostrobotics.io/events
- group: company
  title: ''
  type: AboutUs
  url: https://www.ghostrobotics.io/about-us
- group: other
  title: ''
  type: Philosophy
  url: https://www.ghostrobotics.io/our-philosophy
- group: company
  title: ''
  type: Careers
  url: https://www.ghostrobotics.io/careers
- group: operate
  title: ''
  type: ContactUs
  url: https://www.ghostrobotics.io/contact-us
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/ghost-robotics/
- group: company
  title: ''
  type: Twitter
  url: https://twitter.com/Ghost_Robotics
- group: learn
  title: ''
  type: YouTube
  url: https://www.youtube.com/c/GhostRobotics
created: '2026-05-23'
description: Ghost Robotics designs and manufactures quadrupedal unmanned ground vehicles (Q-UGV), with its flagship Vision 60 platform deployed across defense, public safety, law enforcement, industrial, construction, and education customers. The platform supports modular payloads for sensing, comms, and manipulation. Ghost Robotics provides a developer SDK only to vetted partners and integrators and does not operate a public developer portal, open API, or public GitHub organization.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/ghost-robotics.png
layout: provider
modified: '2026-05-23'
name: Ghost Robotics
nav: Providers
network: true
overview: 'Ghost Robotics is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Defense, Hardware, Industrial, Law Enforcement, and Public Safety.


  Ghost Robotics'' developer surface includes product news, YouTube channel, and 20 more developer resources.'
random_paper: 23
score:
  band: minimal
  composite: 3.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.93
      facet: regulatory
      mean: 15.1
      score: 2.2
      weight: 0.15
    base: 5.0
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 3.07
  coverage:
    artifact_dirs: 4
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 0.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 50.0
    operational_transparency: 0.0
  previous_composite: 3.1
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 2.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/ghost-robotics/ghost-robotics-2026-06-20T181820.png
security:
- kind: domain-security
  name: Ghost Robotics Domain Security
  slug: ghost-robotics-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: ghost-robotics
tags:
- Defense
- Hardware
- Industrial
- Law Enforcement
- Public Safety
- Q-UGV
- Quadrupedal Robots
- Robotics
- Unmanned Ground Vehicles
website: https://www.ghostrobotics.io/
---
