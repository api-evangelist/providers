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
- group: start
  title: ''
  type: Login
  url: https://flaimsystems.com/web/login
- group: company
  title: ''
  type: Blog
  url: https://flaimsystems.com/blog
- group: other
  href: https://artifacts.apis.io/flaimsystems/hosts/flaimsystems-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/flaimsystems-hosts.yml
- group: auth
  href: https://artifacts.apis.io/flaimsystems/security/flaimsystems-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/flaimsystems-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://flaimsystems.com
coverage:
  detail: the company's own front door answers a browser with an anti-bot challenge, so nothing behind it is reachable by any reader
  evidence:
  - status: 403
    url: https://equityzen.com/company/flaimsystems
  reason: not-a-software-company
  state: none
created: '2026-12-02'
description: Flaim Systems designs, develops, and deploys immersive technology training systems that use virtual reality and multisensory simulation to replicate real‑world emergency conditions. It provides XR training solutions for firefighters, emergency responders, defense personnel, explosive ordnance disposal teams, and industrial workforces to develop operational readiness and safety skills. The company also offers a web‑based analytics platform, Capture, to record performance and competency data.
image: https://flaimsystems.com/web/image/website/1/logo?unique=c141573
layout: provider
modified: '2026-12-02'
name: Flaimsystems
nav: Providers
network: true
overview: 'Flaimsystems is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Virtual Reality Training, Firefighter Training, Defense Training, Explosive Ordnance Disposal, and Workplace Safety.


  Flaimsystems'' developer surface includes engineering blog and 4 more developer resources.'
random_paper: 33
score:
  band: minimal
  composite: 5.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.93
      facet: regulatory
      mean: 15.1
      score: 2.2
      weight: 0.15
    base: 7.4
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 5.47
  coverage:
    artifact_dirs: 7
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 4.8
  facets:
    access_clarity: 10.6
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 2.3
    discoverability: 48.2
    operational_transparency: 0.0
  previous_composite: 0.7
  provenance:
    mcp: unknown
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
security:
- kind: domain-security
  name: Flaimsystems Domain Security
  slug: flaimsystems-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: flaimsystems
tags:
- Virtual Reality Training
- Firefighter Training
- Defense Training
- Explosive Ordnance Disposal
- Workplace Safety
- XR Training
- Training Analytics
website: https://flaimsystems.com
---
