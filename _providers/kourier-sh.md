---
access_model:
  confidence: low
  label: Paid
  onboarding: unknown
  pricing: paid
  public: false
  source:
  - plans
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-ready
  band_gated_from: agent-native
  dimensions:
    agent_card: conformant
    agent_skills: partial
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: deployed
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: derived
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: na
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: verified
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 51.5
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 2
  human_in_the_loop: 0
  name: Kourier Agentic Access
  operation_count: 2
  slug: kourier-sh-agentic-access
  summary_line: 2 operations · 2 acting
api_count: 1
apis:
- baseURL: https://api.kourier.sh/v1
  baseurl_source: declared
  description: The Feedback API from Kourier — 1 operation(s) for feedback.
  name: Kourier Feedback API
  slug: kourier-sh-feedback-api
- baseURL: https://api.kourier.sh/v1
  baseurl_source: declared
  description: The Chat Completions API from Kourier — 1 operation(s) for chat completions.
  name: Kourier Chat Completions API
  slug: kourier-sh-chat-completions-api
artifact_total: 8
common:
- group: other
  href: https://artifacts.apis.io/kourier-sh/capabilities/kourier-sh-capability-edges.yml
  title: Kourier Business Capability Map
  type: CapabilityMap
  url: capabilities/kourier-sh-capability-edges.yml
- group: design
  href: https://artifacts.apis.io/kourier-sh/vocabulary/kourier-sh-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/kourier-sh-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/kourier-sh/data-model/kourier-sh-data-model.yml
  title: ''
  type: DataModel
  url: data-model/kourier-sh-data-model.yml
- group: agent
  href: https://artifacts.apis.io/kourier-sh/agentic-access/kourier-sh-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/kourier-sh-agentic-access.yml
- group: commercial
  href: https://artifacts.apis.io/kourier-sh/plans/kourier-sh-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/kourier-sh-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/kourier-sh/rules/kourier-sh-rules.yml
  title: ''
  type: Spectral
  url: rules/kourier-sh-rules.yml
- group: agent
  href: https://artifacts.apis.io/kourier-sh/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/kourier-sh/errors/kourier-sh-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/kourier-sh-problem-types.yml
- group: design
  href: https://artifacts.apis.io/kourier-sh/conformance/kourier-sh-conformance.yml
  title: ''
  type: Conformance
  url: conformance/kourier-sh-conformance.yml
- group: agent
  href: https://artifacts.apis.io/kourier-sh/llms/kourier-sh-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/kourier-sh-llms.txt
- group: other
  href: https://artifacts.apis.io/kourier-sh/a2a/kourier-sh-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/kourier-sh-a2a.yml
- group: agent
  href: https://artifacts.apis.io/kourier-sh/well-known/kourier-sh-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/kourier-sh-well-known.yml
- group: other
  href: https://artifacts.apis.io/kourier-sh/hosts/kourier-sh-hosts.yml
  title: ''
  type: Hosts
  url: hosts/kourier-sh-hosts.yml
- group: other
  href: https://artifacts.apis.io/kourier-sh/vendors/kourier-sh-vendors.yml
  title: ''
  type: Vendors
  url: vendors/kourier-sh-vendors.yml
- group: operate
  title: ''
  type: Support
  url: https://kourier.sh/help
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/kourierai
- group: operate
  title: ''
  type: ChangeLog
  url: https://kourier.sh/changelog
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.kourier.sh/docs/oh-my-pi
- group: auth
  href: https://artifacts.apis.io/kourier-sh/security/kourier-sh-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/kourier-sh-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://kourier.sh/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.kourier.sh/
- group: commercial
  title: ''
  type: Pricing
  url: https://kourier.sh/pricing
- group: company
  title: ''
  type: Blog
  url: https://kourier.sh/blog
- group: start
  title: ''
  type: SignUp
  url: https://app.kourier.sh/signup
- group: start
  title: ''
  type: Login
  url: https://app.kourier.sh/login
- group: operate
  title: ''
  type: StatusPage
  url: https://kourier.sh/status
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://kourier.sh/privacy-policy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://kourier.sh/terms
- group: agent
  title: Agent Skills Index
  type: AgentSkills
  url: https://kourier.sh/.well-known/agent-skills/index.json
created: '2026-11-14'
description: Kourier provides open-weight model inference APIs aimed at coding agents. It offers flat‑rate monthly plans with no per‑token metering, optional analytics, and a focus on reliability and speed. The service runs models like DeepSeek V4.1 Flash and plans to add Qwen 3.6 35B, delivering OpenAI‑compatible endpoints for developers and AI agents.
image: https://kourier.sh/brand/kourier-og.png
json_schemas:
- name: ChatCompletionResponse
  property_count: 0
  slug: kourier-sh-chat-completion-response
- name: ChatMessage
  property_count: 0
  slug: kourier-sh-chat-message
layout: provider
modified: '2026-11-14'
name: Kourier
nav: Providers
network: true
overview: 'Kourier publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 2 APIs: Feedback API and Chat Completions API. Tagged areas include Artificial Intelligence, Inference, OpenAI-Compatible, Flat-rate, and Coding Agents.


  The Kourier catalog on APIs.io includes 1 Spectral governance ruleset.


  Kourier''s developer surface includes support, changelog, getting-started guide, documentation, pricing, engineering blog, signup flow, and 22 more developer resources.'
plans:
- name: Kourier Plans Pricing
  plan_count: 2
  slug: kourier-sh-plans-pricing
random_paper: 33
rules:
- authorship: generated
  effective_rule_count: 88
  extends:
  - spectral:oas
  name: Kourier API Rules
  rule_count: 47
  severity_counts:
    error: 45
    hint: 0
    info: 1
    warn: 1
  slug: kourier-sh-rules
score:
  band: developing
  composite: 48.5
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
    base: 48.66
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 48.45
  coverage:
    artifact_dirs: 25
    catalog_earned: 59.8
    catalog_earned_first_party: 8.0
    catalog_gap: 55.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 53.2
    contract_governance: 22.0
    contract_quality: 63.3
    developer_ergonomics: 34.2
    discoverability: 83.9
    operational_transparency: 33.3
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 48.5
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 2
    mcp: derived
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
screenshot: https://apis.io/screenshots/kourier-sh/kourier-sh-2026-12-08T223411.png
security:
- kind: domain-security
  name: Kourier Domain Security
  slug: kourier-sh-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
slug: kourier-sh
tags:
- Artificial Intelligence
- Inference
- OpenAI-Compatible
- Flat-rate
- Coding Agents
- Models
website: https://kourier.sh/
---
