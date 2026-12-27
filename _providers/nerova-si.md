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
api_count: 0
artifact_total: 1
common:
- group: agent
  href: https://artifacts.apis.io/nerova-si/llms/nerova-si-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/nerova-si-llms.txt
- group: agent
  href: https://artifacts.apis.io/nerova-si/well-known/nerova-si-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/nerova-si-well-known.yml
- group: other
  href: https://artifacts.apis.io/nerova-si/hosts/nerova-si-hosts.yml
  title: ''
  type: Hosts
  url: hosts/nerova-si-hosts.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://nerova.si/terms
- group: operate
  title: ''
  type: Roadmap
  url: https://nerova.si/roadmap
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://nerova.si/privacy
- group: commercial
  title: ''
  type: Pricing
  url: https://nerova.si/pricing
- group: auth
  href: https://artifacts.apis.io/nerova-si/security/nerova-si-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/nerova-si-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://nerova.si/
coverage:
  checked: '2026-11-19'
  detail: No OpenAPI, AsyncAPI, GraphQL, gRPC, or WSDL spec found on the provider's hosts.
  evidence:
  - status: 404
    url: https://api.nerova.si/openapi.json
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-19'
description: Nerova provides an AI-powered calendar automation platform that helps users schedule, manage, and optimize their meetings and events. Leveraging natural language processing, Nerova can understand user intents, suggest optimal times, handle rescheduling, and integrate with popular calendar services. The solution aims to reduce the friction of coordinating across teams, improve productivity, and ensure that calendar data remains secure and private. Nerova’s suite includes companion tools such as booking connectors, mobile SDKs, and web widgets, catering to both individual users and enterprise deployments.
layout: provider
modified: '2026-11-19'
name: Nerova
nav: Providers
network: true
overview: 'Nerova is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Artificial Intelligence, Calendar, Automation, Productivity, and Scheduling.


  Nerova''s developer surface includes pricing and 8 more developer resources.'
random_paper: 36
score:
  band: minimal
  composite: 10.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.45
      facet: regulatory
      mean: 15.1
      score: 12.1
      weight: 0.15
    base: 10.9
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 10.45
  coverage:
    artifact_dirs: 8
    catalog_earned: 25.0
    catalog_earned_first_party: 0.0
    catalog_gap: 90.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 25.5
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 51.8
    operational_transparency: 4.8
  previous_composite: 10.5
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 12.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Nerova Domain Security
  slug: nerova-si-domain-security
  summary_line: TLSv1.3
slug: nerova-si
tags:
- Artificial Intelligence
- Calendar
- Automation
- Productivity
- Scheduling
website: https://nerova.si/
---
