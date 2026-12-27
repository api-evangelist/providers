---
access_model:
  confidence: medium
  label: Paid
  onboarding: unknown
  pricing: paid
  public: false
  source:
  - plans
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
    auth_clarity: served
    cli: na
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: derived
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
  score: 21.1
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 3
  human_in_the_loop: 0
  name: Kubflow AI Agentic Access
  operation_count: 6
  slug: kubflow-ai-agentic-access
  summary_line: 6 operations · 3 acting
api_count: 1
apis:
- description: Generate images, videos and audio via Kubflow API.
  name: Kubflow API
  slug: api
artifact_total: 9
common:
- group: commercial
  title: ''
  type: TermsOfService
  url: https://kubflow.ai/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://kubflow.ai/privacy
- group: agent
  href: https://artifacts.apis.io/kubflow-ai/agentic-access/kubflow-ai-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/kubflow-ai-agentic-access.yml
- group: commercial
  href: https://artifacts.apis.io/kubflow-ai/plans/kubflow-ai-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/kubflow-ai-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/kubflow-ai/rules/kubflow-ai-rules.yml
  title: ''
  type: Spectral
  url: rules/kubflow-ai-rules.yml
- group: design
  href: https://artifacts.apis.io/kubflow-ai/json-ld/kubflow-ai-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/kubflow-ai-context.jsonld
- group: design
  href: https://artifacts.apis.io/kubflow-ai/vocabulary/kubflow-ai-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/kubflow-ai-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/kubflow-ai/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/kubflow-ai/data-model/kubflow-ai-data-model.yml
  title: ''
  type: DataModel
  url: data-model/kubflow-ai-data-model.yml
- group: design
  href: https://artifacts.apis.io/kubflow-ai/errors/kubflow-ai-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/kubflow-ai-problem-types.yml
- group: design
  href: https://artifacts.apis.io/kubflow-ai/conformance/kubflow-ai-conformance.yml
  title: ''
  type: Conformance
  url: conformance/kubflow-ai-conformance.yml
- group: agent
  href: https://artifacts.apis.io/kubflow-ai/llms/kubflow-ai-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/kubflow-ai-llms.txt
- group: agent
  href: https://artifacts.apis.io/kubflow-ai/well-known/kubflow-ai-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/kubflow-ai-well-known.yml
- group: other
  href: https://artifacts.apis.io/kubflow-ai/hosts/kubflow-ai-hosts.yml
  title: ''
  type: Hosts
  url: hosts/kubflow-ai-hosts.yml
- group: other
  href: https://artifacts.apis.io/kubflow-ai/vendors/kubflow-ai-vendors.yml
  title: ''
  type: Vendors
  url: vendors/kubflow-ai-vendors.yml
- group: start
  title: ''
  type: Login
  url: https://kubflow.ai/login
- group: start
  title: ''
  type: GettingStarted
  url: https://kubflow.ai/help/getting-started
- group: auth
  href: https://artifacts.apis.io/kubflow-ai/authentication/kubflow-ai-authentication.yml
  title: ''
  type: Authentication
  url: authentication/kubflow-ai-authentication.yml
- group: auth
  href: https://artifacts.apis.io/kubflow-ai/security/kubflow-ai-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/kubflow-ai-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://kubflow.ai/
- group: docs
  title: ''
  type: Documentation
  url: https://kubflow.ai/docs
- group: commercial
  title: ''
  type: Pricing
  url: https://kubflow.ai/pricing
- group: company
  title: ''
  type: Blog
  url: https://kubflow.ai/blog
- group: operate
  title: ''
  type: HelpCenter
  url: https://kubflow.ai/help
coverage:
  detail: the company serves an API surface but requires credentials before any description of it can be read
  evidence:
  - status: 401
    url: https://kubflow.ai/api/mcp
  - status: 200
    url: https://kubflow.ai/
  reason: partner-login
  state: gated
created: '2026-11-14'
description: Kubflow AI provides an AI-powered platform for generating images, videos, and advertisements. Users can create visual content using various models such as GPT‑6 Astra, Claude, and Stable Diffusion variants. The service offers a free tier with limited creations and paid plans for commercial use, featuring tools like AI Agents, workflows, and a marketplace for assets. It targets marketers, creators, and developers seeking automated media generation.
image: https://kubflow.ai/opengraph-image.jpg?opengraph-image.15npj45lyjg0t.jpg
json_schemas:
- name: GenerationCreate
  property_count: 5
  slug: kubflow-ai-generation-create
jsonld:
- class_count: 1
  name: Kubflow Ai Context
  property_count: 5
  slug: kubflow-ai-context
layout: provider
modified: '2026-11-14'
name: Kubflow AI
nav: Providers
network: true
overview: 'Kubflow AI is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Artificial Intelligence, Media Generation, Marketing, Automation, and Platform.


  The Kubflow AI catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Kubflow AI''s developer surface includes getting-started guide, authentication, documentation, pricing, engineering blog, and 19 more developer resources.'
plans:
- name: Kubflow AI Plans Pricing
  plan_count: 5
  slug: kubflow-ai-plans-pricing
random_paper: 9
rules:
- authorship: generated
  effective_rule_count: 81
  extends:
  - spectral:oas
  name: Kubflow AI API Rules
  rule_count: 40
  severity_counts:
    error: 38
    hint: 0
    info: 1
    warn: 1
  slug: kubflow-ai-rules
score:
  band: thin
  composite: 35.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.66
      facet: regulatory
      mean: 15.1
      score: 19.5
      weight: 0.15
    base: 34.69
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 35.35
  coverage:
    artifact_dirs: 23
    catalog_earned: 65.2
    catalog_earned_first_party: 12.0
    catalog_gap: 49.9
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 61.7
    contract_governance: 22.0
    contract_quality: 16.5
    developer_ergonomics: 41.3
    discoverability: 73.2
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 35.3
  provenance:
    agentic_access: derived
    conformance: derived
    mcp: derived
    skills: derived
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
screenshot: https://apis.io/screenshots/kubflow-ai/kubflow-ai-2026-12-08T223739.png
security:
- kind: authentication
  name: Kubflow AI Authentication
  slug: kubflow-ai-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: Kubflow AI Domain Security
  slug: kubflow-ai-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 1
skills:
- name: kubflow-ai-generate-with-reference
  slug: kubflow-ai-generate-with-reference
  url: https://artifacts.apis.io/kubflow-ai/skills/kubflow-ai-generate-with-reference.md
slug: kubflow-ai
tags:
- Artificial Intelligence
- Media Generation
- Marketing
- Automation
- Platform
- Image
- Video
website: https://kubflow.ai/
---
