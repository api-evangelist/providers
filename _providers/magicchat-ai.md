---
access_model:
  confidence: low
  label: Freemium
  onboarding: unknown
  pricing: freemium
  public: false
  source:
  - plans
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
    cli: half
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
  score: 22.7
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 1
  human_in_the_loop: 0
  name: MagicChat Agentic Access
  operation_count: 1
  slug: magicchat-ai-agentic-access
  summary_line: 1 operation · 1 acting
api_count: 0
artifact_total: 6
common:
- group: agent
  href: https://artifacts.apis.io/magicchat-ai/agentic-access/magicchat-ai-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/magicchat-ai-agentic-access.yml
- group: commercial
  href: https://artifacts.apis.io/magicchat-ai/plans/magicchat-ai-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/magicchat-ai-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/magicchat-ai/rules/magicchat-ai-rules.yml
  title: ''
  type: Spectral
  url: rules/magicchat-ai-rules.yml
- group: design
  href: https://artifacts.apis.io/magicchat-ai/json-ld/magicchat-ai-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/magicchat-ai-context.jsonld
- group: design
  href: https://artifacts.apis.io/magicchat-ai/vocabulary/magicchat-ai-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/magicchat-ai-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/magicchat-ai/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/magicchat-ai/data-model/magicchat-ai-data-model.yml
  title: ''
  type: DataModel
  url: data-model/magicchat-ai-data-model.yml
- group: build
  href: https://artifacts.apis.io/magicchat-ai/cli/magicchat-ai-cli.yml
  title: ''
  type: CLI
  url: cli/magicchat-ai-cli.yml
- group: design
  href: https://artifacts.apis.io/magicchat-ai/errors/magicchat-ai-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/magicchat-ai-problem-types.yml
- group: design
  href: https://artifacts.apis.io/magicchat-ai/conformance/magicchat-ai-conformance.yml
  title: ''
  type: Conformance
  url: conformance/magicchat-ai-conformance.yml
- group: agent
  href: https://artifacts.apis.io/magicchat-ai/llms/magicchat-ai-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/magicchat-ai-llms.txt
- group: agent
  href: https://artifacts.apis.io/magicchat-ai/well-known/magicchat-ai-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/magicchat-ai-well-known.yml
- group: other
  href: https://artifacts.apis.io/magicchat-ai/hosts/magicchat-ai-hosts.yml
  title: ''
  type: Hosts
  url: hosts/magicchat-ai-hosts.yml
- group: other
  href: https://artifacts.apis.io/magicchat-ai/vendors/magicchat-ai-vendors.yml
  title: ''
  type: Vendors
  url: vendors/magicchat-ai-vendors.yml
- group: operate
  title: ''
  type: Support
  url: https://magicchat.ai/support
- group: start
  title: ''
  type: Login
  url: https://magicchat.ai/signin
- group: start
  title: ''
  type: GettingStarted
  url: https://magicchat.ai/blog/automate-email-replies-ai-no-code
- group: auth
  href: https://artifacts.apis.io/magicchat-ai/security/magicchat-ai-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/magicchat-ai-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://magicchat.ai/
- group: docs
  title: ''
  type: Documentation
  url: https://magicchat.ai/docs
- group: docs
  title: ''
  type: APIReference
  url: https://magicchat.ai/openapi.json
- group: commercial
  title: ''
  type: Pricing
  url: https://magicchat.ai/pricing
- group: company
  title: ''
  type: Blog
  url: https://magicchat.ai/blog
- group: commercial
  title: ''
  type: TermsOfService
  url: https://magicchat.ai/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://magicchat.ai/privacy
coverage:
  detail: the company serves an API surface but requires credentials before any description of it can be read
  evidence:
  - status: null
    url: https://magicchat.ai/openapi.json
  - status: 401
    url: https://magicchat.ai/mcp
  - status: 200
    url: https://magicchat.ai/
  reason: partner-login
  state: gated
created: '2026-11-17'
description: MagicChat is an AI-powered customer support platform that provides 24/7 chatbot assistance, reading website docs to answer queries. Founded by Sanskar Tiwari, the company serves thousands of businesses, offering tools like AI response generator, chatbot name generator, and integrations for Next.js, WordPress, and Shopify. It aims to reduce overnight support tickets and improve conversion by handling customer questions instantly.
image: https://github.com/user-attachments/assets/af4e1030-60db-4252-877b-59195293c1a9
jsonld:
- class_count: 1
  name: Magicchat Ai Context
  property_count: 3
  slug: magicchat-ai-context
layout: provider
modified: '2026-11-17'
name: MagicChat
nav: Providers
network: true
overview: 'MagicChat is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Artificial Intelligence, Customer Service, Chatbots, Software-as-a-Service, and Magic Chat.


  The MagicChat catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  MagicChat''s developer surface includes CLI, support, getting-started guide, documentation, API reference, pricing, engineering blog, and 18 more developer resources.'
plans:
- name: MagicChat Plans Pricing
  plan_count: 3
  slug: magicchat-ai-plans-pricing
random_paper: 16
rules:
- authorship: generated
  effective_rule_count: 90
  extends:
  - spectral:oas
  name: MagicChat API Rules
  rule_count: 49
  severity_counts:
    error: 47
    hint: 0
    info: 1
    warn: 1
  slug: magicchat-ai-rules
score:
  band: thin
  composite: 31.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.08
      facet: regulatory
      mean: 17.9
      score: 17.4
      weight: 0.15
    base: 31.68
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 31.6
  coverage:
    artifact_dirs: 22
    catalog_earned: 49.8
    catalog_earned_first_party: 12.0
    catalog_gap: 65.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 61.7
    contract_governance: 22.0
    contract_quality: 7.9
    developer_ergonomics: 45.9
    discoverability: 55.4
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 31.6
  provenance:
    agentic_access: derived
    conformance: derived
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: residual_tags
    regime: AI & Biometrics
    regime_id: ai_biometrics
    score: 17.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/magicchat-ai/magicchat-ai-2026-12-08T225732.png
security:
- kind: domain-security
  name: MagicChat Domain Security
  slug: magicchat-ai-domain-security
  summary_line: TLSv1.3 · HSTS
skill_count: 1
skills:
- name: ask-bot
  slug: magicchat-ai-ask-bot
  url: https://artifacts.apis.io/magicchat-ai/skills/magicchat-ai-ask-bot.md
slug: magicchat-ai
tags:
- Artificial Intelligence
- Customer Service
- Chatbots
- Software-as-a-Service
- Magic Chat
website: https://magicchat.ai/
---
