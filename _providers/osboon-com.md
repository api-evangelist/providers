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
    auth_clarity: served
    cli: na
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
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
    well_known_catalog: false
  schema_version: '0.2'
  score: 18.3
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Public API documented on the Osboon website, but no machine‑readable contract (OpenAPI/AsyncAPI/GraphQL) was found.
  name: Osboon API
  slug: osboon-api
artifact_total: 3
common:
- group: agent
  href: https://artifacts.apis.io/osboon-com/llms/osboon-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/osboon-com-llms.txt
- group: agent
  href: https://artifacts.apis.io/osboon-com/well-known/osboon-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/osboon-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/osboon-com/hosts/osboon-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/osboon-com-hosts.yml
- group: start
  title: ''
  type: Login
  url: https://osboon.com/login/
- group: auth
  href: https://artifacts.apis.io/osboon-com/security/osboon-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/osboon-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://osboon.com/
coverage:
  checked: '2026-11-20'
  detail: No OpenAPI, AsyncAPI, GraphQL, gRPC, or WSDL contract could be located despite public documentation pages.
  evidence:
  - status: 0
    url: https://api.osboon.com/openapi.json
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-20'
description: Osboon is a free Business Platform offering users a personal profile, network, notifications, links, digital business cards, and CVs in multiple languages. It aims to provide a comprehensive online presence tool for professionals, enabling easy sharing and management of personal and business information across the web.
image: https://osboon.com/static/osboon/icons/og-image.png
layout: provider
mcp_servers:
- description: ''
  name: Osboon MCP Server
  slug: osboon-com-mcp-yml
modified: '2026-11-20'
name: Osboon
nav: Providers
network: true
overview: Osboon is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Business Platform, Free, Profiles, Networking, and Multilingual.
random_paper: 20
score:
  band: minimal
  composite: 7.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.1
      facet: regulatory
      mean: 15.1
      score: 7.8
      weight: 0.15
    base: 8.55
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 7.46
  coverage:
    artifact_dirs: 9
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
    developer_ergonomics: 0.0
    discoverability: 64.3
    operational_transparency: 0.0
  previous_composite: 7.5
  provenance:
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 7.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Osboon Domain Security
  slug: osboon-com-domain-security
  summary_line: TLSv1.3 · HSTS
slug: osboon-com
tags:
- Business Platform
- Free
- Profiles
- Networking
- Multilingual
website: https://osboon.com/
---
