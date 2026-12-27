---
access_model:
  confidence: medium
  gated: none
  gated_source:
  - onboarding
  label: Free · Self-serve signup
  onboarding: self-serve
  pricing: free
  public: false
  source:
  - plans
  - authentication
  - security
  trial: false
  try_now: true
agent_readiness:
  band: agent-ready
  dimensions:
    agent_card: flavored
    agent_skills: false
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: bearer
    cli: na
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
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: partial
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: verified
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 32.8
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 1
  human_in_the_loop: 0
  name: SitePulsar Agentic Access
  operation_count: 4
  slug: sitepulsar-ai-agentic-access
  summary_line: 4 operations · 1 acting
api_count: 1
apis:
- baseURL: https://www.sitepulsar.ai
  baseurl_source: declared
  description: The Audit API from SitePulsar — 4 operation(s) for audit.
  name: SitePulsar Audit API
  slug: sitepulsar-ai-audit-api
artifact_total: 11
common:
- group: agent
  href: https://artifacts.apis.io/sitepulsar-ai/agentic-access/sitepulsar-ai-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/sitepulsar-ai-agentic-access.yml
- group: commercial
  href: https://artifacts.apis.io/sitepulsar-ai/plans/sitepulsar-ai-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/sitepulsar-ai-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/sitepulsar-ai/rules/sitepulsar-ai-rules.yml
  title: ''
  type: Spectral
  url: rules/sitepulsar-ai-rules.yml
- group: design
  href: https://artifacts.apis.io/sitepulsar-ai/json-ld/sitepulsar-ai-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/sitepulsar-ai-context.jsonld
- group: design
  href: https://artifacts.apis.io/sitepulsar-ai/vocabulary/sitepulsar-ai-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/sitepulsar-ai-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/sitepulsar-ai/data-model/sitepulsar-ai-data-model.yml
  title: ''
  type: DataModel
  url: data-model/sitepulsar-ai-data-model.yml
- group: design
  href: https://artifacts.apis.io/sitepulsar-ai/errors/sitepulsar-ai-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/sitepulsar-ai-problem-types.yml
- group: design
  href: https://artifacts.apis.io/sitepulsar-ai/conformance/sitepulsar-ai-conformance.yml
  title: ''
  type: Conformance
  url: conformance/sitepulsar-ai-conformance.yml
- group: agent
  href: https://artifacts.apis.io/sitepulsar-ai/llms/sitepulsar-ai-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/sitepulsar-ai-llms.txt
- group: other
  href: https://artifacts.apis.io/sitepulsar-ai/a2a/sitepulsar-ai-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/sitepulsar-ai-a2a.yml
- group: agent
  href: https://artifacts.apis.io/sitepulsar-ai/well-known/sitepulsar-ai-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/sitepulsar-ai-well-known.yml
- group: other
  href: https://artifacts.apis.io/sitepulsar-ai/hosts/sitepulsar-ai-hosts.yml
  title: ''
  type: Hosts
  url: hosts/sitepulsar-ai-hosts.yml
- group: other
  href: https://artifacts.apis.io/sitepulsar-ai/vendors/sitepulsar-ai-vendors.yml
  title: ''
  type: Vendors
  url: vendors/sitepulsar-ai-vendors.yml
- group: start
  title: ''
  type: Login
  url: https://www.sitepulsar.ai/login
- group: auth
  href: https://artifacts.apis.io/sitepulsar-ai/authentication/sitepulsar-ai-authentication.yml
  title: ''
  type: Authentication
  url: authentication/sitepulsar-ai-authentication.yml
- group: auth
  href: https://artifacts.apis.io/sitepulsar-ai/security/sitepulsar-ai-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/sitepulsar-ai-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://sitepulsar.ai/
- group: docs
  title: ''
  type: Documentation
  url: https://sitepulsar.ai/AGENTS.md
- group: commercial
  title: ''
  type: Pricing
  url: https://sitepulsar.ai/pricing
- group: commercial
  title: ''
  type: TermsOfService
  url: https://sitepulsar.ai/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://sitepulsar.ai/privacy
- group: operate
  title: ''
  type: Support
  url: https://sitepulsar.ai/contact
created: '2026-11-25'
description: SitePulsar provides an Agent Readiness audit platform that scores how findable, readable, and usable a brand is for AI answer engines and autonomous agents. It crawls websites, queries major AI models, analyses structured data, and delivers a 0–100 score across FIND, READ, and USE pillars, offering actionable recommendations for improving AI visibility and agent interaction. The service includes pricing plans, a how‑it‑works guide, and an MCP server for integration.
image: https://www.sitepulsar.ai/opengraph-image?b7e225869aafd256
json_schemas:
- name: AuditInput
  property_count: 2
  slug: sitepulsar-ai-audit-input
- name: AuditResult
  property_count: 9
  slug: sitepulsar-ai-audit-result
- name: AuditStarted
  property_count: 1
  slug: sitepulsar-ai-audit-started
- name: AuditStatus
  property_count: 5
  slug: sitepulsar-ai-audit-status
jsonld:
- class_count: 5
  name: Sitepulsar Ai Context
  property_count: 17
  slug: sitepulsar-ai-context
layout: provider
modified: '2026-11-25'
name: SitePulsar
nav: Providers
network: true
overview: 'SitePulsar publishes 1 API contract indexed on the [APIs.io](https://apis.io/) network: Audit API. Tagged areas include Artificial Intelligence, Agent Readiness, Auditing, Software-as-a-Service, and Analytics.


  The SitePulsar catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  SitePulsar''s developer surface includes authentication, documentation, pricing, support, and 18 more developer resources.'
plans:
- name: SitePulsar Plans Pricing
  plan_count: 1
  slug: sitepulsar-ai-plans-pricing
random_paper: 27
rules:
- authorship: generated
  effective_rule_count: 97
  extends:
  - spectral:oas
  name: SitePulsar API Rules
  rule_count: 56
  severity_counts:
    error: 54
    hint: 0
    info: 1
    warn: 1
  slug: sitepulsar-ai-rules
score:
  band: developing
  composite: 44.4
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
    base: 44.6
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 44.38
  coverage:
    artifact_dirs: 21
    catalog_earned: 70.8
    catalog_earned_first_party: 8.0
    catalog_gap: 44.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 53.2
    contract_governance: 22.0
    contract_quality: 75.5
    developer_ergonomics: 25.6
    discoverability: 73.2
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 44.4
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 1
    mcp: derived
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
security:
- kind: authentication
  name: SitePulsar Authentication
  slug: sitepulsar-ai-authentication
  summary_line: apiKey/http · 2 schemes
- kind: domain-security
  name: SitePulsar Domain Security
  slug: sitepulsar-ai-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: sitepulsar-ai
tags:
- Artificial Intelligence
- Agent Readiness
- Auditing
- Software-as-a-Service
- Analytics
website: https://sitepulsar.ai/
---
