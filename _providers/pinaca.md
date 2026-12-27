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
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 2.5
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 3
common:
- group: other
  href: https://artifacts.apis.io/pinaca/hosts/pinaca-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/pinaca-hosts.yml
- group: auth
  href: https://artifacts.apis.io/pinaca/security/pinaca-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/pinaca-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://pinaca.org/
- group: company
  title: ''
  type: Blog
  url: https://blog.pinaca.org/
- group: company
  title: ''
  type: Careers
  url: https://careers.pinaca.org/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://careers.pinaca.org/privacy/candidates
- group: other
  title: ''
  type: DataSubjectRequest
  url: https://careers.pinaca.org/privacy/candidates
coverage:
  checked: '2026-12-23'
  detail: Pinaca's own hosts (pinaca.org, blog.pinaca.org, careers.pinaca.org) publish no developer docs, API reference or contract, and its first initiative VogicAI only lists "APIs and SDKs" as an integration category behind a Request a Demo form with no public reference.
  evidence:
  - status: 200
    url: https://pinaca.org/
  - status: 200
    url: https://www.vogic.ai/platform
  - status: 404
    url: https://vogic.ai/docs
  reason: no-developer-program
  state: none
created: '2026-12-23'
description: Pinaca (Pinaca Labs Private Limited, Gurugram, India) is building India's Spatial AI Layer, a sovereign intelligence layer over cameras, drones, radars and sensors for defense, cities and critical infrastructure, deployed at the edge, on-premise or air-gapped. Its first initiative is VogicAI (vogic.ai), a physical AI platform for real-time video intelligence and natural-language video search. Backed by Crane Venture Partners. No public developer documentation or API reference is published; VogicAI lists API and SDK integrations available on request.
layout: provider
modified: '2026-12-23'
name: Pinaca
nav: Providers
network: true
overview: 'Pinaca is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Artificial Intelligence, Computer Vision, Defense, and Spatial Intelligence.


  Pinaca''s developer surface includes engineering blog and 6 more developer resources.'
plans:
- name: Pinaca Plans Pricing
  plan_count: 0
  slug: pinaca-plans-pricing
random_paper: 20
rate_limits:
- limit_count: 0
  name: Pinaca Rate Limits
  slug: pinaca-rate-limits
score:
  band: minimal
  composite: 5.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.76
      facet: regulatory
      mean: 15.1
      score: 10.0
      weight: 0.15
    base: 6.62
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 5.86
  coverage:
    artifact_dirs: 9
    catalog_earned: 25.0
    catalog_earned_first_party: 0.0
    catalog_gap: 90.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 8.5
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 2.3
    discoverability: 44.6
    operational_transparency: 0.0
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 10.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Pinaca Domain Security
  slug: pinaca-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
slug: pinaca
tags:
- Company
- Artificial Intelligence
- Computer Vision
- Defense
- Spatial Intelligence
- Video Analytics
- India
website: https://pinaca.org/
---
