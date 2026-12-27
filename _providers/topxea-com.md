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
  band: agent-ready
  dimensions:
    agent_card: false
    agent_skills: partial
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: bearer
    cli: quarter
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: verified
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: verified
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: false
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
  score: 37.2
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 7
  human_in_the_loop: 0
  name: topxea-com Agentic Access
  operation_count: 11
  slug: topxea-com-agentic-access
  summary_line: 11 operations · 7 acting
api_count: 1
apis:
- baseURL: https://ai.topxea.com
  baseurl_source: declared
  description: 'The Messages API for every text model except Jev, with x-api-key or Authorization: Bearer.'
  name: topxea-com Anthropic Compatible API
  slug: topxea-com-anthropic-compatible-api
- baseURL: https://ai.topxea.com
  baseurl_source: declared
  description: 'Chat Completions, Responses, Images, Video and the model list, with Authorization: Bearer <key>.'
  name: topxea-com Open AI Compatible API
  slug: topxea-com-openai-compatible-api
- baseURL: https://ai.topxea.com
  baseurl_source: declared
  conformant_ops: 1
  description: No key needed.
  name: topxea-com Public API
  slug: topxea-com-public-api
- baseURL: https://ai.topxea.com
  baseurl_source: declared
  description: 'System One: typed questions about a state, answered with probabilities.'
  name: topxea-com Type Safe API
  slug: topxea-com-typesafe-api
artifact_total: 16
common:
- group: other
  href: https://artifacts.apis.io/topxea-com/capabilities/topxea-com-capability-edges.yml
  title: topxea-com Business Capability Map
  type: CapabilityMap
  url: capabilities/topxea-com-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/topxea-com/mcp/topxea-com-hosted-mcp.yml
  title: ''
  type: X-MCPManifest
  url: mcp/topxea-com-hosted-mcp.yml
- group: agent
  href: https://artifacts.apis.io/topxea-com/agentic-access/topxea-com-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/topxea-com-agentic-access.yml
- group: design
  href: https://artifacts.apis.io/topxea-com/rules/topxea-com-rules.yml
  title: ''
  type: Spectral
  url: rules/topxea-com-rules.yml
- group: design
  href: https://artifacts.apis.io/topxea-com/json-ld/topxea-com-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/topxea-com-context.jsonld
- group: design
  href: https://artifacts.apis.io/topxea-com/vocabulary/topxea-com-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/topxea-com-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/topxea-com/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/topxea-com/data-model/topxea-com-data-model.yml
  title: ''
  type: DataModel
  url: data-model/topxea-com-data-model.yml
- group: build
  href: https://artifacts.apis.io/topxea-com/cli/topxea-com-cli.yml
  title: ''
  type: CLI
  url: cli/topxea-com-cli.yml
- group: operate
  href: https://artifacts.apis.io/topxea-com/changelog/topxea-com-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/topxea-com-changelog.yml
- group: auth
  href: https://artifacts.apis.io/topxea-com/authentication/topxea-com-authentication.yml
  title: ''
  type: Authentication
  url: authentication/topxea-com-authentication.yml
- group: design
  href: https://artifacts.apis.io/topxea-com/errors/topxea-com-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/topxea-com-problem-types.yml
- group: design
  href: https://artifacts.apis.io/topxea-com/conformance/topxea-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/topxea-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/topxea-com/llms/topxea-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/topxea-com-llms.txt
- group: other
  href: https://artifacts.apis.io/topxea-com/hosts/topxea-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/topxea-com-hosts.yml
- group: start
  title: ''
  type: Login
  url: https://topxea.com/login
- group: docs
  title: ''
  type: Documentation
  url: https://ai.topxea.com/docs/kimi-k3-1-pro
- group: start
  title: ''
  type: GettingStarted
  url: https://ai.topxea.com/docs/use-topxai-with-cherry-studio
- group: auth
  href: https://artifacts.apis.io/topxea-com/security/topxea-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/topxea-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://topxea.com/
- group: company
  title: ''
  type: Blog
  url: https://topxea.com/blog
- group: commercial
  title: ''
  type: TermsOfService
  url: https://topxea.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://topxea.com/privacy
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/UnbelievableT
- group: commercial
  href: https://artifacts.apis.io/topxea-com/terms/topxea-com-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/topxea-com-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/topxea-com/privacy/topxea-com-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/topxea-com-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/topxea-com/eligibility/topxea-com-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/topxea-com-eligibility.yml
- group: agent
  title: Agent Skills Index
  type: AgentSkills
  url: https://ai.topxea.com/.well-known/agent-skills/index.json
created: '2026-10-29'
description: TopxAI (topxea.com) offers AI value-chain quotes, company research, and financial data for AI‑related public companies. The platform provides historical market data, financial ratios, cash‑flow metrics, and AI tools that let users compare valuations, explore industry trends, and access subscription‑based research. With coverage of 179 companies across materials, chips, infrastructure, and applications, TopxAI serves analysts, investors, and developers seeking AI market insights.
image: https://wlksiulicosdnerzhkdl.supabase.co/storage/v1/object/public/eastore-assets/og/cover.png
json_schemas:
- name: ChatCompletionRequest
  property_count: 13
  slug: topxea-com-chat-completion-request
- name: MessagesRequest
  property_count: 8
  slug: topxea-com-messages-request
- name: PricingModel
  property_count: 11
  slug: topxea-com-pricing-model
- name: ResponsesRequest
  property_count: 7
  slug: topxea-com-responses-request
- name: SystemOneRequest
  property_count: 4
  slug: topxea-com-system-one-request
- name: VideoRequest
  property_count: 8
  slug: topxea-com-video-request
jsonld:
- class_count: 17
  name: Topxea Com Context
  property_count: 74
  slug: topxea-com-context
layout: provider
modified: '2026-10-29'
name: topxea-com
nav: Providers
network: true
overview: 'topxea-com publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 4 APIs, including Anthropic Compatible API, Open AI Compatible API, Public API, and 1 more. Tagged areas include Company, Artificial Intelligence, Data, Finance, and Research.


  The topxea-com catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  topxea-com''s developer surface includes CLI, changelog, authentication, documentation, getting-started guide, engineering blog, and 22 more developer resources.'
random_paper: 21
rules:
- authorship: generated
  effective_rule_count: 58
  extends:
  - spectral:oas
  name: topxea-com API Rules
  rule_count: 17
  severity_counts:
    error: 16
    hint: 0
    info: 1
    warn: 0
  slug: topxea-com-rules
score:
  band: developing
  composite: 50.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.49
      facet: regulatory
      mean: 15.1
      score: 18.4
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 50.37
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 50.16
  coverage:
    artifact_dirs: 34
    catalog_earned: 62.0
    catalog_earned_first_party: 0.0
    catalog_gap: 53.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 38.3
    contract_governance: 19.7
    contract_quality: 75.6
    developer_ergonomics: 57.4
    discoverability: 75.0
    operational_transparency: 19.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 50.2
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 4
    mcp: first-party
    skills: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 18.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/topxea-com/topxea-com-2026-11-03T144911.png
security:
- kind: authentication
  name: topxea-com Authentication
  slug: topxea-com-authentication
  summary_line: 2 schemes
- kind: domain-security
  name: topxea-com Domain Security
  slug: topxea-com-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 1
skills:
- name: chat-completion
  slug: topxea-com-chat-completion
  url: https://artifacts.apis.io/topxea-com/skills/topxea-com-chat-completion.md
slug: topxea-com
tags:
- Company
- Artificial Intelligence
- Data
- Finance
- Research
website: https://topxea.com/
---
