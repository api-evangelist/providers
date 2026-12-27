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
- group: company
  title: ''
  type: Website
  url: https://www.defendthedominion.com/
- group: company
  title: ''
  type: Blog
  url: https://www.defendthedominion.com/news
- group: company
  title: ''
  type: BlogRSS
  url: https://www.defendthedominion.com/rss.xml
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.defendthedominion.com/privacy
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/Dominion-Dynamics
- group: agent
  href: https://artifacts.apis.io/dominion-dynamics/llms/dominion-dynamics-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/dominion-dynamics-llms.txt
- group: agent
  href: https://artifacts.apis.io/dominion-dynamics/well-known/dominion-dynamics-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/dominion-dynamics-well-known.yml
- group: auth
  href: https://artifacts.apis.io/dominion-dynamics/well-known/dominion-dynamics-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/dominion-dynamics-security.txt
- group: auth
  href: https://artifacts.apis.io/dominion-dynamics/security/dominion-dynamics-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/dominion-dynamics-vulnerability-disclosure.yml
- group: auth
  title: ''
  type: Security
  url: https://www.defendthedominion.com/.well-known/security.txt
- group: auth
  href: https://artifacts.apis.io/dominion-dynamics/security/dominion-dynamics-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/dominion-dynamics-domain-security.yml
- group: other
  href: https://artifacts.apis.io/dominion-dynamics/privacy/dominion-dynamics-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/dominion-dynamics-privacy-policy.yml
created: '2026-07-17'
description: Dominion Dynamics Inc. is a Canadian defence-technology company (Kanata/Ottawa, Ontario) building the autonomy stack for the Arctic and other extreme, infrastructure-constrained operating environments. It develops integrated autonomy, edge sensing, communications, and command-and-control systems for defence, security, and critical infrastructure. Its AuraNet platform is a peer-to-peer sensor mesh that fuses EO/IR/SAR imagery, SIGINT/EW/RF signals, telemetry, and structured reporting into a unified local intelligence stream that interoperates with existing allied C2 architectures, and its Aurion product is an open-source government procurement intelligence platform built on Canadian federal open data. Founded by Anduril alum Eliot Pence, the company raised a $139M CAD Series A (2026) led by Georgian. This profile currently has no public developer/API surface; the entry captures the company identity, security.txt, and llms.txt the company publishes.
image: https://www.defendthedominion.com/og.jpg
layout: provider
modified: '2026-07-18'
name: Dominion Dynamics
nav: Providers
network: true
overview: 'Dominion Dynamics is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Deep Tech, Defense, National Security, and Autonomy.


  Dominion Dynamics'' developer surface includes engineering blog and 11 more developer resources.'
random_paper: 2
score:
  band: minimal
  composite: 10.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.18
      facet: regulatory
      mean: 13.2
      score: 14.4
      weight: 0.15
    base: 9.8
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 9.98
  coverage:
    artifact_dirs: 8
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
    developer_ergonomics: 2.3
    discoverability: 55.4
    operational_transparency: 9.5
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - canada
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - north-america
  previous_composite: 10.0
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Energy & Utilities
    regime_id: energy_utilities
    score: 14.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/dominion-dynamics/dominion-dynamics-2026-07-25T212245.png
security:
- kind: domain-security
  name: Dominion Dynamics Domain Security
  slug: dominion-dynamics-domain-security
  summary_line: TLSv1.3 · HSTS
- kind: vulnerability-disclosure
  name: Dominion Dynamics Vulnerability Disclosure
  slug: dominion-dynamics-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: dominion-dynamics
tags:
- Company
- Deep Tech
- Defense
- National Security
- Autonomy
- Sensing
- Command and Control
- Arctic
- Government
- Canada
- Energy
- IoT
- Automation
- Sustainability
website: https://www.defendthedominion.com/
---
