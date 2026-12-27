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
  band: agent-aware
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
    protected_resource_metadata: verified
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 6.3
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 1
common:
- group: agent
  href: https://artifacts.apis.io/corveus-medical/llms/corveus-medical-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/corveus-medical-llms.txt
- group: agent
  href: https://artifacts.apis.io/corveus-medical/well-known/corveus-medical-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/corveus-medical-well-known.yml
- group: other
  href: https://artifacts.apis.io/corveus-medical/hosts/corveus-medical-hosts.yml
  title: ''
  type: Hosts
  url: hosts/corveus-medical-hosts.yml
- group: other
  href: https://artifacts.apis.io/corveus-medical/vendors/corveus-medical-vendors.yml
  title: ''
  type: Vendors
  url: vendors/corveus-medical-vendors.yml
- group: company
  title: ''
  type: Newsroom
  url: https://www.corveusmedical.com/news
- group: other
  title: ''
  type: Leadership
  url: https://www.corveusmedical.com/team
- group: company
  title: ''
  type: Blog
  url: https://www.corveusmedical.com/blog
- group: auth
  href: https://artifacts.apis.io/corveus-medical/security/corveus-medical-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/corveus-medical-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.corveusmedical.com/
coverage:
  checked: '2026-12-15'
  detail: The main website loads a JavaScript shell with no readable API documentation.
  evidence:
  - status: 200
    url: https://www.corveusmedical.com
  reason: js-rendered-docs
  state: unreadable
created: '2026-12-14'
description: Corveus Medical develops minimally invasive, catheter‑based therapies targeting the neural pathways that drive congestive heart failure. By interrupting pathological autonomic signaling, the company aims to reduce fluid overload, lessen hospitalizations, and improve quality of life for patients with limited treatment options. Backed by Y Combinator, Corveus combines medical expertise with innovative device engineering to address a major unmet need in cardiovascular care.
layout: provider
modified: '2026-12-14'
name: Corveus Medical
nav: Providers
network: true
overview: 'Corveus Medical is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Medical, Device, Heart Failure, and Y Combinator.


  Corveus Medical''s developer surface includes engineering blog and 8 more developer resources.'
random_paper: 19
score:
  band: minimal
  composite: 5.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.31
      facet: regulatory
      mean: 12.1
      score: 3.4
      weight: 0.15
    base: 7.07
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 5.77
  coverage:
    artifact_dirs: 7
    catalog_earned: 25.0
    catalog_earned_first_party: 0.0
    catalog_gap: 90.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 0.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 2.3
    discoverability: 66.1
    operational_transparency: 0.0
  previous_composite: 5.8
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 3.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Corveus Medical Domain Security
  slug: corveus-medical-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: corveus-medical
tags:
- Company
- Medical
- Device
- Heart Failure
- Y Combinator
website: https://www.corveusmedical.com/
---
