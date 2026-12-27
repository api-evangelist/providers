---
access_model:
  confidence: high
  label: Paid
  onboarding: unknown
  pricing: paid
  public: false
  source:
  - plans
  - authentication
  - rate-limits
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: false
    agentic_commerce: false
    auth_clarity: bearer
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: documented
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
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 22.4
  scored_at: '2026-12-26'
api_count: 2
apis:
- baseURL: https://api.sid-1.com/v1
  baseurl_source: declared
  description: The first-party SID API serves the SID-2 agentic retrieval model through the OpenAI Responses API (POST /v1/responses) and the legacy SID-1 model through an OpenAI-compatible chat completions endpoint
  name: SID API
  slug: sid-api
- description: SID-2 Swarm runs a team of SID-2 agents that search a customer's data in parallel over a WebSocket connection to the first-party SID API (wss://api.sid-1.com/v1/responses). A swarm starts with one res
  name: SID-2 Swarm API
  slug: sid-2-swarm
artifact_total: 12
common:
- group: operate
  href: https://artifacts.apis.io/sid/rate-limits/sid-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/sid-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/sid/plans/sid-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/sid-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/sid/rules/sid-rules.yml
  title: ''
  type: Spectral
  url: rules/sid-rules.yml
- group: design
  href: https://artifacts.apis.io/sid/json-ld/sid-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/sid-context.jsonld
- group: design
  href: https://artifacts.apis.io/sid/vocabulary/sid-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/sid-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/sid/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/sid/data-model/sid-data-model.yml
  title: ''
  type: DataModel
  url: data-model/sid-data-model.yml
- group: design
  href: https://artifacts.apis.io/sid/conventions/sid-conventions.yml
  title: ''
  type: Conventions
  url: conventions/sid-conventions.yml
- group: auth
  title: ''
  type: Compliance
  url: https://www.sid.ai:443/
- group: auth
  href: https://artifacts.apis.io/sid/authentication/sid-authentication.yml
  title: ''
  type: Authentication
  url: authentication/sid-authentication.yml
- group: design
  href: https://artifacts.apis.io/sid/lifecycle/sid-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/sid-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/sid/errors/sid-error-codes.yml
  title: ''
  type: ErrorCatalog
  url: errors/sid-error-codes.yml
- group: design
  href: https://artifacts.apis.io/sid/conformance/sid-conformance.yml
  title: ''
  type: Conformance
  url: conformance/sid-conformance.yml
- group: agent
  href: https://artifacts.apis.io/sid/llms/sid-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/sid-llms.txt
- group: auth
  href: https://artifacts.apis.io/sid/well-known/sid-platform-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/sid-platform-security.txt
- group: agent
  href: https://artifacts.apis.io/sid/well-known/sid-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/sid-well-known.yml
- group: other
  href: https://artifacts.apis.io/sid/hosts/sid-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/sid-hosts.yml
- group: build
  href: https://artifacts.apis.io/sid/integrations/sid-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/sid-integration-edges.yml
- group: build
  href: https://artifacts.apis.io/sid/packages/sid-packages.yml
  title: ''
  type: SDKs
  url: packages/sid-packages.yml
- group: build
  href: https://artifacts.apis.io/sid/packages/sid-packages.yml
  title: ''
  type: Packages
  url: packages/sid-packages.yml
- group: company
  title: ''
  type: Website
  url: https://www.sid.ai
- group: auth
  href: https://artifacts.apis.io/sid/security/sid-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/sid-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/sid/security/sid-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/sid-domain-security.yml
- group: docs
  title: ''
  type: Documentation
  url: https://platform.sid.ai/docs
- group: start
  title: ''
  type: DeveloperPortal
  url: https://platform.sid.ai
- group: start
  title: ''
  type: GettingStarted
  url: https://platform.sid.ai/docs/sid-2/installation
- group: commercial
  title: ''
  type: Pricing
  url: https://www.sid.ai/models
- group: company
  title: ''
  type: Blog
  url: https://www.sid.ai/research
- group: company
  title: ''
  type: BlogRSS
  url: https://www.sid.ai/research/rss.xml
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/sidhq
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.sid.ai/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.sid.ai/privacy
- group: company
  title: ''
  type: Careers
  url: https://www.sid.ai/company
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/sidai
- group: other
  title: ''
  type: X
  url: https://x.com/SID_AI
- group: operate
  title: ''
  type: Support
  url: mailto:support@sid.ai
- group: other
  title: ''
  type: DataSubjectRequest
  url: https://www.sid.ai/privacy
- group: commercial
  title: ''
  type: GlobalPrivacyControl
  url: https://www.sid.ai/privacy
created: '2026-12-23'
description: SID AI (SID Tech Inc, San Francisco and Zurich) is a research lab for search that trains small agentic retrieval models. Its SID-2 model and SID-2 Swarm search a customer's own backend (BM25, vector, filters) through tool calls, reasoning and repeating until they report a ranked list of helpful document IDs. Models are served through the first-party SID API at api.sid-1.com, which speaks the OpenAI Responses and chat completions protocols, as well as on Baseten, SageMaker or self-hosted in a customer VPC, with open-source SDKs for Python, TypeScript and Go.
image: https://www.sid.ai/apple-touch-icon.png
json_schemas:
- name: PostV1ResponsesRequest
  property_count: 10
  slug: sid-post-v1-responses-request
- name: PostV1ResponsesResponse
  property_count: 4
  slug: sid-post-v1-responses-response
jsonld:
- class_count: 2
  name: Sid Context
  property_count: 14
  slug: sid-context
layout: provider
modified: '2026-12-23'
name: SID AI
nav: Providers
network: true
overview: 'SID AI is listed with 2 APIs on the [APIs.io](https://apis.io/) network, including SID API, and 1 more. Tagged areas include Company, Artificial Intelligence, Search, Retrieval, and Agents.


  The SID AI catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  SID AI''s developer surface includes authentication, documentation, getting-started guide, pricing, engineering blog, support, and 32 more developer resources.'
plans:
- name: SID AI Plans Pricing
  plan_count: 3
  slug: sid-plans-pricing
random_paper: 0
rate_limits:
- limit_count: 5
  name: SID AI Rate Limits
  slug: sid-rate-limits
rules:
- authorship: generated
  effective_rule_count: 85
  extends:
  - spectral:oas
  name: SID AI API Rules
  rule_count: 44
  severity_counts:
    error: 42
    hint: 0
    info: 1
    warn: 1
  slug: sid-rules
score:
  band: developing
  composite: 50.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 3.12
      facet: regulatory
      mean: 15.1
      score: 35.9
      weight: 0.15
    base: 47.72
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 50.84
  coverage:
    artifact_dirs: 24
    catalog_earned: 83.8
    catalog_earned_first_party: 24.0
    catalog_gap: 31.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 63.8
    contract_governance: 22.0
    contract_quality: 26.1
    developer_ergonomics: 64.5
    discoverability: 73.2
    operational_transparency: 42.9
  provenance:
    conformance: derived
    contracts:
      callable: 100.0
      derived: 1
      marker_coverage: 100.0
      total: 1
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 35.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: SID AI Authentication
  slug: sid-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: SID AI Domain Security
  slug: sid-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: trust-center
  name: SID AI Trust Center
  slug: sid-trust-center
  summary_line: SOC 2, HIPAA
skill_count: 1
skills:
- name: sid-run-retrieval-episode
  slug: sid-run-retrieval-episode
  url: https://artifacts.apis.io/sid/skills/sid-run-retrieval-episode.md
slug: sid
tags:
- Company
- Artificial Intelligence
- Search
- Retrieval
- Agents
- LLM
- RAG
website: https://www.sid.ai
---
