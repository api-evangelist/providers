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
    consent_identity: signal
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: false
    event_surface_described: false
    idempotency: false
    markdown_negotiation: true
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
    well_known_catalog: true
  schema_version: '0.2'
  score: 4.5
  scored_at: '2026-11-28'
api_count: 0
artifact_total: 1
common:
- group: agent
  href: https://artifacts.apis.io/iteratively/llms/iteratively-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/iteratively-llms.txt
- group: auth
  href: https://artifacts.apis.io/iteratively/well-known/iteratively-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/iteratively-security.txt
- group: agent
  href: https://artifacts.apis.io/iteratively/well-known/iteratively-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/iteratively-well-known.yml
- group: other
  href: https://artifacts.apis.io/iteratively/hosts/iteratively-hosts.yml
  title: ''
  type: Hosts
  url: hosts/iteratively-hosts.yml
- group: other
  href: https://artifacts.apis.io/iteratively/vendors/iteratively-vendors.yml
  title: ''
  type: Vendors
  url: vendors/iteratively-vendors.yml
- group: auth
  href: https://artifacts.apis.io/iteratively/security/iteratively-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/iteratively-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.amplitude.com/activation
coverage:
  checked: '2026-10-25'
  detail: No OpenAPI, AsyncAPI, GraphQL, gRPC, or WSDL contracts were found on iteratively.io.
  evidence:
  - status: 404
    url: https://iteratively.io/openapi.json
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-10-24'
description: Iteratively provides a platform for simulation and analysis of autonomous mobility services, focusing on demand‑responsive transport (DRT) and ride‑pooling scenarios. The company publishes research, case studies, and tools to help planners and engineers model MATSim simulations, evaluate performance, and optimize fleet operations for autonomous vehicle deployments. Content includes articles on traffic simulation, autonomous driving, and data‑driven insights for future mobility planning.
layout: provider
modified: '2026-10-24'
name: Iteratively
nav: Providers
network: true
overview: Iteratively is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Technology, Startups, Data, and Mobility.
random_paper: 6
score:
  band: minimal
  composite: 6.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.38
      facet: regulatory
      mean: 15.1
      score: 5.9
      weight: 0.15
    base: 7.49
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 6.11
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
    developer_ergonomics: 0.0
    discoverability: 62.5
    operational_transparency: 9.5
  previous_composite: 6.1
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 5.9
  schema_version: 0.30.0
  scored_at: '2026-11-28'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/iteratively/iteratively-2026-11-03T134057.png
security:
- kind: domain-security
  name: Iteratively Domain Security
  slug: iteratively-domain-security
  summary_line: TLSv1.2 · HSTS · DMARC
slug: iteratively
tags:
- Company
- Technology
- Startups
- Data
- Mobility
- Simulation
- Autonomous-Transport
website: https://www.amplitude.com/activation
---
