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
  score: 19.3
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 1
  human_in_the_loop: 0
  name: EvalEgress (Ingenious AI) Agentic Access
  operation_count: 5
  slug: evalscope-getingeniousai-com-agentic-access
  summary_line: 5 operations · 1 acting
api_count: 1
apis:
- baseURL: https://evalscope.getingeniousai.com
  baseurl_source: declared
  description: 'EvalEgress (EvalScope) eval-to-production boundary exposure scanning API from Ingenious AI: a health check, a metered scan endpoint that scores eval-agent reachability (secret-like patterns, permissiv'
  name: EvalScope API
  slug: evalscope-api
artifact_total: 6
common:
- group: auth
  href: https://artifacts.apis.io/evalscope-getingeniousai-com/well-known/evalscope-getingeniousai-com-breachhunter-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/evalscope-getingeniousai-com-breachhunter-security.txt
- group: auth
  href: https://artifacts.apis.io/evalscope-getingeniousai-com/well-known/evalscope-getingeniousai-com-authgateway-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/evalscope-getingeniousai-com-authgateway-security.txt
- group: agent
  href: https://artifacts.apis.io/evalscope-getingeniousai-com/agentic-access/evalscope-getingeniousai-com-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/evalscope-getingeniousai-com-agentic-access.yml
- group: commercial
  href: https://artifacts.apis.io/evalscope-getingeniousai-com/plans/evalscope-getingeniousai-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/evalscope-getingeniousai-com-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/evalscope-getingeniousai-com/rules/evalscope-getingeniousai-com-rules.yml
  title: ''
  type: Spectral
  url: rules/evalscope-getingeniousai-com-rules.yml
- group: auth
  href: https://artifacts.apis.io/evalscope-getingeniousai-com/authentication/evalscope-getingeniousai-com-authentication.yml
  title: ''
  type: Authentication
  url: authentication/evalscope-getingeniousai-com-authentication.yml
- group: design
  href: https://artifacts.apis.io/evalscope-getingeniousai-com/errors/evalscope-getingeniousai-com-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/evalscope-getingeniousai-com-problem-types.yml
- group: design
  href: https://artifacts.apis.io/evalscope-getingeniousai-com/conformance/evalscope-getingeniousai-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/evalscope-getingeniousai-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/evalscope-getingeniousai-com/llms/evalscope-getingeniousai-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/evalscope-getingeniousai-com-llms.txt
- group: agent
  href: https://artifacts.apis.io/evalscope-getingeniousai-com/well-known/evalscope-getingeniousai-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/evalscope-getingeniousai-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/evalscope-getingeniousai-com/hosts/evalscope-getingeniousai-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/evalscope-getingeniousai-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/evalscope-getingeniousai-com/vendors/evalscope-getingeniousai-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/evalscope-getingeniousai-com-vendors.yml
- group: start
  title: ''
  type: Login
  url: https://evalscope.getingeniousai.com/login
- group: auth
  href: https://artifacts.apis.io/evalscope-getingeniousai-com/security/evalscope-getingeniousai-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/evalscope-getingeniousai-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://evalscope.getingeniousai.com
- group: docs
  title: ''
  type: Documentation
  url: https://evalscope.getingeniousai.com/docs
- group: start
  title: ''
  type: DeveloperPortal
  url: https://evalscope.getingeniousai.com/docs
- group: commercial
  title: ''
  type: Pricing
  url: https://evalscope.getingeniousai.com/pricing
- group: commercial
  title: ''
  type: TermsOfService
  url: https://evalscope.getingeniousai.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://evalscope.getingeniousai.com/privacy
- group: start
  title: ''
  type: SignUp
  url: https://evalscope.getingeniousai.com/signup
created: '2026-11-17'
description: EvalEgress (Ingenious AI) provides a real‑time boundary‑scanner that measures data egress during AI agent evaluations. It helps organizations identify and control unintended data leaks by scanning repository files, configuration texts, and other inputs without making network calls or accessing live systems. The service stores minimal metadata, redacts secret‑like values, and offers a free tier for quick assessments, with paid plans for deeper analysis and compliance reporting.
image: https://evalscope.getingeniousai.com/static/og-image.png
layout: provider
modified: '2026-12-04'
name: EvalEgress (Ingenious AI)
nav: Providers
network: true
overview: 'EvalEgress (Ingenious AI) publishes 1 API contract indexed on the [APIs.io](https://apis.io/) network: EvalScope API. Tagged areas include Company, Artificial Intelligence, Security, Data Protection, and Monitoring.


  The EvalEgress (Ingenious AI) catalog on APIs.io includes 1 Spectral governance ruleset.


  EvalEgress (Ingenious AI)''s developer surface includes authentication, documentation, pricing, signup flow, and 17 more developer resources.'
plans:
- name: EvalEgress (Ingenious AI) Plans Pricing
  plan_count: 3
  slug: evalscope-getingeniousai-com-plans-pricing
random_paper: 30
rules:
- authorship: generated
  effective_rule_count: 79
  extends:
  - spectral:oas
  name: EvalEgress (Ingenious AI) API Rules
  rule_count: 38
  severity_counts:
    error: 36
    hint: 0
    info: 1
    warn: 1
  slug: evalscope-getingeniousai-com-rules
score:
  band: developing
  composite: 43.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.28
      facet: regulatory
      mean: 15.1
      score: 23.6
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 42.93
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 43.5
  coverage:
    artifact_dirs: 18
    catalog_earned: 53.5
    catalog_earned_first_party: 12.0
    catalog_gap: 61.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 61.7
    contract_governance: 18.2
    contract_quality: 48.1
    developer_ergonomics: 30.2
    discoverability: 91.1
    operational_transparency: 9.5
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 43.5
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 100.0
      total: 1
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 23.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
security:
- kind: authentication
  name: EvalEgress (Ingenious AI) Authentication
  slug: evalscope-getingeniousai-com-authentication
  summary_line: 3 schemes
- kind: domain-security
  name: EvalEgress (Ingenious AI) Domain Security
  slug: evalscope-getingeniousai-com-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: evalscope-getingeniousai-com
tags:
- Company
- Artificial Intelligence
- Security
- Data Protection
- Monitoring
website: https://evalscope.getingeniousai.com
---
