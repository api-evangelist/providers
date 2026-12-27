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
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 14.5
  scored_at: '2026-12-26'
api_count: 2
apis:
- description: Programmatic access to UserTapes session replay via MCP JSON-RPC as documented on the developer portal.
  name: UserTapes MCP API
  slug: usertapes-mcp-api
- description: UserTapes API as documented publicly. Contract generated from the documentation by API Evangelist (2026-11-27); not the provider's own document.
  name: UserTapes API
  slug: usertapes-com-api
artifact_total: 6
common:
- group: design
  href: https://artifacts.apis.io/usertapes-com/rules/usertapes-com-rules.yml
  title: ''
  type: Spectral
  url: rules/usertapes-com-rules.yml
- group: design
  href: https://artifacts.apis.io/usertapes-com/json-ld/usertapes-com-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/usertapes-com-context.jsonld
- group: design
  href: https://artifacts.apis.io/usertapes-com/vocabulary/usertapes-com-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/usertapes-com-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/usertapes-com/data-model/usertapes-com-data-model.yml
  title: ''
  type: DataModel
  url: data-model/usertapes-com-data-model.yml
- group: design
  href: https://artifacts.apis.io/usertapes-com/conformance/usertapes-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/usertapes-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/usertapes-com/llms/usertapes-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/usertapes-com-llms.txt
- group: other
  href: https://artifacts.apis.io/usertapes-com/hosts/usertapes-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/usertapes-com-hosts.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://usertapes.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://usertapes.com/privacy
- group: start
  title: ''
  type: DeveloperPortal
  url: https://usertapes.com/session-replay-for/developers
- group: start
  title: ''
  type: GettingStarted
  url: https://usertapes.com/session-replay-for/saas-onboarding
- group: auth
  href: https://artifacts.apis.io/usertapes-com/security/usertapes-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/usertapes-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://usertapes.com/
- group: docs
  title: ''
  type: APIReference
  url: https://usertapes.com/docs/mcp
- group: company
  title: ''
  type: Blog
  url: https://usertapes.com/blog
coverage:
  detail: the company serves an API surface but requires credentials before any description of it can be read
  evidence:
  - status: 401
    url: https://usertapes.com/mcp
  - status: 200
    url: https://usertapes.com/
  reason: partner-login
  state: gated
created: '2026-11-27'
description: UserTapes provides session replay technology that turns every user interaction on a website into video recordings and markdown transcripts. Their platform enables teams to see exactly what users did, spot problems, and generate AI‑driven insights. Features include real‑time session capture, AI chat integration, alerting, privacy‑first cookieless tracking, and a simple MCP JSON‑RPC endpoint for programmatic access. UserTapes aims to help product, support, and engineering teams improve user experience and reduce friction.
image: https://usertapes.com/icon.png
json_schemas:
- name: PostCartUpdateJsResponse
  property_count: 1
  slug: usertapes-com-post-cart-update-js-response
jsonld:
- class_count: 1
  name: Usertapes Com Context
  property_count: 1
  slug: usertapes-com-context
layout: provider
modified: '2026-11-27'
name: UserTapes
nav: Providers
network: true
overview: 'UserTapes is listed with 2 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Session Replay, AI Integration, Analytics, Privacy, and Monitoring.


  The UserTapes catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  UserTapes'' developer surface includes getting-started guide, API reference, engineering blog, and 12 more developer resources.'
random_paper: 32
rules:
- authorship: generated
  effective_rule_count: 66
  extends:
  - spectral:oas
  name: UserTapes API Rules
  rule_count: 25
  severity_counts:
    error: 23
    hint: 0
    info: 1
    warn: 1
  slug: usertapes-com-rules
score:
  band: emerging
  composite: 23.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.12
      facet: regulatory
      mean: 15.1
      score: 14.3
      weight: 0.15
    base: 23.11
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 22.99
  coverage:
    artifact_dirs: 18
    catalog_earned: 48.2
    catalog_earned_first_party: 0.0
    catalog_gap: 66.9
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 17.0
    contract_governance: 22.0
    contract_quality: 18.4
    developer_ergonomics: 30.2
    discoverability: 64.3
    operational_transparency: 0.0
  previous_composite: 23.0
  provenance:
    conformance: derived
    contracts:
      callable: 0.0
      derived: 1
      marker_coverage: 100.0
      total: 1
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 14.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: UserTapes Domain Security
  slug: usertapes-com-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: usertapes-com
tags:
- Session Replay
- AI Integration
- Analytics
- Privacy
- Monitoring
website: https://usertapes.com/
---
