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
    unattended_agent_grants: served
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 18.8
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: API for Unlimitless AI platform, referenced in the developer docs but without a published machine‑readable contract.
  name: Unlimitless AI API
  slug: unlimitless-ai-api
artifact_total: 4
common:
- group: commercial
  href: https://artifacts.apis.io/unlimitless-ai/plans/unlimitless-ai-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/unlimitless-ai-plans-pricing.yml
- group: agent
  href: https://artifacts.apis.io/unlimitless-ai/llms/unlimitless-ai-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/unlimitless-ai-llms.txt
- group: auth
  href: https://artifacts.apis.io/unlimitless-ai/well-known/unlimitless-ai-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/unlimitless-ai-security.txt
- group: agent
  href: https://artifacts.apis.io/unlimitless-ai/well-known/unlimitless-ai-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/unlimitless-ai-well-known.yml
- group: other
  href: https://artifacts.apis.io/unlimitless-ai/hosts/unlimitless-ai-hosts.yml
  title: ''
  type: Hosts
  url: hosts/unlimitless-ai-hosts.yml
- group: other
  href: https://artifacts.apis.io/unlimitless-ai/vendors/unlimitless-ai-vendors.yml
  title: ''
  type: Vendors
  url: vendors/unlimitless-ai-vendors.yml
- group: auth
  title: ''
  type: TrustCenter
  url: https://unlimitless.ai/trust
- group: auth
  title: ''
  type: Security
  url: https://unlimitless.ai/security
- group: build
  title: ''
  type: Postman
  url: https://www.postman.com/product/mcp-server/
- group: start
  title: ''
  type: Login
  url: https://unlimitless.ai/sign-in
- group: operate
  title: ''
  type: ChangeLog
  url: https://unlimitless.ai/changelog
- group: auth
  href: https://artifacts.apis.io/unlimitless-ai/security/unlimitless-ai-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/unlimitless-ai-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/unlimitless-ai/security/unlimitless-ai-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/unlimitless-ai-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://unlimitless.ai/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://unlimitless.ai/portal
- group: docs
  title: ''
  type: Documentation
  url: https://unlimitless.ai/docs
- group: commercial
  title: ''
  type: Pricing
  url: https://unlimitless.ai/pricing
- group: operate
  title: ''
  type: Support
  url: https://unlimitless.ai/support
- group: commercial
  title: ''
  type: TermsOfService
  url: https://unlimitless.ai/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://unlimitless.ai/privacy
coverage:
  checked: '2026-11-27'
  detail: Developer docs are a JavaScript‑rendered site; no machine‑readable OpenAPI spec was found despite probing common spec URLs and the GraphQL endpoint is opaque.
  evidence:
  - status: 200
    url: https://unlimitless.ai/docs
  reason: js-rendered-docs
  state: unreadable
created: '2026-11-27'
description: Unl is an open-source why‑agent platform that helps coding agents record decisions, reasons, and context before acting. It provides a hosted service and self‑hosted npm package, integrates with Slack, supports multiple AI models, and offers a web portal for managing rules, documentation, pricing, and support. The platform emphasizes transparency, privacy, and developer-friendly tooling for AI‑augmented workflows.
image: https://unlimitless.ai/og-lockup-v2.png
layout: provider
modified: '2026-11-27'
name: Unl
nav: Providers
network: true
overview: 'Unl is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include AI Agents, Developer Tools, and Open Source.


  Unl''s developer surface includes changelog, documentation, pricing, support, and 16 more developer resources.'
plans:
- name: Unl Plans Pricing
  plan_count: 3
  slug: unlimitless-ai-plans-pricing
random_paper: 16
score:
  band: emerging
  composite: 21.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.35
      facet: regulatory
      mean: 15.1
      score: 24.1
      weight: 0.15
    base: 20.05
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 21.4
  coverage:
    artifact_dirs: 9
    catalog_earned: 39.0
    catalog_earned_first_party: 12.0
    catalog_gap: 76.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 53.2
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 14.0
    discoverability: 66.1
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 21.4
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 24.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Unl Domain Security
  slug: unlimitless-ai-domain-security
  summary_line: TLSv1.3 · DMARC
- kind: vulnerability-disclosure
  name: Unl Vulnerability Disclosure
  slug: unlimitless-ai-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: unlimitless-ai
tags:
- AI Agents
- Developer Tools
- Open Source
website: https://unlimitless.ai/
---
