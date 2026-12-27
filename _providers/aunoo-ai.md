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
    agent_skills: documented
    agentic_access: false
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
    markdown_negotiation: true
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
    unattended_agent_grants: served
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 23.8
  scored_at: '2026-12-26'
api_count: 2
apis:
- description: Aunoo Skills is a thin MCP / REST wrapper over Aunoo's tool palette, providing sentiment analysis, forecasting, and other AI-driven insights.
  name: Aunoo Skills API
  slug: aunoo-skills-api
artifact_total: 6
common:
- group: commercial
  href: https://artifacts.apis.io/aunoo-ai/plans/aunoo-ai-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/aunoo-ai-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/aunoo-ai/rules/aunoo-ai-rules.yml
  title: ''
  type: Spectral
  url: rules/aunoo-ai-rules.yml
- group: design
  href: https://artifacts.apis.io/aunoo-ai/json-ld/aunoo-ai-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/aunoo-ai-context.jsonld
- group: design
  href: https://artifacts.apis.io/aunoo-ai/vocabulary/aunoo-ai-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/aunoo-ai-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/aunoo-ai/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/aunoo-ai/data-model/aunoo-ai-data-model.yml
  title: ''
  type: DataModel
  url: data-model/aunoo-ai-data-model.yml
- group: design
  href: https://artifacts.apis.io/aunoo-ai/errors/aunoo-ai-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/aunoo-ai-problem-types.yml
- group: design
  href: https://artifacts.apis.io/aunoo-ai/conformance/aunoo-ai-conformance.yml
  title: ''
  type: Conformance
  url: conformance/aunoo-ai-conformance.yml
- group: agent
  href: https://artifacts.apis.io/aunoo-ai/llms/aunoo-ai-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/aunoo-ai-llms.txt
- group: auth
  href: https://artifacts.apis.io/aunoo-ai/well-known/aunoo-ai-saas-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/aunoo-ai-saas-security.txt
- group: auth
  href: https://artifacts.apis.io/aunoo-ai/well-known/aunoo-ai-agentic-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/aunoo-ai-agentic-security.txt
- group: agent
  href: https://artifacts.apis.io/aunoo-ai/well-known/aunoo-ai-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/aunoo-ai-well-known.yml
- group: other
  href: https://artifacts.apis.io/aunoo-ai/hosts/aunoo-ai-hosts.yml
  title: ''
  type: Hosts
  url: hosts/aunoo-ai-hosts.yml
- group: auth
  href: https://artifacts.apis.io/aunoo-ai/security/aunoo-ai-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/aunoo-ai-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://aunoo.ai/
- group: commercial
  title: ''
  type: Pricing
  url: https://aunoo.ai/pricing
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/AuNooAI
coverage:
  detail: the company serves an API surface but requires credentials before any description of it can be read
  evidence:
  - status: null
    url: https://agentic.aunoo.ai/openapi.json
  - status: null
    url: https://saas.aunoo.ai/openapi.json
  - status: 401
    url: https://agentic.aunoo.ai/mcp
  - status: 401
    url: https://saas.aunoo.ai/mcp
  - status: 401
    url: https://agentic.aunoo.ai/api/graphql
  - status: 401
    url: https://saas.aunoo.ai/api/graphql
  reason: partner-login
  state: gated
created: '2026-11-02'
description: AuNoo AI provides open strategic intelligence solutions, offering AI‑driven analytics, risk assessment, and narrative generation for organizations. Their platform delivers real‑time insights, customizable dashboards, and open‑source tools to help users understand emerging trends and make data‑informed decisions.
image: https://framerusercontent.com/images/30z0pYhLwODVMgkumpdpg5SEj4.png
jsonld:
- class_count: 2
  name: Aunoo Ai Context
  property_count: 6
  slug: aunoo-ai-context
layout: provider
modified: '2026-11-02'
name: AuNoo AI
nav: Providers
network: true
overview: 'AuNoo AI publishes 2 API contracts, indexed on the [APIs.io](https://apis.io/) network as 1 API. Tagged areas include Artificial Intelligence, Analytics, Intelligence, Software-as-a-Service, and Open Source.


  The AuNoo AI catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  AuNoo AI''s developer surface includes pricing and 16 more developer resources.'
plans:
- name: AuNoo AI Plans Pricing
  plan_count: 3
  slug: aunoo-ai-plans-pricing
random_paper: 33
rules:
- authorship: generated
  effective_rule_count: 88
  extends:
  - spectral:oas
  name: AuNoo AI API Rules
  rule_count: 47
  severity_counts:
    error: 44
    hint: 0
    info: 2
    warn: 1
  slug: aunoo-ai-rules
score:
  band: emerging
  composite: 21.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.09
      facet: regulatory
      mean: 15.1
      score: 15.7
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 22.0
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 21.39
  coverage:
    artifact_dirs: 20
    catalog_earned: 59.8
    catalog_earned_first_party: 12.0
    catalog_gap: 55.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 34.0
    contract_governance: 22.0
    contract_quality: 7.9
    developer_ergonomics: 1.7
    discoverability: 83.9
    operational_transparency: 14.3
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 21.4
  provenance:
    conformance: derived
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 15.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/aunoo-ai/aunoo-ai-2026-12-08T193304.png
security:
- kind: domain-security
  name: AuNoo AI Domain Security
  slug: aunoo-ai-domain-security
  summary_line: TLSv1.3 · HSTS
skill_count: 1
skills:
- name: aunoo-ai-run-workspace-tool
  slug: aunoo-ai-run-workspace-tool
  url: https://artifacts.apis.io/aunoo-ai/skills/aunoo-ai-run-workspace-tool.md
slug: aunoo-ai
tags:
- Artificial Intelligence
- Analytics
- Intelligence
- Software-as-a-Service
- Open Source
website: https://aunoo.ai/
---
