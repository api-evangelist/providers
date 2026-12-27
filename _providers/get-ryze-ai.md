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
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: partial
    agentic_access: false
    agentic_commerce: false
    auth_clarity: bearer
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
  score: 18.8
  scored_at: '2026-12-26'
api_count: 1
apis:
- baseURL: https://reports.get-ryze.ai
  baseurl_source: declared
  description: 'Ryze AI API as documented publicly: 6 operations. Contract generated from the documentation by API Evangelist (2026-11-09); not the provider''s own document.'
  name: Ryze AI API
  slug: get-ryze-ai-api
artifact_total: 11
common:
- group: other
  href: https://artifacts.apis.io/get-ryze-ai/capabilities/get-ryze-ai-capability-edges.yml
  title: Ryze AI Business Capability Map
  type: CapabilityMap
  url: capabilities/get-ryze-ai-capability-edges.yml
- group: commercial
  href: https://artifacts.apis.io/get-ryze-ai/plans/get-ryze-ai-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/get-ryze-ai-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/get-ryze-ai/rules/get-ryze-ai-rules.yml
  title: ''
  type: Spectral
  url: rules/get-ryze-ai-rules.yml
- group: design
  href: https://artifacts.apis.io/get-ryze-ai/json-ld/get-ryze-ai-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/get-ryze-ai-context.jsonld
- group: design
  href: https://artifacts.apis.io/get-ryze-ai/vocabulary/get-ryze-ai-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/get-ryze-ai-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/get-ryze-ai/data-model/get-ryze-ai-data-model.yml
  title: ''
  type: DataModel
  url: data-model/get-ryze-ai-data-model.yml
- group: design
  href: https://artifacts.apis.io/get-ryze-ai/conformance/get-ryze-ai-conformance.yml
  title: ''
  type: Conformance
  url: conformance/get-ryze-ai-conformance.yml
- group: agent
  href: https://artifacts.apis.io/get-ryze-ai/llms/get-ryze-ai-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/get-ryze-ai-llms.txt
- group: other
  href: https://artifacts.apis.io/get-ryze-ai/a2a/get-ryze-ai-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/get-ryze-ai-a2a.yml
- group: other
  href: https://artifacts.apis.io/get-ryze-ai/hosts/get-ryze-ai-hosts.yml
  title: ''
  type: Hosts
  url: hosts/get-ryze-ai-hosts.yml
- group: other
  href: https://artifacts.apis.io/get-ryze-ai/vendors/get-ryze-ai-vendors.yml
  title: ''
  type: Vendors
  url: vendors/get-ryze-ai-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.get-ryze.ai/terms-of-use
- group: operate
  title: ''
  type: Support
  url: https://help.get-ryze.ai/introduction
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.get-ryze.ai/privacy
- group: commercial
  title: ''
  type: Pricing
  url: https://www.get-ryze.ai/pricing
- group: start
  title: ''
  type: DeveloperPortal
  url: https://www.get-ryze.ai/developers
- group: operate
  title: ''
  type: ChangeLog
  url: https://www.get-ryze.ai/changelog
- group: company
  title: ''
  type: Blog
  url: https://www.get-ryze.ai/blog/bfcm
- group: start
  title: ''
  type: GettingStarted
  url: https://help.get-ryze.ai/quickstart
- group: docs
  title: ''
  type: Documentation
  url: https://help.get-ryze.ai/
- group: auth
  href: https://artifacts.apis.io/get-ryze-ai/security/get-ryze-ai-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/get-ryze-ai-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://get-ryze.ai/
- group: agent
  title: Agent Skills Index
  type: AgentSkills
  url: https://docs.get-ryze.ai/.well-known/agent-skills/index.json
- group: agent
  title: Agent Skills Index
  type: AgentSkills
  url: https://docs.get-ryze.ai/.well-known/skills/index.json
- group: agent
  title: Agent Skills Index
  type: AgentSkills
  url: https://help.get-ryze.ai/.well-known/agent-skills/index.json
- group: agent
  title: Agent Skills Index
  type: AgentSkills
  url: https://help.get-ryze.ai/.well-known/skills/index.json
created: '2026-11-09'
description: Ryze AI provides an AI copilot for performance marketers, managing ads across platforms like Google, Meta, ChatGPT, TikTok, LinkedIn, and Microsoft. It reviews ad data, suggests changes, generates new creatives, and helps identify wasted spend, fix structure, and scale winning campaigns, offering a comprehensive AI-driven advertising solution.
image: https://www.get-ryze.ai/og-card.jpg
json_schemas:
- name: PostApiV1AgentSignupRequest
  property_count: 1
  slug: get-ryze-ai-post-api-v1-agent-signup-request
- name: PostApiV1AgentSignupResponse
  property_count: 5
  slug: get-ryze-ai-post-api-v1-agent-signup-response
- name: PostApiV1AgentVerifyRequest
  property_count: 4
  slug: get-ryze-ai-post-api-v1-agent-verify-request
- name: PostApiV1AgentVerifyResponse
  property_count: 5
  slug: get-ryze-ai-post-api-v1-agent-verify-response
- name: PostApiV1ToolsNameRequest
  property_count: 1
  slug: get-ryze-ai-post-api-v1-tools-name-request
- name: PostS2SRequest
  property_count: 1
  slug: get-ryze-ai-post-s2-srequest
jsonld:
- class_count: 6
  name: Get Ryze Ai Context
  property_count: 11
  slug: get-ryze-ai-context
layout: provider
modified: '2026-11-09'
name: Ryze AI
nav: Providers
network: true
overview: 'Ryze AI is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Paid Ads, SEO Automation, Website Builder, Marketing Automation, and Agency Tools.


  The Ryze AI catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Ryze AI''s developer surface includes support, pricing, changelog, engineering blog, getting-started guide, documentation, and 20 more developer resources.'
plans:
- name: Ryze AI Plans Pricing
  plan_count: 6
  slug: get-ryze-ai-plans-pricing
random_paper: 30
rules:
- authorship: generated
  effective_rule_count: 85
  extends:
  - spectral:oas
  name: Ryze AI API Rules
  rule_count: 44
  severity_counts:
    error: 42
    hint: 0
    info: 1
    warn: 1
  slug: get-ryze-ai-rules
score:
  band: thin
  composite: 38.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.05
      facet: regulatory
      mean: 15.1
      score: 15.4
      weight: 0.15
    base: 37.96
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 38.01
  coverage:
    artifact_dirs: 22
    catalog_earned: 74.8
    catalog_earned_first_party: 12.0
    catalog_gap: 40.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 51.1
    contract_governance: 22.0
    contract_quality: 28.9
    developer_ergonomics: 43.5
    discoverability: 73.2
    operational_transparency: 14.3
  previous_composite: 38.0
  provenance:
    conformance: derived
    contracts:
      callable: 100.0
      derived: 1
      marker_coverage: 100.0
      total: 1
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 15.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/get-ryze-ai/get-ryze-ai-2026-12-08T211924.png
security:
- kind: domain-security
  name: Ryze AI Domain Security
  slug: get-ryze-ai-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
slug: get-ryze-ai
tags:
- Paid Ads
- SEO Automation
- Website Builder
- Marketing Automation
- Agency Tools
- AI Agents
website: https://get-ryze.ai/
---
