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
  href: https://artifacts.apis.io/jaipur-robotics/security/jaipur-robotics-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/jaipur-robotics-vulnerability-disclosure.yml
- group: auth
  title: ''
  type: Security
  url: https://jaipurrobotics.com/.well-known/security.txt
- group: auth
  href: https://artifacts.apis.io/jaipur-robotics/security/jaipur-robotics-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/jaipur-robotics-domain-security.yml
- group: agent
  href: https://artifacts.apis.io/jaipur-robotics/well-known/jaipur-robotics-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/jaipur-robotics-well-known.yml
- group: auth
  href: https://artifacts.apis.io/jaipur-robotics/well-known/jaipur-robotics-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/jaipur-robotics-security.txt
- group: company
  title: ''
  type: Website
  url: https://jaipurrobotics.com/
- group: company
  title: ''
  type: Blog
  url: https://jaipurrobotics.com/news/
- group: operate
  title: ''
  type: Support
  url: https://jaipurrobotics.com/contact-us/
- group: start
  title: ''
  type: Login
  url: https://app.jaipurrobotics.com/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://jaipurrobotics.com/privacy-policy/
- group: other
  href: https://artifacts.apis.io/jaipur-robotics/privacy/jaipur-robotics-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/jaipur-robotics-privacy-policy.yml
created: '2026-07-17'
description: Jaipur Robotics is a Manno, Switzerland based deep-tech company building advanced computer vision and deep learning solutions for the waste-to-energy sector. Its product, Jaipur Intelligence, applies patent-pending image recognition to plant bunkers and truck unloading bays to detect oversized and dangerous items, map the calorific value (LHV) of incoming waste in real time, and track crane operations — helping operators cut emissions, improve waste mixing and combustion stability, and minimize unplanned shutdowns. The company operates a gated customer application at app.jaipurrobotics.com and is backed by Techstars, Innosuisse, Venture Kick, CSEM and others. It currently publishes a marketing site and a customer login only; there is no public developer portal, API reference, SDK, or machine-readable API specification.
image: https://jaipurrobotics.com/wp-content/uploads/2025/01/JR_Logo.svg
layout: provider
modified: '2026-07-19'
name: Jaipur Robotics
nav: Providers
network: true
overview: 'Jaipur Robotics is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Computer Vision, Robotics, Waste-to-Energy, and Artificial Intelligence.


  Jaipur Robotics'' developer surface includes engineering blog, support, and 9 more developer resources.'
random_paper: 5
score:
  band: minimal
  composite: 10.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.05
      facet: regulatory
      mean: 13.2
      score: 13.5
      weight: 0.15
    base: 10.9
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 10.95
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
    developer_ergonomics: 7.0
    discoverability: 48.2
    operational_transparency: 0.0
  previous_composite: 10.9
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Energy & Utilities
    regime_id: energy_utilities
    score: 13.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/jaipur-robotics/jaipur-robotics-2026-08-07T170949.png
security:
- kind: domain-security
  name: Jaipur Robotics Domain Security
  slug: jaipur-robotics-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Jaipur Robotics Vulnerability Disclosure
  slug: jaipur-robotics-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: jaipur-robotics
tags:
- Company
- Computer Vision
- Robotics
- Waste-to-Energy
- Artificial Intelligence
- Deep Learning
- Sustainability
- Energy
website: https://jaipurrobotics.com/
---
