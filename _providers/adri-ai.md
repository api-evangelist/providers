---
access_model:
  confidence: medium
  label: Freemium
  onboarding: unknown
  pricing: freemium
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
    agentic_access: false
    agentic_commerce: false
    auth_clarity: bearer
    cli: quarter
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: derived
    event_surface_described: false
    idempotency: derived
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
  score: 9.6
  scored_at: '2026-12-26'
api_count: 1
artifact_total: 5
common:
- group: agent
  href: https://artifacts.apis.io/adri-ai/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: commercial
  href: https://artifacts.apis.io/adri-ai/plans/adri-ai-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/adri-ai-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/adri-ai/rules/adri-ai-rules.yml
  title: ''
  type: Spectral
  url: rules/adri-ai-rules.yml
- group: design
  href: https://artifacts.apis.io/adri-ai/json-ld/adri-ai-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/adri-ai-context.jsonld
- group: design
  href: https://artifacts.apis.io/adri-ai/vocabulary/adri-ai-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/adri-ai-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/adri-ai/data-model/adri-ai-data-model.yml
  title: ''
  type: DataModel
  url: data-model/adri-ai-data-model.yml
- group: build
  href: https://artifacts.apis.io/adri-ai/cli/adri-ai-cli.yml
  title: ''
  type: CLI
  url: cli/adri-ai-cli.yml
- group: design
  href: https://artifacts.apis.io/adri-ai/conventions/adri-ai-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/adri-ai-conventions.yml
- group: design
  href: https://artifacts.apis.io/adri-ai/conventions/adri-ai-conventions.yml
  title: ''
  type: Conventions
  url: conventions/adri-ai-conventions.yml
- group: auth
  href: https://artifacts.apis.io/adri-ai/authentication/adri-ai-authentication.yml
  title: ''
  type: Authentication
  url: authentication/adri-ai-authentication.yml
- group: design
  href: https://artifacts.apis.io/adri-ai/errors/adri-ai-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/adri-ai-problem-types.yml
- group: design
  href: https://artifacts.apis.io/adri-ai/conformance/adri-ai-conformance.yml
  title: ''
  type: Conformance
  url: conformance/adri-ai-conformance.yml
- group: agent
  href: https://artifacts.apis.io/adri-ai/well-known/adri-ai-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/adri-ai-well-known.yml
- group: other
  href: https://artifacts.apis.io/adri-ai/hosts/adri-ai-hosts.yml
  title: ''
  type: Hosts
  url: hosts/adri-ai-hosts.yml
- group: other
  href: https://artifacts.apis.io/adri-ai/vendors/adri-ai-vendors.yml
  title: ''
  type: Vendors
  url: vendors/adri-ai-vendors.yml
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.getadri.ai/privacy-policy
- group: commercial
  title: ''
  type: Pricing
  url: https://www.getadri.ai/pricing
- group: start
  title: ''
  type: Login
  url: https://www.getadri.ai/login
- group: company
  title: ''
  type: Blog
  url: https://www.getadri.ai/blog
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.getadri.ai/adri-mcp-server/agent-booster-setup
- group: docs
  title: ''
  type: Documentation
  url: https://docs.getadri.ai/
- group: auth
  href: https://artifacts.apis.io/adri-ai/security/adri-ai-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/adri-ai-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.getadri.ai/
created: '2026-12-06'
description: Adri AI offers AI‑driven agents that support the SAP development workflow, including research of SAP objects, generation and execution of ABAP/CAP/RAP code, and assistance with SAP configuration and migration to S/4HANA. The platform provides tools such as a Research Agent, Code Agent, VS Code extensions, and an MCP server that run ATC checks, identify deprecated objects, and generate production‑ready code, tests, documentation, and transport requests for enterprise SAP customers.
image: https://www.getadri.ai/assets/marketing/images/og-thumbnail-adri-ai.png
jsonld:
- class_count: 120
  name: Adri Ai Context
  property_count: 310
  slug: adri-ai-context
layout: provider
modified: '2026-12-06'
name: Adri AI
nav: Providers
network: true
overview: 'Adri AI publishes 1 API contract indexed on the [APIs.io](https://apis.io/) network. Tagged areas include SAP Development, AI Agents, ERP Migration, ABAP, and S/4HANA.


  The Adri AI catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Adri AI''s developer surface includes CLI, authentication, pricing, engineering blog, getting-started guide, documentation, and 17 more developer resources.'
plans:
- name: Adri AI Plans Pricing
  plan_count: 4
  slug: adri-ai-plans-pricing
random_paper: 23
rules:
- authorship: generated
  effective_rule_count: 81
  extends:
  - spectral:oas
  name: Adri AI API Rules
  rule_count: 40
  severity_counts:
    error: 22
    hint: 0
    info: 1
    warn: 17
  slug: adri-ai-rules
score:
  band: thin
  composite: 38.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.15
      facet: regulatory
      mean: 15.1
      score: 16.1
      weight: 0.15
    - against: peer mean
      contribution: 5.4
      facet: upsert
      mean: 7.06
      score: 61.1
      weight: 0.1
    base: 32.58
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 38.13
  coverage:
    artifact_dirs: 23
    catalog_earned: 55.8
    catalog_earned_first_party: 12.0
    catalog_gap: 59.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 53.2
    contract_governance: 22.0
    contract_quality: 17.5
    developer_ergonomics: 50.5
    discoverability: 48.2
    operational_transparency: 0.0
  previous_composite: 38.1
  provenance:
    conformance: derived
    mcp: derived
    skills: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 16.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 61.1
screenshot: https://apis.io/screenshots/adri-ai/adri-ai-2026-12-08T091224.png
security:
- kind: authentication
  name: Adri AI Authentication
  slug: adri-ai-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: Adri AI Domain Security
  slug: adri-ai-domain-security
  summary_line: TLSv1.3 · HSTS
slug: adri-ai
tags:
- SAP Development
- AI Agents
- ERP Migration
- ABAP
- S/4HANA
website: https://www.getadri.ai/
---
