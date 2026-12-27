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
  band: agent-ready
  band_gated_from: agent-native
  dimensions:
    agent_card: flavored
    agent_skills: verified
    agentic_access: false
    agentic_commerce: false
    auth_clarity: served
    cli: false
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: derived
    event_surface_described: false
    idempotency: documented
    markdown_negotiation: na
    mcp_registry_listing: listed
    mcp_server: documented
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
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 45.3
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: The Atako customer API — manage AI agents, their files, integrations, billing, and your company/team, programmatically.
  name: Atako API
  slug: atako-api
- baseURL: https://api.atako.ai
  baseurl_source: declared
  description: The Atako customer API — manage AI agents, their files, integrations, billing, and your company/team, programmatically.
  name: Atako API API
  slug: atako-api-api
artifact_total: 16
common:
- group: design
  href: https://artifacts.apis.io/atako-ai/rules/atako-ai-rules.yml
  title: ''
  type: Spectral
  url: rules/atako-ai-rules.yml
- group: design
  href: https://artifacts.apis.io/atako-ai/json-ld/atako-ai-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/atako-ai-context.jsonld
- group: design
  href: https://artifacts.apis.io/atako-ai/vocabulary/atako-ai-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/atako-ai-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/atako-ai/conventions/atako-ai-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/atako-ai-conventions.yml
- group: design
  href: https://artifacts.apis.io/atako-ai/conformance/atako-ai-conformance.yml
  title: ''
  type: Conformance
  url: conformance/atako-ai-conformance.yml
- group: commercial
  href: https://artifacts.apis.io/atako-ai/plans/atako-ai-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/atako-ai-plans-pricing.yml
- group: agent
  href: https://artifacts.apis.io/atako-ai/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/atako-ai/data-model/atako-ai-data-model.yml
  title: ''
  type: DataModel
  url: data-model/atako-ai-data-model.yml
- group: design
  href: https://artifacts.apis.io/atako-ai/conventions/atako-ai-conventions.yml
  title: ''
  type: Conventions
  url: conventions/atako-ai-conventions.yml
- group: auth
  href: https://artifacts.apis.io/atako-ai/authentication/atako-ai-authentication.yml
  title: ''
  type: Authentication
  url: authentication/atako-ai-authentication.yml
- group: design
  href: https://artifacts.apis.io/atako-ai/errors/atako-ai-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/atako-ai-problem-types.yml
- group: agent
  href: https://artifacts.apis.io/atako-ai/llms/atako-ai-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/atako-ai-llms.txt
- group: other
  href: https://artifacts.apis.io/atako-ai/a2a/atako-ai-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/atako-ai-a2a.yml
- group: agent
  href: https://artifacts.apis.io/atako-ai/mcp/atako-ai-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/atako-ai-mcp.yml
- group: agent
  href: https://artifacts.apis.io/atako-ai/well-known/atako-ai-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/atako-ai-well-known.yml
- group: other
  href: https://artifacts.apis.io/atako-ai/hosts/atako-ai-hosts.yml
  title: ''
  type: Hosts
  url: hosts/atako-ai-hosts.yml
- group: company
  title: ''
  type: Newsroom
  url: https://atako.ai/en/news
- group: operate
  title: ''
  type: ChangeLog
  url: https://atako.ai/en/changelog
- group: start
  title: ''
  type: GettingStarted
  url: https://atako.ai/fr/use-cases/auto-hr-operations
- group: auth
  href: https://artifacts.apis.io/atako-ai/security/atako-ai-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/atako-ai-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://atako.ai/
- group: other
  title: ''
  type: Image
  url: https://atako.ai/aiygent.svg
- group: start
  title: ''
  type: DeveloperPortal
  url: https://atako.ai/en/developers
- group: docs
  title: ''
  type: Documentation
  url: https://atako.ai/en/developers
- group: company
  title: ''
  type: Blog
  url: https://atako.ai/en/blog
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/aiybiz
- group: operate
  title: ''
  type: Roadmap
  url: https://atako.ai/en/roadmap
- group: commercial
  title: ''
  type: Pricing
  url: https://atako.ai/en/pricing
- group: start
  title: ''
  type: SignUp
  url: https://atako.ai/en/signup
- group: commercial
  title: ''
  type: TermsOfService
  url: https://atako.ai/en/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://atako.ai/en/privacy
- group: commercial
  href: https://artifacts.apis.io/atako-ai/terms/atako-ai-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/atako-ai-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/atako-ai/privacy/atako-ai-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/atako-ai-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/atako-ai/eligibility/atako-ai-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/atako-ai-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/atako-ai/ai-preferences/atako-ai-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/atako-ai-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/atako-ai/data-license/atako-ai-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/atako-ai-data-license.yml
- group: agent
  title: Agent Skills Index
  type: AgentSkills
  url: https://docs.atako.ai/.well-known/agent-skills/index.json
- group: agent
  title: Agent Skills Index
  type: AgentSkills
  url: https://docs.atako.ai/.well-known/skills/index.json
created: '2026-11-01'
description: 'Atako is the autonomous AI workforce platform that lets businesses deploy specialized AI agents in under a minute, with no technical setup required. Meet the team building the infrastructure for AI-native companies: making autonomous AI agents accessible to every business.'
finops:
- has_sources: true
  method: derived
  name: Atako Finops
  primary_unit: seat
  service_category: ''
  slug: atako-ai-finops
  template: false
image: https://atako.ai/og.png
json_schemas:
- name: AgentRecord
  property_count: 36
  slug: atako-ai-agent-record
- name: CompanySubscription
  property_count: 27
  slug: atako-ai-company-subscription
- name: CreateAgentBody
  property_count: 13
  slug: atako-ai-create-agent-body
- name: IntegrationPage
  property_count: 14
  slug: atako-ai-integration-page
- name: SiteBanner
  property_count: 15
  slug: atako-ai-site-banner
- name: UseCase
  property_count: 16
  slug: atako-ai-use-case
jsonld:
- class_count: 120
  name: Atako Ai Context
  property_count: 497
  slug: atako-ai-context
layout: provider
mcp_servers:
- description: Remote MCP server at docs.atako.ai.
  name: Atako MCP Server
  slug: atako-ai-mcp-yml
modified: '2026-11-01'
name: Atako
nav: Providers
network: true
overview: 'Atako publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 2 APIs, including API API, and 1 more. Tagged areas include Artificial Intelligence, Autonomous Agents, Platform, Software-as-a-Service, and Workforce.


  The Atako catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Atako''s developer surface includes authentication, changelog, getting-started guide, documentation, engineering blog, pricing, signup flow, and 31 more developer resources.'
plans:
- name: Atako Plans Pricing
  plan_count: 2
  slug: atako-ai-plans-pricing
random_paper: 15
rate_limits:
- limit_count: 0
  name: Atako Rate Limits
  slug: atako-ai-rate-limits
rules:
- authorship: generated
  effective_rule_count: 95
  extends:
  - spectral:oas
  name: Atako API Rules
  rule_count: 54
  severity_counts:
    error: 38
    hint: 0
    info: 1
    warn: 15
  slug: atako-ai-rules
score:
  band: strong
  composite: 56.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.66
      facet: regulatory
      mean: 15.1
      score: 19.5
      weight: 0.15
    - against: peer mean
      contribution: 2.62
      facet: upsert
      mean: 7.06
      score: 33.3
      weight: 0.1
    base: 53.48
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 56.76
  coverage:
    artifact_dirs: 42
    catalog_earned: 73.8
    catalog_earned_first_party: 8.0
    catalog_gap: 41.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 74.5
    contract_governance: 22.0
    contract_quality: 60.3
    developer_ergonomics: 50.5
    discoverability: 76.7
    operational_transparency: 23.8
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 56.8
  provenance:
    conformance: derived
    mcp: unknown
    skills: unknown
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
    applies: true
    score: 33.3
screenshot: https://apis.io/screenshots/atako-ai/atako-ai-2026-12-08T193128.png
security:
- kind: authentication
  name: Atako Authentication
  slug: atako-ai-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: Atako Domain Security
  slug: atako-ai-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: atako-ai
tags:
- Artificial Intelligence
- Autonomous Agents
- Platform
- Software-as-a-Service
- Workforce
website: https://atako.ai/
---
