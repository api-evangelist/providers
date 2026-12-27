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
    error_semantics: derived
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
    pagination_ratio: false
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
  score: 32.0
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Public REST API for Pocket Agent providing brain, memory, personas, etc.
  name: Pocket Agent REST API
  slug: pocket-agent-rest-api
- baseURL: https://aipocketagent.com/api/v1
  baseurl_source: declared
  description: PA is your brain. Bring any agent. This API exposes your brain files, memory tiers, personas, and privacy zones to any client that speaks REST. Authenticate with a `pa_live_` API key as a Bearer token
  name: Pocket Agent — Public REST API V1 API
  slug: pocket-agent-public-rest-api-v1-api
artifact_total: 5
common:
- group: commercial
  href: https://artifacts.apis.io/aipocketagent-com/plans/aipocketagent-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/aipocketagent-com-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/aipocketagent-com/rules/aipocketagent-com-rules.yml
  title: ''
  type: Spectral
  url: rules/aipocketagent-com-rules.yml
- group: design
  href: https://artifacts.apis.io/aipocketagent-com/errors/aipocketagent-com-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/aipocketagent-com-problem-types.yml
- group: design
  href: https://artifacts.apis.io/aipocketagent-com/conformance/aipocketagent-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/aipocketagent-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/aipocketagent-com/llms/aipocketagent-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/aipocketagent-com-llms.txt
- group: agent
  href: https://artifacts.apis.io/aipocketagent-com/well-known/aipocketagent-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/aipocketagent-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/aipocketagent-com/hosts/aipocketagent-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/aipocketagent-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/aipocketagent-com/vendors/aipocketagent-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/aipocketagent-com-vendors.yml
- group: start
  title: ''
  type: Login
  url: https://aipocketagent.com/app/login
- group: start
  title: ''
  type: GettingStarted
  url: https://aipocketagent.com/docs/getting-started
- group: auth
  href: https://artifacts.apis.io/aipocketagent-com/security/aipocketagent-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/aipocketagent-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://aipocketagent.com/
- group: docs
  title: ''
  type: Documentation
  url: https://aipocketagent.com/docs
- group: commercial
  title: ''
  type: Pricing
  url: https://aipocketagent.com/pricing
- group: commercial
  title: ''
  type: TermsOfService
  url: https://aipocketagent.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://aipocketagent.com/privacy
- group: commercial
  href: https://artifacts.apis.io/aipocketagent-com/terms/aipocketagent-com-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/aipocketagent-com-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/aipocketagent-com/privacy/aipocketagent-com-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/aipocketagent-com-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/aipocketagent-com/eligibility/aipocketagent-com-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/aipocketagent-com-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/aipocketagent-com/ai-preferences/aipocketagent-com-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/aipocketagent-com-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/aipocketagent-com/data-license/aipocketagent-com-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/aipocketagent-com-data-license.yml
created: '2026-11-01'
description: Pocket Agent provides an AI‑driven workspace that automates business tasks across tools. It offers a suite of agents for lead generation, sales outreach, content creation, research, and operations, targeting coaches, consultants, agencies, and small businesses. The platform integrates with existing workflows, allowing owners to deploy AI agents that remember business specifics, act only with approval, and streamline repetitive work, all for a flat monthly fee.
image: https://aipocketagent.com/og-share.png
layout: provider
modified: '2026-11-01'
name: Pocket Agent
nav: Providers
network: true
overview: 'Pocket Agent publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 2 APIs, including — Public REST API V1 API, and 1 more. Tagged areas include Artificial Intelligence, Automation, Business, Software-as-a-Service, and Productivity.


  The Pocket Agent catalog on APIs.io includes 1 Spectral governance ruleset.


  Pocket Agent''s developer surface includes getting-started guide, documentation, pricing, and 18 more developer resources.'
plans:
- name: Pocket Agent Plans Pricing
  plan_count: 6
  slug: aipocketagent-com-plans-pricing
random_paper: 19
rules:
- authorship: generated
  effective_rule_count: 51
  extends:
  - spectral:oas
  name: Pocket Agent API Rules
  rule_count: 10
  severity_counts:
    error: 8
    hint: 0
    info: 1
    warn: 1
  slug: aipocketagent-com-rules
score:
  band: thin
  composite: 39.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.34
      facet: regulatory
      mean: 15.1
      score: 17.4
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 39.68
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 39.32
  coverage:
    artifact_dirs: 20
    catalog_earned: 53.5
    catalog_earned_first_party: 12.0
    catalog_gap: 61.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 76.6
    contract_governance: 18.2
    contract_quality: 42.7
    developer_ergonomics: 20.9
    discoverability: 73.2
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 39.3
  provenance:
    conformance: derived
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 17.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/aipocketagent-com/aipocketagent-com-2026-12-08T092255.png
security:
- kind: domain-security
  name: Pocket Agent Domain Security
  slug: aipocketagent-com-domain-security
  summary_line: TLSv1.3 · HSTS
slug: aipocketagent-com
tags:
- Artificial Intelligence
- Automation
- Business
- Software-as-a-Service
- Productivity
website: https://aipocketagent.com/
---
