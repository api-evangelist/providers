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
- description: API for In Parallel collaborative platform
  name: In Parallel API
  slug: in-parallel-api
artifact_total: 3
common:
- group: auth
  title: ''
  type: Compliance
  url: https://www.in-parallel.ai/
- group: agent
  href: https://artifacts.apis.io/in-parallel-ai/well-known/in-parallel-ai-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/in-parallel-ai-well-known.yml
- group: other
  href: https://artifacts.apis.io/in-parallel-ai/hosts/in-parallel-ai-hosts.yml
  title: ''
  type: Hosts
  url: hosts/in-parallel-ai-hosts.yml
- group: auth
  href: https://artifacts.apis.io/in-parallel-ai/security/in-parallel-ai-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/in-parallel-ai-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/in-parallel-ai/security/in-parallel-ai-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/in-parallel-ai-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://in-parallel.ai/
coverage:
  checked: '2026-11-12'
  detail: No OpenAPI, AsyncAPI, GraphQL, or other machine-readable contract was found on any discovered host.
  evidence:
  - status: 302
    url: https://www.in-parallel.ai/openapi.json
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-12'
description: In Parallel provides a collaborative platform for teams to capture meeting notes, decisions, and shared pages. Leveraging AI assistance, it helps organize discussions, track action items, and maintain a searchable knowledge base for the whole organization. The service aims to streamline teamwork, improve transparency, and accelerate project execution across diverse industries.
image: https://www.in-parallel.ai/images/og-image-932fec7d94ad2f9b3965c39892ab55d7.png?vsn=d
layout: provider
modified: '2026-11-12'
name: In Parallel
nav: Providers
network: true
overview: In Parallel is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Collaboration, Artificial Intelligence, Productivity, Software-as-a-Service, and Teamwork.
random_paper: 32
score:
  band: minimal
  composite: 7.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.38
      facet: regulatory
      mean: 15.1
      score: 12.6
      weight: 0.15
    base: 8.27
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 7.9
  coverage:
    artifact_dirs: 9
    catalog_earned: 32.0
    catalog_earned_first_party: 0.0
    catalog_gap: 83.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 12.8
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 57.1
    operational_transparency: 0.0
  previous_composite: 7.9
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 12.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/in-parallel-ai/in-parallel-ai-2026-12-08T220238.png
security:
- kind: domain-security
  name: In Parallel Domain Security
  slug: in-parallel-ai-domain-security
  summary_line: TLSv1.3 · HSTS
- kind: trust-center
  name: In Parallel Trust Center
  slug: in-parallel-ai-trust-center
  summary_line: SOC 2, ISO 27001
slug: in-parallel-ai
tags:
- Collaboration
- Artificial Intelligence
- Productivity
- Software-as-a-Service
- Teamwork
website: https://in-parallel.ai/
---
