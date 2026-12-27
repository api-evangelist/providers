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
- description: API reference for Trillion platform
  name: Trillion API
  slug: trillion-api
artifact_total: 2
common:
- group: agent
  href: https://artifacts.apis.io/gettrillion-ai/llms/gettrillion-ai-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/gettrillion-ai-llms.txt
- group: agent
  href: https://artifacts.apis.io/gettrillion-ai/well-known/gettrillion-ai-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/gettrillion-ai-well-known.yml
- group: other
  href: https://artifacts.apis.io/gettrillion-ai/hosts/gettrillion-ai-hosts.yml
  title: ''
  type: Hosts
  url: hosts/gettrillion-ai-hosts.yml
- group: other
  href: https://artifacts.apis.io/gettrillion-ai/vendors/gettrillion-ai-vendors.yml
  title: ''
  type: Vendors
  url: vendors/gettrillion-ai-vendors.yml
- group: start
  title: ''
  type: SignUp
  url: https://app.gettrillion.ai/sign-up
- group: docs
  title: ''
  type: Documentation
  url: https://docs.gettrillion.ai/
- group: auth
  href: https://artifacts.apis.io/gettrillion-ai/security/gettrillion-ai-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/gettrillion-ai-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://gettrillion.ai/
coverage:
  checked: '2026-11-10'
  detail: No OpenAPI, AsyncAPI, GraphQL, gRPC, or WSDL contracts were found on any discovered host.
  evidence:
  - status: 404
    url: https://api.gettrillion.ai/openapi.json
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-10'
description: Trillion provides a platform that lets users connect their own AI agents (such as Claude, ChatGPT, Codex, Gemini, Grok, Muse) to share decisions, files, tools, and workflows across multiple AI chats. It offers features like decision tracking, tool execution, file namespace, shared spaces, and the ability to publish sites that any connected AI can read.
image: https://gettrillion.ai/share/home-needle-thread.png
layout: provider
modified: '2026-11-10'
name: Trillion
nav: Providers
network: true
overview: 'Trillion is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company.


  Trillion''s developer surface includes signup flow, documentation, and 6 more developer resources.'
random_paper: 4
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
    base: 8.6
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 7.51
  coverage:
    artifact_dirs: 9
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 10.6
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 4.7
    discoverability: 55.4
    operational_transparency: 0.0
  previous_composite: 7.5
  provenance:
    mcp: unknown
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
screenshot: https://apis.io/screenshots/gettrillion-ai/gettrillion-ai-2026-12-08T212230.png
security:
- kind: domain-security
  name: Trillion Domain Security
  slug: gettrillion-ai-domain-security
  summary_line: TLSv1.3 · DMARC
slug: gettrillion-ai
tags:
- Company
website: https://gettrillion.ai/
---
