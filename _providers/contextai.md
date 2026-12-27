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
artifact_total: 1
common:
- group: company
  title: ''
  type: Website
  url: https://www.context.ai
- group: company
  title: ''
  type: Blog
  url: https://www.context.ai/blog
- group: start
  title: ''
  type: SignUp
  url: https://workspace.context.ai
- group: operate
  title: ''
  type: Support
  url: https://www.context.ai/contact
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.context.ai/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.context.ai/privacy-policy
- group: auth
  href: https://artifacts.apis.io/contextai/security/contextai-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/contextai-domain-security.yml
- group: agent
  href: https://artifacts.apis.io/contextai/llms/contextai-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/contextai-llms.txt
- group: commercial
  href: https://artifacts.apis.io/contextai/terms/contextai-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/contextai-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/contextai/privacy/contextai-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/contextai-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/contextai/eligibility/contextai-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/contextai-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/contextai/ai-preferences/contextai-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/contextai-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/contextai/data-license/contextai-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/contextai-data-license.yml
created: '2026-07-17'
description: 'Context (context.ai) is a unified enterprise AI platform for building, deploying, and improving AI agents at scale. The product is organized into modular components: a Workspace for authoring agent workflows in plain English, an Engine with 800+ connectors and IdP-brokered identity, Unify as a knowledge/institutional-context repository, and Evals for rubric-based quality scoring. It is model-agnostic (Claude, GPT, Gemini, Kimi, or open weights) and offers hosted, VPC, on-prem, or air-gapped deployment. The company originated as a GV (Google Ventures) and Theory Ventures backed product-analytics-for-LLMs startup and now operates as an enterprise agent platform used by teams including Qualcomm, Stripe, and Palantir. This repo carries no public developer/API surface: the provider publishes no OpenAPI, SDKs, MCP server, or developer documentation, so most machine-readable artifacts are not applicable.'
image: https://context.ai/img/og-default.png
layout: provider
modified: '2026-07-18'
name: Context.ai *
nav: Providers
network: true
overview: 'Context.ai * is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Artificial Intelligence, AI Agents, Enterprise AI, and Agent Platform.


  Context.ai *''s developer surface includes engineering blog, signup flow, support, and 10 more developer resources.'
random_paper: 15
score:
  band: emerging
  composite: 14.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.76
      facet: regulatory
      mean: 15.1
      score: 10.0
      weight: 0.15
    base: 15.46
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 14.7
  coverage:
    artifact_dirs: 10
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 42.6
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 7.0
    discoverability: 55.4
    operational_transparency: 0.0
  previous_composite: 14.7
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 10.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/contextai/contextai-2026-07-25T210323.png
security:
- kind: domain-security
  name: Context.ai * Domain Security
  slug: contextai-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: contextai
tags:
- Company
- Artificial Intelligence
- AI Agents
- Enterprise AI
- Agent Platform
- LLM
- Automation
- Evaluation
website: https://www.context.ai
---
