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
  href: https://artifacts.apis.io/diligent-robotics/security/diligent-robotics-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/diligent-robotics-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.diligentrobots.com
- group: other
  title: ''
  type: Product
  url: https://www.diligentrobots.com/moxi
- group: company
  title: ''
  type: About
  url: https://www.diligentrobots.com/about
- group: other
  title: ''
  type: CaseStudies
  url: https://www.diligentrobots.com/case-studies
- group: operate
  title: ''
  type: FAQ
  url: https://www.diligentrobots.com/faq
- group: company
  title: ''
  type: Blog
  url: https://www.diligentrobots.com/blog
- group: company
  title: ''
  type: Press
  url: https://www.diligentrobots.com/press
- group: company
  title: ''
  type: Careers
  url: https://www.diligentrobots.com/join-our-team-1
- group: operate
  title: ''
  type: Contact
  url: https://www.diligentrobots.com/contact
- group: start
  title: ''
  type: Demo
  url: https://www.diligentrobots.com/demo
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.diligentrobots.com/privacy-policy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.diligentrobots.com/terms-conditions
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/DiligentRobotics
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/diligent-robotics
- group: company
  title: ''
  type: Crunchbase
  url: https://www.crunchbase.com/organization/diligent-robotics
- group: commercial
  href: https://artifacts.apis.io/diligent-robotics/terms/diligent-robotics-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/diligent-robotics-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/diligent-robotics/privacy/diligent-robotics-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/diligent-robotics-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/diligent-robotics/eligibility/diligent-robotics-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/diligent-robotics-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/diligent-robotics/data-license/diligent-robotics-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/diligent-robotics-data-license.yml
created: '2026-05-25'
description: Diligent Robotics is an Austin, Texas-based healthcare robotics company founded in 2017 by Andrea Thomaz (CEO) and Vivian Chu (CIO), both trained as roboticists at MIT, Georgia Tech, and the University of Texas at Austin. The company builds Moxi, a socially intelligent mobile manipulator that operates autonomously inside hospitals to handle non-clinical material transport — delivering medications, lab samples, supplies, PPE, and patient items so nurses and clinical staff can focus on patient care. Moxi combines mobile manipulation (grasping, opening doors, riding elevators), social navigation, and human-guided learning, and is deployed 24/7 with minimal facility infrastructure (existing Wi-Fi). Operationally, Moxi has logged 500,000+ deliveries and 100,000+ autonomous elevator rides across customer hospitals including UTMB, Shannon Health, ThedaCare, Carilion Giles Community Hospital, and Medical City Denton. The platform is HIPAA compliant, SOC 2 Type II audited, and TX-RAMP
  Level 2 certified. Diligent has raised roughly $100M across rounds led by Canaan, True Ventures, Tiger Global, DNX Ventures, Next Coast Ventures, and Northwestern Medicine Innovation. Diligent's revenue model is robot deployment/leasing and enterprise services; there is no public developer API, SDK, or open-source release for Moxi or its underlying robotics stack.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/diligent-robotics.png
layout: provider
modified: '2026-05-25'
name: Diligent Robotics
nav: Providers
network: true
overview: 'Diligent Robotics is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Robotics, Healthcare Robotics, Hospital Automation, Service Robots, and Mobile Manipulation.


  Diligent Robotics'' developer surface includes FAQ, engineering blog, and 18 more developer resources.'
random_paper: 2
score:
  band: emerging
  composite: 12.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.51
      facet: regulatory
      mean: 12.1
      score: 8.7
      weight: 0.15
    base: 12.75
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 12.24
  coverage:
    artifact_dirs: 10
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 29.8
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 2.3
    discoverability: 57.1
    operational_transparency: 4.8
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-states
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - north-america
  previous_composite: 12.2
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 8.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/diligent-robotics/diligent-robotics-2026-06-20T180025.png
security:
- kind: domain-security
  name: Diligent Robotics Domain Security
  slug: diligent-robotics-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: diligent-robotics
tags:
- Robotics
- Healthcare Robotics
- Hospital Automation
- Service Robots
- Mobile Manipulation
- Social Robots
- Autonomous Delivery
- Moxi
- Embodied AI
- Human-Robot Interaction
- Healthcare
- Hospitals
- Nursing
- Hardware
website: https://www.diligentrobots.com
---
