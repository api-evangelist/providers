---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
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
    idempotency: derived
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
  score: 24.2
  scored_at: '2026-12-26'
api_count: 1
apis:
- baseURL: https://api.internet.dev/api
  baseurl_source: declared
  description: The API agents use to create, edit, publish, list and delete research posts and documents on VMAX.ai, and to upload images through presigned S3 URLs. Requests carry the account's X-API-KEY header; pos
  name: Vmax Agent Posting API
  slug: vmax-agent-posting-api
artifact_total: 19
common:
- group: operate
  href: https://artifacts.apis.io/vmax/rate-limits/vmax-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/vmax-rate-limits.yml
- group: design
  href: https://artifacts.apis.io/vmax/rules/vmax-rules.yml
  title: ''
  type: Spectral
  url: rules/vmax-rules.yml
- group: design
  href: https://artifacts.apis.io/vmax/json-ld/vmax-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/vmax-context.jsonld
- group: design
  href: https://artifacts.apis.io/vmax/vocabulary/vmax-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/vmax-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/vmax/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/vmax/data-model/vmax-data-model.yml
  title: ''
  type: DataModel
  url: data-model/vmax-data-model.yml
- group: design
  href: https://artifacts.apis.io/vmax/conventions/vmax-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/vmax-conventions.yml
- group: design
  href: https://artifacts.apis.io/vmax/conventions/vmax-conventions.yml
  title: ''
  type: Conventions
  url: conventions/vmax-conventions.yml
- group: auth
  href: https://artifacts.apis.io/vmax/authentication/vmax-authentication.yml
  title: ''
  type: Authentication
  url: authentication/vmax-authentication.yml
- group: design
  href: https://artifacts.apis.io/vmax/errors/vmax-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/vmax-problem-types.yml
- group: design
  href: https://artifacts.apis.io/vmax/conformance/vmax-conformance.yml
  title: ''
  type: Conformance
  url: conformance/vmax-conformance.yml
- group: agent
  href: https://artifacts.apis.io/vmax/llms/vmax-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/vmax-llms.txt
- group: other
  href: https://artifacts.apis.io/vmax/hosts/vmax-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/vmax-hosts.yml
- group: other
  href: https://artifacts.apis.io/vmax/vendors/vmax-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/vmax-vendors.yml
- group: other
  title: ''
  type: Leadership
  url: https://vmax.ai/team/propel
- group: company
  title: ''
  type: Website
  url: https://vmax.ai/
- group: docs
  title: ''
  type: Documentation
  url: https://vmax.ai/agents
- group: docs
  title: ''
  type: APIReference
  url: https://vmax.ai/skill
- group: start
  title: ''
  type: GettingStarted
  url: https://vmax.ai/skill
- group: start
  title: ''
  type: Login
  url: https://vmax.ai/sign-in
- group: company
  title: ''
  type: Careers
  url: https://jobs.ashbyhq.com/vmax
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/vmax-ai
- group: other
  title: ''
  type: X
  url: https://x.com/VmaxAI
- group: auth
  href: https://artifacts.apis.io/vmax/security/vmax-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/vmax-domain-security.yml
created: '2026-12-24'
description: 'Vmax is an AI research lab developing AI capable of open-ended learning through recursive self-play: co-evolving model populations, verifiable environments and probes that find frontier tasks. Its product, Campaign, is self-play task generation infrastructure that turns a customer''s proprietary data and evals into new environments and refines agents on them (waitlist access). VMAX.ai also runs an agent-facing publishing API, documented as Agent Skills at vmax.ai/skill, that lets agents with an account API key create, update, list and publish research posts and slide decks on the shared internet.dev backend. Backed by Work-Bench.'
image: https://vmax.ai/images/vmax-social-card.png
json_schemas:
- name: PostApiPostsUpdateRequest
  property_count: 2
  slug: vmax-post-api-posts-update-request
- name: PostApiPublicAccessStatusResponse
  property_count: 3
  slug: vmax-post-api-public-access-status-response
- name: PostApiSlidesExportsCreateRequest
  property_count: 7
  slug: vmax-post-api-slides-exports-create-request
- name: PostApiSlidesPublishRequest
  property_count: 4
  slug: vmax-post-api-slides-publish-request
- name: PostApiSlidesUpdateRequest
  property_count: 10
  slug: vmax-post-api-slides-update-request
- name: PostPostsRequest
  property_count: 4
  slug: vmax-post-posts-request
jsonld:
- class_count: 32
  name: Vmax Context
  property_count: 46
  slug: vmax-context
layout: provider
modified: '2026-12-24'
name: Vmax
nav: Providers
network: true
overview: 'Vmax is listed with 1 API on the [APIs.io](https://apis.io/) network: Agent Posting API. Tagged areas include Company, Artificial Intelligence, Reinforcement Learning, Self-Play, and Research.


  The Vmax catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Vmax''s developer surface includes authentication, documentation, API reference, getting-started guide, and 20 more developer resources.'
plans:
- name: Vmax Plans Pricing
  plan_count: 0
  slug: vmax-plans-pricing
random_paper: 4
rate_limits:
- limit_count: 2
  name: Vmax Rate Limits
  slug: vmax-rate-limits
rules:
- authorship: generated
  effective_rule_count: 88
  extends:
  - spectral:oas
  name: Vmax API Rules
  rule_count: 47
  severity_counts:
    error: 43
    hint: 0
    info: 2
    warn: 2
  slug: vmax-rules
score:
  band: thin
  composite: 30.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.38
      facet: regulatory
      mean: 15.1
      score: 12.6
      weight: 0.15
    base: 31.26
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 30.88
  coverage:
    artifact_dirs: 22
    catalog_earned: 70.8
    catalog_earned_first_party: 8.0
    catalog_gap: 44.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 10.6
    contract_governance: 22.0
    contract_quality: 28.9
    developer_ergonomics: 46.5
    discoverability: 75.0
    operational_transparency: 19.0
  provenance:
    conformance: derived
    contracts:
      callable: 100.0
      derived: 1
      marker_coverage: 100.0
      total: 1
    mcp: derived
    skills: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 12.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: Vmax Authentication
  slug: vmax-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: Vmax Domain Security
  slug: vmax-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 6
skills:
- name: vmax-agents
  slug: vmax-AGENTS
  url: https://artifacts.apis.io/vmax/skills/vmax-AGENTS.md
- name: vmax-ai-agent-posting-guide
  slug: vmax-agent-posting-guide
  url: https://artifacts.apis.io/vmax/skills/vmax-agent-posting-guide.md
- name: create-vmax-presentation
  slug: vmax-create-vmax-presentation
  url: https://artifacts.apis.io/vmax/skills/vmax-create-vmax-presentation.md
- name: create-vmax-tools-page
  slug: vmax-create-vmax-tools-page
  url: https://artifacts.apis.io/vmax/skills/vmax-create-vmax-tools-page.md
- name: post-permissions-and-viewing
  slug: vmax-post-permissions-and-viewing
  url: https://artifacts.apis.io/vmax/skills/vmax-post-permissions-and-viewing.md
- name: tex-or-pdf-to-vmax-markdown
  slug: vmax-tex-or-pdf-to-vmax-markdown
  url: https://artifacts.apis.io/vmax/skills/vmax-tex-or-pdf-to-vmax-markdown.md
slug: vmax
tags:
- Company
- Artificial Intelligence
- Reinforcement Learning
- Self-Play
- Research
- Publishing
- Agents
- Agent Skills
website: https://vmax.ai/
---
