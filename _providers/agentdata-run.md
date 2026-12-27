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
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: false
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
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
    protected_resource_metadata: verified
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 32.4
  scored_at: '2026-12-26'
api_count: 2
apis:
- description: REST API providing company data for AI agents, including company profiles, tools, and contacts.
  name: AgentData API
  slug: agentdata-api
- baseURL: https://agentdata.run
  baseurl_source: declared
  conformant_ops: 0
  description: 'AgentData API as documented publicly: 11 operations. Contract generated from the documentation by API Evangelist (2026-11-01); not the provider''s own document.'
  name: AgentData API
  slug: agentdata-run-api
artifact_total: 5
common:
- group: other
  href: https://artifacts.apis.io/agentdata-run/capabilities/agentdata-run-capability-edges.yml
  title: AgentData Business Capability Map
  type: CapabilityMap
  url: capabilities/agentdata-run-capability-edges.yml
- group: commercial
  href: https://artifacts.apis.io/agentdata-run/plans/agentdata-run-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/agentdata-run-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/agentdata-run/rules/agentdata-run-rules.yml
  title: ''
  type: Spectral
  url: rules/agentdata-run-rules.yml
- group: design
  href: https://artifacts.apis.io/agentdata-run/vocabulary/agentdata-run-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/agentdata-run-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/agentdata-run/conformance/agentdata-run-conformance.yml
  title: ''
  type: Conformance
  url: conformance/agentdata-run-conformance.yml
- group: agent
  href: https://artifacts.apis.io/agentdata-run/llms/agentdata-run-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/agentdata-run-llms.txt
- group: agent
  href: https://artifacts.apis.io/agentdata-run/well-known/agentdata-run-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/agentdata-run-well-known.yml
- group: other
  href: https://artifacts.apis.io/agentdata-run/hosts/agentdata-run-hosts.yml
  title: ''
  type: Hosts
  url: hosts/agentdata-run-hosts.yml
- group: other
  href: https://artifacts.apis.io/agentdata-run/vendors/agentdata-run-vendors.yml
  title: ''
  type: Vendors
  url: vendors/agentdata-run-vendors.yml
- group: build
  href: https://artifacts.apis.io/agentdata-run/packages/agentdata-run-packages.yml
  title: ''
  type: SDKs
  url: packages/agentdata-run-packages.yml
- group: build
  href: https://artifacts.apis.io/agentdata-run/packages/agentdata-run-packages.yml
  title: ''
  type: Packages
  url: packages/agentdata-run-packages.yml
- group: auth
  href: https://artifacts.apis.io/agentdata-run/security/agentdata-run-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/agentdata-run-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://agentdata.run/
- group: docs
  title: ''
  type: Documentation
  url: https://useagentdata.com/docs
- group: commercial
  title: ''
  type: Pricing
  url: https://useagentdata.com/pricing
- group: start
  title: ''
  type: SignUp
  url: https://useagentdata.com/signup
- group: company
  title: ''
  type: About
  url: https://useagentdata.com/about
- group: company
  title: ''
  type: Blog
  url: https://useagentdata.com/blog
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://useagentdata.com/legal/privacy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://useagentdata.com/legal/terms
- group: commercial
  href: https://artifacts.apis.io/agentdata-run/terms/agentdata-run-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/agentdata-run-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/agentdata-run/privacy/agentdata-run-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/agentdata-run-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/agentdata-run/eligibility/agentdata-run-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/agentdata-run-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/agentdata-run/ai-preferences/agentdata-run-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/agentdata-run-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/agentdata-run/data-license/agentdata-run-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/agentdata-run-data-license.yml
coverage:
  detail: the company publishes developer documentation but serves no machine-readable contract from it
  evidence:
  - status: 200
    url: https://agentdata.run/
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-10-31'
description: AgentData provides a platform that aggregates company data for AI agents and growth teams, showing what a company does, the tools it runs, how to reach it, and recent changes. Built by Nick and Duda Timms in the UK, the service offers live data, pricing information, documentation, and APIs, with a focus on transparency and data quality.
layout: provider
modified: '2026-10-31'
name: AgentData
nav: Providers
network: true
overview: 'AgentData is listed with 2 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Company.


  The AgentData catalog on APIs.io includes 1 Spectral governance ruleset.


  AgentData''s developer surface includes documentation, pricing, signup flow, engineering blog, and 21 more developer resources.'
plans:
- name: AgentData Plans Pricing
  plan_count: 3
  slug: agentdata-run-plans-pricing
random_paper: 3
rules:
- authorship: generated
  effective_rule_count: 53
  extends:
  - spectral:oas
  name: AgentData API Rules
  rule_count: 12
  severity_counts:
    error: 10
    hint: 0
    info: 1
    warn: 1
  slug: agentdata-run-rules
score:
  band: thin
  composite: 31.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.71
      facet: regulatory
      mean: 15.1
      score: 19.8
      weight: 0.15
    base: 30.51
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 31.22
  coverage:
    artifact_dirs: 22
    catalog_earned: 42.8
    catalog_earned_first_party: 12.0
    catalog_gap: 72.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 76.6
    contract_governance: 22.0
    contract_quality: 14.6
    developer_ergonomics: 18.6
    discoverability: 51.8
    operational_transparency: 0.0
  previous_composite: 31.2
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
    score: 19.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/agentdata-run/agentdata-run-2026-12-08T091631.png
security:
- kind: domain-security
  name: AgentData Domain Security
  slug: agentdata-run-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: agentdata-run
tags:
- Company
website: https://agentdata.run/
---
