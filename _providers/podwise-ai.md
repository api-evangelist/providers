---
access_model:
  confidence: medium
  gated: none
  gated_source:
  - onboarding
  label: Freemium (free trial) · Self-serve signup
  onboarding: self-serve
  pricing: freemium
  public: false
  source:
  - plans
  - authentication
  - security
  trial: true
  try_now: true
agent_readiness:
  band: agent-ready
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: false
    agentic_commerce: false
    auth_clarity: served
    cli: half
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
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 33.3
  scored_at: '2026-12-26'
api_count: 2
apis:
- description: Podwise provides AI-powered podcast summarization APIs as documented in their developer docs.
  name: Podwise API
  slug: podwise-api
- baseURL: https://app.podwise.ai
  baseurl_source: declared
  description: 'Podwise API as documented publicly: 12 operations. Contract generated from the documentation by API Evangelist (2026-11-21); not the provider''s own document.'
  name: Podwise API
  slug: podwise-ai-api
artifact_total: 13
common:
- group: commercial
  href: https://artifacts.apis.io/podwise-ai/plans/podwise-ai-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/podwise-ai-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/podwise-ai/rules/podwise-ai-rules.yml
  title: ''
  type: Spectral
  url: rules/podwise-ai-rules.yml
- group: design
  href: https://artifacts.apis.io/podwise-ai/json-ld/podwise-ai-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/podwise-ai-context.jsonld
- group: design
  href: https://artifacts.apis.io/podwise-ai/vocabulary/podwise-ai-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/podwise-ai-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/podwise-ai/data-model/podwise-ai-data-model.yml
  title: ''
  type: DataModel
  url: data-model/podwise-ai-data-model.yml
- group: build
  href: https://artifacts.apis.io/podwise-ai/cli/podwise-ai-cli.yml
  title: ''
  type: CLI
  url: cli/podwise-ai-cli.yml
- group: auth
  href: https://artifacts.apis.io/podwise-ai/authentication/podwise-ai-authentication.yml
  title: ''
  type: Authentication
  url: authentication/podwise-ai-authentication.yml
- group: design
  href: https://artifacts.apis.io/podwise-ai/conformance/podwise-ai-conformance.yml
  title: ''
  type: Conformance
  url: conformance/podwise-ai-conformance.yml
- group: agent
  href: https://artifacts.apis.io/podwise-ai/llms/podwise-ai-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/podwise-ai-llms.txt
- group: agent
  href: https://artifacts.apis.io/podwise-ai/well-known/podwise-ai-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/podwise-ai-well-known.yml
- group: other
  href: https://artifacts.apis.io/podwise-ai/hosts/podwise-ai-hosts.yml
  title: ''
  type: Hosts
  url: hosts/podwise-ai-hosts.yml
- group: other
  href: https://artifacts.apis.io/podwise-ai/vendors/podwise-ai-vendors.yml
  title: ''
  type: Vendors
  url: vendors/podwise-ai-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://podwise.ai/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://podwise.ai/privacy
- group: commercial
  title: ''
  type: Pricing
  url: https://podwise.ai/pricing
- group: start
  title: ''
  type: Login
  url: https://app.podwise.ai/signin
- group: operate
  title: ''
  type: ChangeLog
  url: https://podwise.ai/changelog
- group: company
  title: ''
  type: Blog
  url: https://podwise.ai/blog
- group: start
  title: ''
  type: GettingStarted
  url: https://podwise.ai/docs/quickstart
- group: docs
  title: ''
  type: Documentation
  url: https://docs.podwise.ai/
- group: auth
  href: https://artifacts.apis.io/podwise-ai/security/podwise-ai-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/podwise-ai-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://podwise.ai/
coverage:
  checked: '2026-11-21'
  detail: Provider docs are public but no OpenAPI, AsyncAPI, GraphQL, gRPC, or WSDL contracts were found.
  evidence:
  - status: 200
    url: https://podwise.ai/docs
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-21'
description: Podwise offers an AI‑powered podcast application that converts episodes into summaries, transcripts, mind maps, and translations. It lets users ask questions of episode content and export notes to tools such as Notion, Readwise, Obsidian, and Logseq. The service targets podcast listeners, students, creators, and professionals who want to turn listening into searchable, reusable knowledge.
image: https://podwise.ai/og.png
json_schemas:
- name: GetApiOpenV1MeResponse
  property_count: 5
  slug: podwise-ai-get-api-open-v1-me-response
- name: GetApiOpenV1UserPodcastsFollowedResponse
  property_count: 13
  slug: podwise-ai-get-api-open-v1-user-podcasts-followed-response
- name: PostApiEntV1EpisodesProcessRequest
  property_count: 3
  slug: podwise-ai-post-api-ent-v1-episodes-process-request
- name: PostApiEntV1EpisodesTranslateRequest
  property_count: 2
  slug: podwise-ai-post-api-ent-v1-episodes-translate-request
- name: PostApiEntV1EpisodesTranslateResponse
  property_count: 3
  slug: podwise-ai-post-api-ent-v1-episodes-translate-response
- name: PostApiOpenV1AskResponse
  property_count: 18
  slug: podwise-ai-post-api-open-v1-ask-response
jsonld:
- class_count: 9
  name: Podwise Ai Context
  property_count: 31
  slug: podwise-ai-context
layout: provider
modified: '2026-11-21'
name: Podwise
nav: Providers
network: true
overview: 'Podwise is listed with 2 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Artificial Intelligence, Podcasts, Summarization, and Transcripts.


  The Podwise catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Podwise''s developer surface includes CLI, authentication, pricing, changelog, engineering blog, getting-started guide, documentation, and 15 more developer resources.'
plans:
- name: Podwise Plans Pricing
  plan_count: 2
  slug: podwise-ai-plans-pricing
random_paper: 10
rules:
- authorship: generated
  effective_rule_count: 86
  extends:
  - spectral:oas
  name: Podwise API Rules
  rule_count: 45
  severity_counts:
    error: 43
    hint: 0
    info: 1
    warn: 1
  slug: podwise-ai-rules
score:
  band: thin
  composite: 38.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.66
      facet: regulatory
      mean: 15.1
      score: 19.5
      weight: 0.15
    base: 37.63
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 38.29
  coverage:
    artifact_dirs: 20
    catalog_earned: 65.8
    catalog_earned_first_party: 8.0
    catalog_gap: 49.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 53.2
    contract_governance: 22.0
    contract_quality: 28.9
    developer_ergonomics: 44.2
    discoverability: 64.3
    operational_transparency: 14.3
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 38.3
  provenance:
    conformance: derived
    contracts:
      callable: 100.0
      derived: 2
      marker_coverage: 100.0
      total: 2
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 19.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: Podwise Authentication
  slug: podwise-ai-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: Podwise Domain Security
  slug: podwise-ai-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: podwise-ai
tags:
- Company
- Artificial Intelligence
- Podcasts
- Summarization
- Transcripts
website: https://podwise.ai/
---
