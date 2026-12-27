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
    markdown_negotiation: true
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
  score: 0.7
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Codyco provides an AI-powered phone reception platform for hotel groups.
  name: Codyco API
  slug: codyco-api
artifact_total: 2
common:
- group: agent
  href: https://artifacts.apis.io/codyco/llms/codyco-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/codyco-llms.txt
- group: other
  href: https://artifacts.apis.io/codyco/hosts/codyco-hosts.yml
  title: ''
  type: Hosts
  url: hosts/codyco-hosts.yml
- group: other
  href: https://artifacts.apis.io/codyco/vendors/codyco-vendors.yml
  title: ''
  type: Vendors
  url: vendors/codyco-vendors.yml
- group: start
  title: ''
  type: Login
  url: https://app.codyco.ai/login
- group: company
  title: ''
  type: Blog
  url: https://www.codyco.ai/blog
- group: auth
  href: https://artifacts.apis.io/codyco/security/codyco-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/codyco-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.codyco.ai/en
coverage:
  checked: '2026-12-14'
  detail: No OpenAPI, AsyncAPI, GraphQL, or other machine‑readable contract could be found on the provider's documented hosts.
  evidence:
  - status: 404
    url: https://api.codyco.ai/openapi.json
  - status: 404
    url: https://www.codyco.ai/openapi.json
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-12-14'
description: Codyco provides an AI-powered phone reception platform for hotel groups, handling missed calls, answering guest questions, and completing room bookings directly within hotel property management systems. Backed by Y Combinator, the service integrates with major PMS platforms such as Oracle OPERA Cloud, Sihot, and Apaleo, offering 24/7 automated support while allowing live transfer when needed. It aims to increase direct bookings, reduce front‑desk workload, and improve guest satisfaction across multiple properties.
image: https://cdn.ploy.ai/81ce677b-f4a1-48fc-b9fa-991b297e3e24/user/05b270d2-story-line.png
layout: provider
modified: '2026-12-14'
name: Codyco
nav: Providers
network: true
overview: 'Codyco is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Artificial Intelligence, Phone, Hospitality, and Automation.


  Codyco''s developer surface includes engineering blog and 6 more developer resources.'
random_paper: 1
score:
  band: minimal
  composite: 7.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.68
      facet: regulatory
      mean: 15.1
      score: 3.9
      weight: 0.15
    base: 9.01
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 7.33
  coverage:
    artifact_dirs: 6
    catalog_earned: 32.0
    catalog_earned_first_party: 0.0
    catalog_gap: 83.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 10.6
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 2.3
    discoverability: 64.3
    operational_transparency: 0.0
  previous_composite: 7.3
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 3.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Codyco Domain Security
  slug: codyco-domain-security
  summary_line: TLSv1.3 · DNSSEC · DMARC
slug: codyco
tags:
- Company
- Artificial Intelligence
- Phone
- Hospitality
- Automation
website: https://www.codyco.ai/en
---
