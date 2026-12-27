---
access_model:
  confidence: low
  gated: private
  gated_source:
  - x-api-posture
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
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/detecttechnologies
- group: agent
  href: https://artifacts.apis.io/detect/llms/detect-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/detect-llms.txt
- group: company
  title: ''
  type: Website
  url: https://detecttechnologies.com/
- group: company
  title: ''
  type: About
  url: https://detecttechnologies.com/about-us/
- group: company
  title: ''
  type: Blog
  url: https://detecttechnologies.com/resources/
- group: operate
  title: ''
  type: Support
  url: https://detecttechnologies.com/contact-us/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://detecttechnologies.com/privacy-policy/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://detecttechnologies.com/detect-cms/terms/
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/detect-technologies
- group: auth
  href: https://artifacts.apis.io/detect/security/detect-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/detect-domain-security.yml
- group: other
  href: https://artifacts.apis.io/detect/privacy/detect-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/detect-privacy-policy.yml
created: '2026-07-17'
description: Detect Technologies is an IIT Madras-incubated industrial AI company founded in 2016 and headquartered in Chennai, India. Its 360-degree Workplace Intelligence Platform, T-Pulse, combines proprietary IoT sensors, drones, robotics and machine vision with industrial AI to deliver automated inspections, predictive maintenance, gas and oil leak detection, structural health monitoring, and real-time workplace safety, operations and security monitoring for enterprises such as Shell, Vedanta, Adani Group and Hindustan Zinc. Backed by Accel and Elevation Capital. The company does not publish a public API or developer program; this profile captures its public identity and domain security posture.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/detect.png
layout: provider
modified: '2026-07-18'
name: Detect
nav: Providers
network: true
overview: 'Detect is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Cloud Saas, Industrial AI, IoT, and Computer Vision.


  Detect''s developer surface includes engineering blog, support, and 9 more developer resources.'
random_paper: 33
score:
  band: minimal
  composite: 8.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.28
      facet: regulatory
      mean: 15.1
      score: 6.6
      weight: 0.15
    base: 10.12
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 8.85
  coverage:
    artifact_dirs: 7
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 12.8
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 7.0
    discoverability: 55.4
    operational_transparency: 4.8
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - india
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - india-south-asia
  previous_composite: 8.8
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 6.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/detect/detect-2026-10-11T184741.png
security:
- kind: domain-security
  name: Detect Domain Security
  slug: detect-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: detect
tags:
- Company
- Cloud Saas
- Industrial AI
- IoT
- Computer Vision
- Workplace Safety
- Predictive Maintenance
- Drones
- Robotics
website: https://detecttechnologies.com/
---
