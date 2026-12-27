---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - authentication
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: bearer
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: verified
    event_surface_described: false
    idempotency: false
    markdown_negotiation: true
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: partial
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
  score: 26.7
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 8
  human_in_the_loop: 0
  name: Scoopkit Agentic Access
  operation_count: 28
  slug: scoopkit-dev-agentic-access
  summary_line: 28 operations · 8 acting
api_count: 1
apis:
- baseURL: https://api.scoopkit.dev
  baseurl_source: declared
  description: Magic-link self-serve keys
  name: Scoopkit Auth API
  slug: scoopkit-dev-auth-api
- baseURL: https://api.scoopkit.dev
  baseurl_source: declared
  description: The demo API from Scoopkit — 1 operation(s) for demo.
  name: Scoopkit Demo API
  slug: scoopkit-dev-demo-api
- baseURL: https://api.scoopkit.dev
  baseurl_source: declared
  description: List and fetch published events
  name: Scoopkit Events API
  slug: scoopkit-dev-events-api
- baseURL: https://api.scoopkit.dev
  baseurl_source: declared
  description: Liveness and dependency checks
  name: Scoopkit Health API
  slug: scoopkit-dev-health-api
- baseURL: https://api.scoopkit.dev
  baseurl_source: declared
  description: Semantic search (Pro+)
  name: Scoopkit Search API
  slug: scoopkit-dev-search-api
- baseURL: https://api.scoopkit.dev
  baseurl_source: declared
  description: Public taxonomy (no API key)
  name: Scoopkit Taxonomy API
  slug: scoopkit-dev-taxonomy-api
- baseURL: https://api.scoopkit.dev
  baseurl_source: declared
  description: Webhook subscriptions (Pro+)
  name: Scoopkit Webhooks API
  slug: scoopkit-dev-webhooks-api
artifact_total: 19
common:
- group: other
  href: https://artifacts.apis.io/scoopkit-dev/capabilities/scoopkit-dev-capability-edges.yml
  title: Scoopkit Business Capability Map
  type: CapabilityMap
  url: capabilities/scoopkit-dev-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/scoopkit-dev/agentic-access/scoopkit-dev-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/scoopkit-dev-agentic-access.yml
- group: design
  href: https://artifacts.apis.io/scoopkit-dev/rules/scoopkit-dev-rules.yml
  title: ''
  type: Spectral
  url: rules/scoopkit-dev-rules.yml
- group: design
  href: https://artifacts.apis.io/scoopkit-dev/json-ld/scoopkit-dev-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/scoopkit-dev-context.jsonld
- group: design
  href: https://artifacts.apis.io/scoopkit-dev/vocabulary/scoopkit-dev-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/scoopkit-dev-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/scoopkit-dev/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/scoopkit-dev/data-model/scoopkit-dev-data-model.yml
  title: ''
  type: DataModel
  url: data-model/scoopkit-dev-data-model.yml
- group: design
  href: https://artifacts.apis.io/scoopkit-dev/errors/scoopkit-dev-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/scoopkit-dev-problem-types.yml
- group: design
  href: https://artifacts.apis.io/scoopkit-dev/conformance/scoopkit-dev-conformance.yml
  title: ''
  type: Conformance
  url: conformance/scoopkit-dev-conformance.yml
- group: agent
  href: https://artifacts.apis.io/scoopkit-dev/llms/scoopkit-dev-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/scoopkit-dev-llms.txt
- group: other
  href: https://artifacts.apis.io/scoopkit-dev/hosts/scoopkit-dev-hosts.yml
  title: ''
  type: Hosts
  url: hosts/scoopkit-dev-hosts.yml
- group: other
  href: https://artifacts.apis.io/scoopkit-dev/vendors/scoopkit-dev-vendors.yml
  title: ''
  type: Vendors
  url: vendors/scoopkit-dev-vendors.yml
- group: auth
  href: https://artifacts.apis.io/scoopkit-dev/authentication/scoopkit-dev-authentication.yml
  title: ''
  type: Authentication
  url: authentication/scoopkit-dev-authentication.yml
- group: auth
  href: https://artifacts.apis.io/scoopkit-dev/security/scoopkit-dev-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/scoopkit-dev-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://scoopkit.dev/
- group: company
  title: ''
  type: Blog
  url: https://scoopkit.dev/blog
- group: docs
  title: ''
  type: Documentation
  url: https://api.scoopkit.dev/docs
- group: docs
  title: ''
  type: APIReference
  url: https://api.scoopkit.dev/openapi.json
- group: start
  title: ''
  type: GettingStarted
  url: https://scoopkit.dev/start
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://scoopkit.dev/privacy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://scoopkit.dev/terms
created: '2026-11-23'
description: Scoopkit provides an AI news API that clusters countless headlines into a single structured event. It offers a REST interface with magic‑link email authentication, a simple API key header, and a free tier of 100 requests per day with a 45‑day archive. The service focuses on event‑centric data rather than raw articles, enabling developers to integrate AI‑industry news efficiently. Documentation, a Swagger UI, and an MCP server for AI agents are publicly available.
image: https://scoopkit.dev/og-image.png
json_schemas:
- name: DemoEventListResponse
  property_count: 3
  slug: scoopkit-dev-demo-event-list-response
- name: EventListResponse
  property_count: 3
  slug: scoopkit-dev-event-list-response
- name: MagicLinkAccepted
  property_count: 3
  slug: scoopkit-dev-magic-link-accepted
- name: SearchListResponse
  property_count: 3
  slug: scoopkit-dev-search-list-response
- name: VerifyConfirmResult
  property_count: 5
  slug: scoopkit-dev-verify-confirm-result
- name: WebhookCreate
  property_count: 2
  slug: scoopkit-dev-webhook-create
jsonld:
- class_count: 27
  name: Scoopkit Dev Context
  property_count: 66
  slug: scoopkit-dev-context
layout: provider
modified: '2026-11-23'
name: Scoopkit
nav: Providers
network: true
overview: 'Scoopkit publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 7 APIs, including Auth API, Demo API, Events API, and 4 more. Tagged areas include Artificial Intelligence, News, Event, and Open Source.


  The Scoopkit catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Scoopkit''s developer surface includes authentication, engineering blog, documentation, API reference, getting-started guide, and 16 more developer resources.'
random_paper: 0
rules:
- authorship: generated
  effective_rule_count: 103
  extends:
  - spectral:oas
  name: Scoopkit API Rules
  rule_count: 62
  severity_counts:
    error: 54
    hint: 0
    info: 2
    warn: 6
  slug: scoopkit-dev-rules
score:
  band: developing
  composite: 39.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.34
      facet: regulatory
      mean: 15.1
      score: 17.4
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 39.71
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 39.35
  coverage:
    artifact_dirs: 24
    catalog_earned: 57.8
    catalog_earned_first_party: 0.0
    catalog_gap: 57.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 17.0
    contract_governance: 22.0
    contract_quality: 70.5
    developer_ergonomics: 48.1
    discoverability: 64.3
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 39.4
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 7
    mcp: unknown
    skills: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 17.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
security:
- kind: authentication
  name: Scoopkit Authentication
  slug: scoopkit-dev-authentication
  summary_line: apiKey · 1 scheme
- kind: domain-security
  name: Scoopkit Domain Security
  slug: scoopkit-dev-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 1
skills:
- name: demo
  slug: scoopkit-dev-demo
  url: https://artifacts.apis.io/scoopkit-dev/skills/scoopkit-dev-demo.md
slug: scoopkit-dev
tags:
- Artificial Intelligence
- News
- Event
- Open Source
website: https://scoopkit.dev/
---
