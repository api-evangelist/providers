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
    protected_resource_metadata: false
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 14.8
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: API for Cranston AI tax and accounting platform
  name: Cranston AI API
  slug: cranston-ai-api
artifact_total: 4
common:
- group: commercial
  href: https://artifacts.apis.io/cranston-ai/plans/cranston-ai-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/cranston-ai-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/cranston-ai/conformance/cranston-ai-conformance.yml
  title: ''
  type: Conformance
  url: conformance/cranston-ai-conformance.yml
- group: agent
  href: https://artifacts.apis.io/cranston-ai/llms/cranston-ai-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/cranston-ai-llms.txt
- group: auth
  href: https://artifacts.apis.io/cranston-ai/well-known/cranston-ai-www-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/cranston-ai-www-security.txt
- group: auth
  href: https://artifacts.apis.io/cranston-ai/well-known/cranston-ai-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/cranston-ai-security.txt
- group: agent
  href: https://artifacts.apis.io/cranston-ai/well-known/cranston-ai-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/cranston-ai-well-known.yml
- group: other
  href: https://artifacts.apis.io/cranston-ai/hosts/cranston-ai-hosts.yml
  title: ''
  type: Hosts
  url: hosts/cranston-ai-hosts.yml
- group: other
  href: https://artifacts.apis.io/cranston-ai/vendors/cranston-ai-vendors.yml
  title: ''
  type: Vendors
  url: vendors/cranston-ai-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://cranston.ai/terms
- group: operate
  title: ''
  type: Support
  url: https://cranston.ai/support
- group: auth
  title: ''
  type: Security
  url: https://cranston.ai/security
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://cranston.ai/privacy
- group: commercial
  title: ''
  type: Pricing
  url: https://cranston.ai/pricing
- group: start
  title: ''
  type: GettingStarted
  url: https://cranston.ai/for/growing-firms/client-onboarding
- group: auth
  href: https://artifacts.apis.io/cranston-ai/security/cranston-ai-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/cranston-ai-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/cranston-ai/security/cranston-ai-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/cranston-ai-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.cranston.ai
coverage:
  detail: the company serves an API surface but requires credentials before any description of it can be read
  evidence:
  - status: 401
    url: https://app.cranston.ai/mcp
  - status: 200
    url: https://www.cranston.ai
  reason: partner-login
  state: gated
created: '2026-12-14'
description: Cranston AI provides AI‑powered tax and accounting software tailored for CPA firms. The platform integrates directly into the accounting tools firms already use, automating routine tax preparation while allowing accountants to review every judgment call. By embedding AI into existing workflows, Cranston helps firms increase efficiency, reduce errors, and stay compliant with evolving tax regulations. Backed by Y‑Combinator, the company focuses on delivering secure, scalable solutions for modern accounting practices.
image: https://cranston.ai/static/og-default.png
layout: provider
modified: '2026-12-14'
name: Cranston AI
nav: Providers
network: true
overview: 'Cranston AI is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Artificial Intelligence, Tax, Accounting, and CPA.


  Cranston AI''s developer surface includes support, pricing, getting-started guide, and 14 more developer resources.'
plans:
- name: Cranston AI Plans Pricing
  plan_count: 2
  slug: cranston-ai-plans-pricing
random_paper: 39
score:
  band: emerging
  composite: 25.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.33
      facet: regulatory
      mean: 15.1
      score: 30.6
      weight: 0.15
    base: 22.7
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 25.02
  coverage:
    artifact_dirs: 10
    catalog_earned: 40.0
    catalog_earned_first_party: 8.0
    catalog_gap: 75.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 42.6
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 16.3
    discoverability: 75.0
    operational_transparency: 9.5
  previous_composite: 25.0
  provenance:
    conformance: first-party
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 30.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Cranston AI Domain Security
  slug: cranston-ai-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
- kind: vulnerability-disclosure
  name: Cranston AI Vulnerability Disclosure
  slug: cranston-ai-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: cranston-ai
tags:
- Company
- Artificial Intelligence
- Tax
- Accounting
- CPA
- Software
website: https://www.cranston.ai
---
