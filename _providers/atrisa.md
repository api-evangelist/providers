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
    consent_identity: signal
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
  score: 1.1
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 1
common:
- group: other
  href: https://artifacts.apis.io/atrisa/hosts/atrisa-hosts.yml
  title: ''
  type: Hosts
  url: hosts/atrisa-hosts.yml
- group: build
  href: https://artifacts.apis.io/atrisa/integrations/atrisa-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/atrisa-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/atrisa/vendors/atrisa-vendors.yml
  title: ''
  type: Vendors
  url: vendors/atrisa-vendors.yml
- group: company
  title: ''
  type: Website
  url: https://atrisa.ai
- group: other
  title: ''
  type: Launch
  url: https://www.ycombinator.com/launches/QdM-atrisa-agents-for-analog-circuit-design
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/112140930
- group: learn
  title: ''
  type: YouTube
  url: https://www.youtube.com/@AtrisaAI
- group: auth
  href: https://artifacts.apis.io/atrisa/security/atrisa-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/atrisa-domain-security.yml
coverage:
  checked: '2026-12-08'
  detail: No OpenAPI, AsyncAPI, GraphQL, or other machine-readable contract found at known hosts.
  evidence:
  - status: no-response
    url: https://api.atrisa.ai/openapi.json
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-07-17'
description: 'Atrisa (formerly Refortifai) is a Y Combinator (P26) startup building AI agents for analog circuit design. The product is a chat-based assistant engineer that lets hardware and analog design teams ask it, in natural language, to create a design, debug a circuit, or run simulations. Atrisa is designed to fit into existing workflows: teams bring their own toolkit, PDKs (process design kits), and design documents, which Atrisa reads, understands, and adopts to produce schematic-level outputs and iterate on analog designs. As an early-stage company it currently ships a hosted web application rather than a public developer API, so this profile captures its identity, domain-security posture, and public surface pending any future API release.'
image: https://atrisa.ai/assets/atrisa-logo-mark.png
layout: provider
modified: '2026-07-18'
name: Atrisa
nav: Providers
network: true
overview: 'Atrisa is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Analog Circuit Design, EDA, Semiconductors, and AI Agents.


  Atrisa''s developer surface includes YouTube channel and 7 more developer resources.'
random_paper: 4
score:
  band: minimal
  composite: 2.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -2.05
      facet: regulatory
      mean: 15.1
      score: 1.4
      weight: 0.15
    base: 4.82
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 2.77
  coverage:
    artifact_dirs: 12
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.1
  facets:
    access_clarity: 0.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 48.2
    operational_transparency: 0.0
  previous_composite: 2.7
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 1.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/atrisa/atrisa-2026-07-25T201621.png
security:
- kind: domain-security
  name: Atrisa Domain Security
  slug: atrisa-domain-security
  summary_line: TLSv1.3 · DMARC
slug: atrisa
tags:
- Company
- Analog Circuit Design
- EDA
- Semiconductors
- AI Agents
- Hardware Design
- Simulation
- Y Combinator
website: https://atrisa.ai
---
