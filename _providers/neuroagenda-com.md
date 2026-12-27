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
- description: Neuro Agenda provides AI‑assisted personal agenda, reminders and WhatsApp integration.
  name: NeuroAgenda API
  slug: neuroagenda-api
artifact_total: 2
common:
- group: agent
  href: https://artifacts.apis.io/neuroagenda-com/llms/neuroagenda-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/neuroagenda-com-llms.txt
- group: agent
  href: https://artifacts.apis.io/neuroagenda-com/well-known/neuroagenda-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/neuroagenda-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/neuroagenda-com/hosts/neuroagenda-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/neuroagenda-com-hosts.yml
- group: auth
  href: https://artifacts.apis.io/neuroagenda-com/security/neuroagenda-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/neuroagenda-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://neuroagenda.com/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://neuroagenda.com/terminos/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://neuroagenda.com/privacidad/
coverage:
  checked: '2026-11-19'
  detail: No OpenAPI, AsyncAPI, GraphQL, gRPC or WSDL contracts were found on the provider's hosts.
  evidence:
  - status: 404
    url: https://api.neuroagenda.com/openapi.json
  - status: 404
    url: https://api.neuroagenda.com/asyncapi.yaml
  - status: 404
    url: https://api.neuroagenda.com/graphql
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-19'
description: Neuro Agenda is a personal and business agenda platform powered by artificial intelligence. It consolidates contacts, organizations, properties, vehicles, contracts, finances, and communications like WhatsApp and MercadoLibre into a single interface. Users can create reminders, track important dates, and receive AI‑generated suggestions. The service runs in the browser on Android, iPhone, Windows and Mac, offering a progressive‑web‑app experience without requiring downloads. Data is encrypted locally, and the platform does not sell user data or train models with it.
image: https://neuroagenda.com/og-image.png
layout: provider
modified: '2026-11-19'
name: Neuro Agenda
nav: Providers
network: true
overview: Neuro Agenda is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Artificial Intelligence, Productivity, Personal, Business, and Agenda.
random_paper: 5
score:
  band: minimal
  composite: 9.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.15
      facet: regulatory
      mean: 15.1
      score: 14.1
      weight: 0.15
    base: 9.83
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 9.68
  coverage:
    artifact_dirs: 8
    catalog_earned: 32.0
    catalog_earned_first_party: 0.0
    catalog_gap: 83.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 17.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 64.3
    operational_transparency: 0.0
  previous_composite: 9.7
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 14.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Neuro Agenda Domain Security
  slug: neuroagenda-com-domain-security
  summary_line: TLSv1.3 · HSTS
slug: neuroagenda-com
tags:
- Artificial Intelligence
- Productivity
- Personal
- Business
- Agenda
website: https://neuroagenda.com/
---
