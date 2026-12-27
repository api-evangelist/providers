---
access_model:
  confidence: medium
  gated: none
  gated_source:
  - onboarding
  label: Freemium · Self-serve signup
  onboarding: self-serve
  pricing: freemium
  public: false
  source:
  - plans
  - authentication
  - security
  trial: false
  try_now: true
agent_readiness:
  band: agent-aware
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
  score: 19.9
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 1
  human_in_the_loop: 0
  name: WireWatch (Ingenious AI) Agentic Access
  operation_count: 3
  slug: wirewatch-getingeniousai-com-agentic-access
  summary_line: 3 operations · 1 acting
api_count: 1
apis:
- baseURL: https://wirewatch.getingeniousai.com
  baseurl_source: declared
  description: WireWatch core API from Ingenious AI for wire-transfer fraud prevention, exposing a health check, wire-instruction risk assessment creation and API usage reporting, authenticated with an X-API-Key hea
  name: WireWatch API
  slug: wirewatch-api
artifact_total: 7
common:
- group: agent
  href: https://artifacts.apis.io/wirewatch-getingeniousai-com/agentic-access/wirewatch-getingeniousai-com-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/wirewatch-getingeniousai-com-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/wirewatch-getingeniousai-com/authentication/wirewatch-getingeniousai-com-authentication.yml
  title: ''
  type: Authentication
  url: authentication/wirewatch-getingeniousai-com-authentication.yml
- group: design
  href: https://artifacts.apis.io/wirewatch-getingeniousai-com/rules/wirewatch-getingeniousai-com-rules.yml
  title: ''
  type: Spectral
  url: rules/wirewatch-getingeniousai-com-rules.yml
- group: design
  href: https://artifacts.apis.io/wirewatch-getingeniousai-com/conformance/wirewatch-getingeniousai-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/wirewatch-getingeniousai-com-conformance.yml
- group: commercial
  href: https://artifacts.apis.io/wirewatch-getingeniousai-com/plans/wirewatch-getingeniousai-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/wirewatch-getingeniousai-com-plans-pricing.yml
- group: agent
  href: https://artifacts.apis.io/wirewatch-getingeniousai-com/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: agent
  href: https://artifacts.apis.io/wirewatch-getingeniousai-com/llms/wirewatch-getingeniousai-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/wirewatch-getingeniousai-com-llms.txt
- group: auth
  href: https://artifacts.apis.io/wirewatch-getingeniousai-com/well-known/wirewatch-getingeniousai-com-breachhunter-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/wirewatch-getingeniousai-com-breachhunter-security.txt
- group: auth
  href: https://artifacts.apis.io/wirewatch-getingeniousai-com/well-known/wirewatch-getingeniousai-com-authgateway-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/wirewatch-getingeniousai-com-authgateway-security.txt
- group: agent
  href: https://artifacts.apis.io/wirewatch-getingeniousai-com/well-known/wirewatch-getingeniousai-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/wirewatch-getingeniousai-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/wirewatch-getingeniousai-com/hosts/wirewatch-getingeniousai-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/wirewatch-getingeniousai-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/wirewatch-getingeniousai-com/vendors/wirewatch-getingeniousai-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/wirewatch-getingeniousai-com-vendors.yml
- group: start
  title: ''
  type: Login
  url: https://wirewatch.getingeniousai.com/login
- group: start
  title: ''
  type: GettingStarted
  url: https://wirewatch.getingeniousai.com/guides/vendor-onboarding-verification-checklist
- group: auth
  href: https://artifacts.apis.io/wirewatch-getingeniousai-com/security/wirewatch-getingeniousai-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/wirewatch-getingeniousai-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://wirewatch.getingeniousai.com
- group: docs
  title: ''
  type: Documentation
  url: https://wirewatch.getingeniousai.com/openapi.json
- group: commercial
  title: ''
  type: Pricing
  url: https://wirewatch.getingeniousai.com/pricing
- group: company
  title: ''
  type: About
  url: https://wirewatch.getingeniousai.com/about
- group: operate
  title: ''
  type: Contact
  url: https://wirewatch.getingeniousai.com/contact
- group: commercial
  title: ''
  type: TermsOfService
  url: https://wirewatch.getingeniousai.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://wirewatch.getingeniousai.com/privacy
created: '2026-11-17'
description: WireWatch, built by Ingenious AI, provides real‑time monitoring and deterministic fraud‑prevention for wire transfers. It enforces a four‑step ceremony—hold, verify, dual‑approve, release—to stop fraudulent payments before they move. The platform offers free and paid tiers, detailed audit logs, and integrates with existing financial workflows to protect businesses from wire fraud.
image: https://wirewatch.getingeniousai.com/static/og-image.png
layout: provider
modified: '2026-12-04'
name: WireWatch (Ingenious AI)
nav: Providers
network: true
overview: 'WireWatch (Ingenious AI) publishes 1 API contract indexed on the [APIs.io](https://apis.io/) network: WireWatch API. Tagged areas include Fintech, Payments, Fraud Prevention, Real-Time Monitoring, and Wire Transfers.


  The WireWatch (Ingenious AI) catalog on APIs.io includes 1 Spectral governance ruleset.


  WireWatch (Ingenious AI)''s developer surface includes authentication, getting-started guide, documentation, pricing, and 18 more developer resources.'
plans:
- name: WireWatch (Ingenious AI) Plans Pricing
  plan_count: 4
  slug: wirewatch-getingeniousai-com-plans-pricing
random_paper: 2
rules:
- authorship: generated
  effective_rule_count: 82
  extends:
  - spectral:oas
  name: WireWatch (Ingenious AI) API Rules
  rule_count: 41
  severity_counts:
    error: 39
    hint: 0
    info: 1
    warn: 1
  slug: wirewatch-getingeniousai-com-rules
score:
  band: developing
  composite: 44.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.4
      facet: regulatory
      mean: 19.5
      score: 22.2
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 44.3
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 44.0
  coverage:
    artifact_dirs: 17
    catalog_earned: 53.5
    catalog_earned_first_party: 12.0
    catalog_gap: 61.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 61.7
    contract_governance: 18.2
    contract_quality: 46.7
    developer_ergonomics: 38.8
    discoverability: 91.1
    operational_transparency: 9.5
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 44.0
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 1
    mcp: derived
    skills: unknown
  regulatory:
    applies: true
    matched_via: tags
    regime: Payments
    regime_id: payments
    score: 22.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
security:
- kind: authentication
  name: WireWatch (Ingenious AI) Authentication
  slug: wirewatch-getingeniousai-com-authentication
  summary_line: apiKey · 1 scheme
- kind: domain-security
  name: WireWatch (Ingenious AI) Domain Security
  slug: wirewatch-getingeniousai-com-domain-security
  summary_line: TLSv1.3 · DMARC
skill_count: 1
skills:
- name: assessment
  slug: wirewatch-getingeniousai-com-assessment
  url: https://artifacts.apis.io/wirewatch-getingeniousai-com/skills/wirewatch-getingeniousai-com-assessment.md
slug: wirewatch-getingeniousai-com
tags:
- Fintech
- Payments
- Fraud Prevention
- Real-Time Monitoring
- Wire Transfers
website: https://wirewatch.getingeniousai.com
---
