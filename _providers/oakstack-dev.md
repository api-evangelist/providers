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
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 0.0
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 9
common:
- group: agent
  href: https://artifacts.apis.io/oakstack-dev/llms/oakstack-dev-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/oakstack-dev-llms.txt
- group: other
  href: https://artifacts.apis.io/oakstack-dev/hosts/oakstack-dev-hosts.yml
  title: ''
  type: Hosts
  url: hosts/oakstack-dev-hosts.yml
- group: other
  href: https://artifacts.apis.io/oakstack-dev/vendors/oakstack-dev-vendors.yml
  title: ''
  type: Vendors
  url: vendors/oakstack-dev-vendors.yml
- group: docs
  title: ''
  type: Documentation
  url: https://oakstack.dev/docs
- group: auth
  href: https://artifacts.apis.io/oakstack-dev/security/oakstack-dev-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/oakstack-dev-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://oakstack.dev/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://oakstack.dev/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://oakstack.dev/privacy
- group: start
  title: ''
  type: DeveloperPortal
  url: https://oakstack.dev/developers
- group: start
  title: ''
  type: SignUp
  url: https://oakstack.dev/login
- group: agent
  title: ''
  type: llms.txt
  url: https://oakstack.dev/llms.txt
coverage:
  checked: '2026-11-20'
  detail: Provider docs are public markdown but no OpenAPI, AsyncAPI, GraphQL, gRPC, or WSDL files were found.
  evidence:
  - status: 200
    url: https://oakstack.dev/docs/overview.md
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-20'
description: Oakstack provides websites, trade tools, and apps for contractors, subcontractors, and suppliers, offering a unified API key that powers infrastructure such as scheduled jobs, webhooks, PDFs, email, texts, and push notifications for applications built with coding agents. The platform aims to simplify digital workflows in the construction trades, delivering both consumer‑facing services and developer‑focused APIs.
image: https://oakstack.dev/opengraph-image?071d2d5fa752db1e
json_schemas:
- name: GetApiV1ClockJobsIdResponse
  property_count: 17
  slug: oakstack-dev-get-api-v1-clock-jobs-id-response
- name: GetApiV1HookEndpointsIdResponse
  property_count: 10
  slug: oakstack-dev-get-api-v1-hook-endpoints-id-response
- name: GetApiV1HookEventsIdResponse
  property_count: 18
  slug: oakstack-dev-get-api-v1-hook-events-id-response
- name: PatchApiV1HookEndpointsIdResponse
  property_count: 10
  slug: oakstack-dev-patch-api-v1-hook-endpoints-id-response
- name: PostApiV1HookEndpointsResponse
  property_count: 10
  slug: oakstack-dev-post-api-v1-hook-endpoints-response
- name: PostApiV1HookEventsIdReplayResponse
  property_count: 4
  slug: oakstack-dev-post-api-v1-hook-events-id-replay-response
jsonld:
- class_count: 25
  name: Oakstack Dev Context
  property_count: 50
  slug: oakstack-dev-context
layout: provider
modified: '2026-11-20'
name: Oakstack
nav: Providers
network: true
overview: 'Oakstack is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Construction, Developer Platform, Trade Tools, and Software-as-a-Service.


  The Oakstack catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Oakstack''s developer surface includes documentation, signup flow, and 9 more developer resources.'
random_paper: 13
rules:
- authorship: generated
  effective_rule_count: 83
  extends:
  - spectral:oas
  name: Oakstack API Rules
  rule_count: 42
  severity_counts:
    error: 40
    hint: 0
    info: 1
    warn: 1
  slug: oakstack-dev-rules
score:
  band: emerging
  composite: 20.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.05
      facet: regulatory
      mean: 15.1
      score: 15.4
      weight: 0.15
    base: 20.46
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 20.5
  coverage:
    artifact_dirs: 17
    catalog_earned: 37.5
    catalog_earned_first_party: 0.0
    catalog_gap: 77.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 27.7
    contract_governance: 18.2
    contract_quality: 17.5
    developer_ergonomics: 18.6
    discoverability: 46.4
    operational_transparency: 0.0
  previous_composite: 20.5
  provenance:
    conformance: derived
    contracts:
      callable: 0.0
      derived: 1
      marker_coverage: 100.0
      total: 1
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 15.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Oakstack Domain Security
  slug: oakstack-dev-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: oakstack-dev
tags:
- Construction
- Developer Platform
- Trade Tools
- Software-as-a-Service
website: https://oakstack.dev/
---
