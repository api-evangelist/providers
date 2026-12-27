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
    operation_distinctiveness: na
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
  score: 31.0
  scored_at: '2026-12-26'
api_count: 2
apis:
- description: Tommos API provides endpoints for managing sales agents, workspaces and CRM integrations.
  name: Tommos API
  slug: tommos-api
- description: Tommos API as documented publicly. Contract generated from the documentation by API Evangelist (2026-11-26); not the provider's own document.
  name: Tommos API
  slug: tommos-ai-api
artifact_total: 5
common:
- group: commercial
  href: https://artifacts.apis.io/tommos-ai/plans/tommos-ai-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/tommos-ai-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/tommos-ai/rules/tommos-ai-rules.yml
  title: ''
  type: Spectral
  url: rules/tommos-ai-rules.yml
- group: design
  href: https://artifacts.apis.io/tommos-ai/vocabulary/tommos-ai-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/tommos-ai-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/tommos-ai/conformance/tommos-ai-conformance.yml
  title: ''
  type: Conformance
  url: conformance/tommos-ai-conformance.yml
- group: agent
  href: https://artifacts.apis.io/tommos-ai/llms/tommos-ai-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/tommos-ai-llms.txt
- group: agent
  href: https://artifacts.apis.io/tommos-ai/well-known/tommos-ai-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/tommos-ai-well-known.yml
- group: other
  href: https://artifacts.apis.io/tommos-ai/hosts/tommos-ai-hosts.yml
  title: ''
  type: Hosts
  url: hosts/tommos-ai-hosts.yml
- group: other
  href: https://artifacts.apis.io/tommos-ai/vendors/tommos-ai-vendors.yml
  title: ''
  type: Vendors
  url: vendors/tommos-ai-vendors.yml
- group: auth
  href: https://artifacts.apis.io/tommos-ai/security/tommos-ai-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/tommos-ai-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://tommos.ai/
- group: docs
  title: ''
  type: Documentation
  url: https://tommos.ai/guides
- group: docs
  title: ''
  type: APIReference
  url: https://tommos.ai/crm
- group: start
  title: ''
  type: GettingStarted
  url: https://tommos.ai/use-cases
- group: company
  title: ''
  type: Blog
  url: https://tommos.ai/blog
- group: commercial
  title: ''
  type: Pricing
  url: https://tommos.ai/pricing
- group: start
  title: ''
  type: SignUp
  url: https://tommos.ai/signup
- group: commercial
  title: ''
  type: TermsOfService
  url: https://tommos.ai/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://tommos.ai/privacy
created: '2026-11-26'
description: Tommos provides AI‑powered sales agents that automate B2B inquiry handling from the first reply through contract signing. Their platform integrates with CRM systems, offers customizable sales processes, and includes features such as automated follow‑ups, document generation, and real‑time analytics. Designed for founder‑led companies, Tommos aims to ensure no lead is missed or delayed, giving teams full control over decisions while accelerating revenue cycles.
image: https://tommos.ai/opengraph-image?e00845017bd12432
layout: provider
modified: '2026-11-26'
name: Tommos
nav: Providers
network: true
overview: 'Tommos is listed with 2 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Artificial Intelligence, Sales, Automation, B2B, and CRM.


  The Tommos catalog on APIs.io includes 1 Spectral governance ruleset.


  Tommos'' developer surface includes documentation, API reference, getting-started guide, engineering blog, pricing, signup flow, and 12 more developer resources.'
plans:
- name: Tommos Plans Pricing
  plan_count: 3
  slug: tommos-ai-plans-pricing
random_paper: 38
rules:
- authorship: generated
  effective_rule_count: 67
  extends:
  - spectral:oas
  name: Tommos API Rules
  rule_count: 26
  severity_counts:
    error: 24
    hint: 0
    info: 1
    warn: 1
  slug: tommos-ai-rules
score:
  band: thin
  composite: 30.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.49
      facet: regulatory
      mean: 15.1
      score: 18.4
      weight: 0.15
    base: 30.13
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 30.62
  coverage:
    artifact_dirs: 15
    catalog_earned: 49.8
    catalog_earned_first_party: 12.0
    catalog_gap: 65.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 61.7
    contract_governance: 22.0
    contract_quality: 10.7
    developer_ergonomics: 30.2
    discoverability: 64.3
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 30.6
  provenance:
    conformance: derived
    contracts:
      callable: 0.0
      derived: 1
      marker_coverage: 100.0
      total: 1
    mcp: unknown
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
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Tommos Domain Security
  slug: tommos-ai-domain-security
  summary_line: TLSv1.3 · HSTS
slug: tommos-ai
tags:
- Artificial Intelligence
- Sales
- Automation
- B2B
- CRM
- Platform
website: https://tommos.ai/
---
