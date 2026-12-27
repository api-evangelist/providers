---
access_model:
  confidence: medium
  gated: none
  gated_source:
  - onboarding
  label: Paid (free trial) · Self-serve signup
  onboarding: self-serve
  pricing: paid
  public: false
  source:
  - plans
  - authentication
  - security
  trial: true
  try_now: true
agent_readiness:
  band: agent-ready
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: bearer
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: na
    dynamic_client_registration: false
    error_semantics: verified
    event_surface_described: false
    idempotency: na
    markdown_negotiation: true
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
    reversibility_documented: na
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 29.8
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 0
  human_in_the_loop: 0
  name: Revinho Agentic Access
  operation_count: 8
  slug: revinho-com-agentic-access
  summary_line: 8 operations
api_count: 1
apis:
- baseURL: https://www.revinho.com
  baseurl_source: declared
  description: Public machine-readable API directories.
  name: Revinho Discovery API
  slug: revinho-com-discovery-api
- baseURL: https://www.revinho.com
  baseurl_source: declared
  description: Authenticated, read-only workspace intelligence.
  name: Revinho Workspace reports API
  slug: revinho-com-workspace-reports-api
artifact_total: 14
common:
- group: other
  href: https://artifacts.apis.io/revinho-com/capabilities/revinho-com-capability-edges.yml
  title: Revinho Business Capability Map
  type: CapabilityMap
  url: capabilities/revinho-com-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/revinho-com/agentic-access/revinho-com-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/revinho-com-agentic-access.yml
- group: commercial
  href: https://artifacts.apis.io/revinho-com/plans/revinho-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/revinho-com-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/revinho-com/rules/revinho-com-rules.yml
  title: ''
  type: Spectral
  url: rules/revinho-com-rules.yml
- group: design
  href: https://artifacts.apis.io/revinho-com/json-ld/revinho-com-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/revinho-com-context.jsonld
- group: design
  href: https://artifacts.apis.io/revinho-com/vocabulary/revinho-com-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/revinho-com-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/revinho-com/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/revinho-com/data-model/revinho-com-data-model.yml
  title: ''
  type: DataModel
  url: data-model/revinho-com-data-model.yml
- group: design
  href: https://artifacts.apis.io/revinho-com/errors/revinho-com-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/revinho-com-problem-types.yml
- group: design
  href: https://artifacts.apis.io/revinho-com/conformance/revinho-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/revinho-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/revinho-com/llms/revinho-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/revinho-com-llms.txt
- group: other
  href: https://artifacts.apis.io/revinho-com/hosts/revinho-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/revinho-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/revinho-com/vendors/revinho-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/revinho-com-vendors.yml
- group: auth
  title: ''
  type: Security
  url: https://www.revinho.com/security
- group: start
  title: ''
  type: Login
  url: https://www.revinho.com/auth/sign-in
- group: auth
  href: https://artifacts.apis.io/revinho-com/authentication/revinho-com-authentication.yml
  title: ''
  type: Authentication
  url: authentication/revinho-com-authentication.yml
- group: auth
  href: https://artifacts.apis.io/revinho-com/security/revinho-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/revinho-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.revinho.com/
- group: docs
  title: ''
  type: Documentation
  url: https://www.revinho.com/docs
- group: commercial
  title: ''
  type: Pricing
  url: https://www.revinho.com/pricing
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.revinho.com/privacy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.revinho.com/terms
- group: operate
  title: ''
  type: Support
  url: https://www.revinho.com/contact
created: '2026-11-23'
description: Revinho provides a platform that connects Google Analytics, Stripe, and Search Console data to help software businesses understand what drives revenue, growth, and user behavior. It offers field guides, dashboards, and tools for diagnosing changes in traffic, conversions, and financial metrics, enabling agents and product teams to make data‑driven decisions.
image: https://www.revinho.com/og.png
json_schemas:
- name: FunnelsData
  property_count: 6
  slug: revinho-com-funnels-data
- name: GrowthData
  property_count: 12
  slug: revinho-com-growth-data
- name: OverviewData
  property_count: 11
  slug: revinho-com-overview-data
- name: PagesData
  property_count: 8
  slug: revinho-com-pages-data
- name: ReportEnvelope
  property_count: 9
  slug: revinho-com-report-envelope
- name: RevenueData
  property_count: 13
  slug: revinho-com-revenue-data
jsonld:
- class_count: 8
  name: Revinho Com Context
  property_count: 46
  slug: revinho-com-context
layout: provider
modified: '2026-11-23'
name: Revinho
nav: Providers
network: true
overview: 'Revinho publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 2 APIs: Discovery API and Workspace reports API. Tagged areas include Analytics, Revenue, Growth, Data Platform, and Software-as-a-Service.


  The Revinho catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Revinho''s developer surface includes authentication, documentation, pricing, support, and 19 more developer resources.'
plans:
- name: Revinho Plans Pricing
  plan_count: 2
  slug: revinho-com-plans-pricing
random_paper: 7
rules:
- authorship: generated
  effective_rule_count: 88
  extends:
  - spectral:oas
  name: Revinho API Rules
  rule_count: 47
  severity_counts:
    error: 45
    hint: 0
    info: 1
    warn: 1
  slug: revinho-com-rules
score:
  band: developing
  composite: 47.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.54
      facet: regulatory
      mean: 15.1
      score: 25.4
      weight: 0.15
    base: 45.59
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 47.14
  coverage:
    artifact_dirs: 22
    catalog_earned: 70.8
    catalog_earned_first_party: 8.0
    catalog_gap: 44.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 53.2
    contract_governance: 22.0
    contract_quality: 69.5
    developer_ergonomics: 31.9
    discoverability: 73.2
    operational_transparency: 9.5
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 47.1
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
    score: 25.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: this provider''s published contracts declare no write operations, and a read-only API cannot create-or-update. Excluded from the denominator, not zeroed.'
    reason: read_only
security:
- kind: authentication
  name: Revinho Authentication
  slug: revinho-com-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: Revinho Domain Security
  slug: revinho-com-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: revinho-com
tags:
- Analytics
- Revenue
- Growth
- Data Platform
- Software-as-a-Service
website: https://www.revinho.com/
---
