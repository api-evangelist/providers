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
    mcp_server: false
    mcp_tool_quality: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: na
    oss_agent_tooling: na
    pagination_ratio: na
    protected_resource_metadata: false
    rate_limit_signal: false
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 0.0
  scored_at: '2026-12-12'
api_count: 0
artifact_total: 2
common:
- group: company
  title: ''
  type: Blog
  url: https://neuralink.com/updates/
- group: company
  title: ''
  type: Website
  url: https://neuralink.com
- group: agent
  href: https://artifacts.apis.io/neuralink/well-known/neuralink-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/neuralink-well-known.yml
- group: auth
  href: https://artifacts.apis.io/neuralink/well-known/neuralink-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/neuralink-security.txt
- group: auth
  href: https://artifacts.apis.io/neuralink/security/neuralink-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/neuralink-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/neuralink/security/neuralink-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/neuralink-vulnerability-disclosure.yml
- group: auth
  title: ''
  type: Security
  url: https://neuralink.com/vulnerability-disclosure/
created: '2026-07-17'
description: Neuralink is a neurotechnology company pioneering implantable brain-computer interfaces (BCIs) intended to restore autonomy to people with unmet medical needs and, longer term, to expand human capability. Its flagship device, the N1 Implant, is a surgically embedded array of thin, flexible threads placed by a purpose-built surgical robot to record and stimulate neural activity, paired with an app that lets users control external devices. Neuralink is a frontier-tech company backed by Craft Ventures, Founders Fund, GV and Lightspeed Venture Partners. It publishes no public developer API, SDK, or developer portal; its only public machine-readable surfaces are a security.txt vulnerability-disclosure record and standard web/DNS security posture. This profile was surfaced from VC portfolio data and enriched with real probed security artifacts.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/neuralink.png
layout: provider
modified: '2026-10-06'
name: Neuralink
nav: Providers
network: true
overview: 'Neuralink is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Frontier Tech, Brain-Computer Interface, Neurotechnology, and Medical Devices.


  Neuralink''s developer surface includes engineering blog and 6 more developer resources.'
random_paper: 17
score:
  band: minimal
  composite: 6.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.4
      facet: regulatory
      mean: 12.1
      score: 9.4
      weight: 0.15
    base: 6.52
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 6.11
  coverage:
    artifact_dirs: 7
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
    developer_ergonomics: 2.3
    discoverability: 48.2
    operational_transparency: 9.5
  previous_composite: 6.1
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 9.4
  schema_version: 0.35.0
  scored_at: '2026-12-12'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/neuralink/neuralink-2026-08-07T185020.png
security:
- kind: domain-security
  name: Neuralink Domain Security
  slug: neuralink-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Neuralink Vulnerability Disclosure
  slug: neuralink-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: neuralink
tags:
- Company
- Frontier Tech
- Brain-Computer Interface
- Neurotechnology
- Medical Devices
- Neuroscience
- Implantable Devices
website: https://neuralink.com
---
