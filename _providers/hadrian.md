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
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: false
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_server: false
    mcp_tool_quality: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: na
    pagination_ratio: na
    protected_resource_metadata: false
    rate_limit_signal: false
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 0.0
  scored_at: '2026-11-28'
api_count: 0
artifact_total: 2
common:
- group: auth
  href: https://artifacts.apis.io/hadrian/security/hadrian-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/hadrian-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.hadrian.co
- group: company
  title: ''
  type: About
  url: https://www.hadrian.co/about
- group: company
  title: ''
  type: Press
  url: https://www.hadrian.co/press
- group: company
  title: ''
  type: Careers
  url: https://www.hadrian.co/careers
- group: operate
  title: ''
  type: Contact
  url: https://www.hadrian.co/contact
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.hadrian.co/privacy-policy
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/hadrianautomation
- group: other
  href: https://artifacts.apis.io/hadrian/privacy/hadrian-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/hadrian-privacy-policy.yml
created: '2026-05-24'
description: 'Hadrian (Hadrian Automation) is a Los Angeles-area precision-manufacturing company founded in 2020 by Chris Power, building software-driven, AI-powered factories that produce high-tolerance machined components for the aerospace and defense industrial base — including parts for rockets, satellites, jets, drones, and missiles. The company''s core software stack is Opus, described as a full-stack, AI-powered Factory Autonomy platform that interprets legacy engineering designs, automates CNC machining, inspection, tool-path optimization, adaptive programming, scheduling, and quality assurance, and enables new operators to be productive in 30 days or less. Hadrian operates multiple factories — Factory 2 (F2) and Factory X (FX) in Torrance, California, and Factory 3 (F3) in Mesa, Arizona — and offers three commercial models: precision component manufacturing, Manufacturing-as-a-Service (dedicated automation cells for a single customer), and Factories-as-a-Service (turnkey factory
  design and operation). Customers and partners include major aerospace and defense primes such as Lockheed Martin. Hadrian has also launched an additive manufacturing division to expand U.S. defense production capacity. The Opus platform is internal-only — Hadrian sells finished precision parts and factory capacity, not software access — and there is no public developer API, SDK, GitHub organization, or open-source release for Opus or any Hadrian system.'
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/hadrian.png
jsonld:
- class_count: 26
  name: Hadrian Context
  property_count: 14
  slug: hadrian-context
layout: provider
modified: '2026-05-24'
name: Hadrian
nav: Providers
network: true
overview: 'Hadrian is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Manufacturing, Precision Manufacturing, Autonomous Manufacturing, Factory Autonomy, and CNC Machining.


  The Hadrian catalog on APIs.io includes 1 JSON-LD context.'
random_paper: 25
score:
  band: emerging
  composite: 11.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.94
      facet: regulatory
      mean: 15.1
      score: 8.8
      weight: 0.15
    base: 12.65
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 11.7
  coverage:
    artifact_dirs: 9
    catalog_earned: 38.0
    catalog_earned_first_party: 0.0
    catalog_gap: 77.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 12.8
    contract_governance: 0.0
    contract_quality: 17.5
    developer_ergonomics: 0.0
    discoverability: 57.1
    operational_transparency: 0.0
  previous_composite: 11.7
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 8.8
  schema_version: 0.30.0
  scored_at: '2026-11-28'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/hadrian/hadrian-2026-06-20T182510.png
security:
- kind: domain-security
  name: Hadrian Domain Security
  slug: hadrian-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: hadrian
tags:
- Manufacturing
- Precision Manufacturing
- Autonomous Manufacturing
- Factory Autonomy
- CNC Machining
- Aerospace
- Defense
- Industrial Automation
- Robotics
- AI Factory
- Opus Platform
- 3D Printing
- Hardware
website: https://www.hadrian.co
---
