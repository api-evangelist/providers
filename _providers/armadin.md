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
  href: https://artifacts.apis.io/armadin/security/armadin-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/armadin-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.armadin.com
- group: start
  title: ''
  type: Portal
  url: https://www.armadin.com
- group: company
  title: ''
  type: Blog
  url: https://www.armadin.com/blog-posts
- group: auth
  title: ''
  type: TrustCenter
  url: https://trust.armadin.com/
- group: operate
  title: ''
  type: Support
  url: https://www.armadin.com/contact
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/armadin
- group: agent
  href: https://artifacts.apis.io/armadin/llms/armadin-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/armadin-llms.txt
- group: company
  title: ''
  type: About
  url: https://www.armadin.com/company
- group: other
  title: ''
  type: Resources
  url: https://www.armadin.com/resources
- group: other
  href: https://artifacts.apis.io/armadin/compliance/armadin-compliance.yml
  title: ''
  type: Attestations
  url: compliance/armadin-compliance.yml
created: '2026-07-17'
description: Armadin is an AI-native cybersecurity company building the "Ultimate Attacker" — an autonomous, agentic offensive security platform that continuously identifies, proves, and prioritizes exploitable risk across enterprise attack surfaces. Founded in 2025 and launched publicly in March 2026, Armadin is headquartered in San Francisco and was co-founded by Kevin Mandia (founder of Mandiant, former FireEye CEO) alongside former Mandiant and Google Cloud Security leaders. The company pairs agentic AI "attacker swarms" with elite human red teamers to deliver continuous, 24/7 red teaming and prioritized remediation, framed as a response to AI-driven machine-speed "Hyperattacks." Armadin raised $189.9M in combined Seed and Series A funding led by Accel, with Google Ventures, Kleiner Perkins, Menlo Ventures, 8VC, Ballistic Ventures, and In-Q-Tel participating. It is currently a security services and platform company with no public developer API surface.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/armadin.png
layout: provider
modified: '2026-07-18'
name: Armadin
nav: Providers
network: true
overview: 'Armadin is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Security, Cybersecurity, Offensive Security, and Red Teaming.


  Armadin''s developer surface includes developer portal, engineering blog, support, and 8 more developer resources.'
random_paper: 4
score:
  band: minimal
  composite: 8.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.59
      facet: regulatory
      mean: 15.1
      score: 4.5
      weight: 0.15
    base: 10.52
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 8.93
  coverage:
    artifact_dirs: 8
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 10.6
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 14.3
    discoverability: 55.4
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-states
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - north-america
  previous_composite: 8.9
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 4.5
  schema_version: 0.30.0
  scored_at: '2026-11-28'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/armadin/armadin-2026-10-11T180052.png
security:
- kind: domain-security
  name: Armadin Domain Security
  slug: armadin-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
- kind: trust-center
  name: Armadin Trust Center
  slug: armadin-trust-center
  summary_line: trust center published
slug: armadin
tags:
- Company
- Security
- Cybersecurity
- Offensive Security
- Red Teaming
- Artificial Intelligence
- AI Agents
- Penetration Testing
- Attack Surface Management
website: https://www.armadin.com
---
