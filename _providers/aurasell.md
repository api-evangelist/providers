---
access_model:
  confidence: low
  label: Paid · Requires approval
  onboarding: approval
  pricing: paid
  public: false
  source:
  - plans
  - security
  trial: false
  try_now: false
agent_readiness:
  band: human-only
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: false
    agentic_commerce: false
    auth_clarity: false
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
  score: 0.0
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: API documented at the support site, but no machine‑readable contract found.
  name: Aurasell API
  slug: aurasell-api
artifact_total: 4
common:
- group: commercial
  href: https://artifacts.apis.io/aurasell/plans/aurasell-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/aurasell-plans-pricing.yml
- group: auth
  title: ''
  type: Compliance
  url: https://trust.aurasell.ai/
- group: agent
  href: https://artifacts.apis.io/aurasell/llms/aurasell-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/aurasell-llms.txt
- group: auth
  href: https://artifacts.apis.io/aurasell/well-known/aurasell-status-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/aurasell-status-security.txt
- group: agent
  href: https://artifacts.apis.io/aurasell/well-known/aurasell-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/aurasell-well-known.yml
- group: other
  href: https://artifacts.apis.io/aurasell/hosts/aurasell-hosts.yml
  title: ''
  type: Hosts
  url: hosts/aurasell-hosts.yml
- group: other
  href: https://artifacts.apis.io/aurasell/vendors/aurasell-vendors.yml
  title: ''
  type: Vendors
  url: vendors/aurasell-vendors.yml
- group: operate
  title: ''
  type: Support
  url: https://support.aurasell.ai/help
- group: operate
  title: ''
  type: StatusPage
  url: https://status.aurasell.ai/
- group: operate
  title: ''
  type: ChangeLog
  url: https://support.aurasell.ai/changelog
- group: auth
  href: https://artifacts.apis.io/aurasell/security/aurasell-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/aurasell-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/aurasell/security/aurasell-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/aurasell-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.aurasell.ai/
- group: company
  title: ''
  type: Blog
  url: https://www.aurasell.ai/blog
- group: commercial
  title: ''
  type: Pricing
  url: https://www.aurasell.ai/pricing
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.aurasell.ai/privacy-policy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.aurasell.ai/website-terms-of-use
- group: auth
  title: ''
  type: Trust
  url: https://www.aurasell.ai/trust
- group: commercial
  href: https://artifacts.apis.io/aurasell/terms/aurasell-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/aurasell-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/aurasell/privacy/aurasell-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/aurasell-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/aurasell/compliance/aurasell-compliance.yml
  title: ''
  type: Attestations
  url: compliance/aurasell-compliance.yml
- group: other
  href: https://artifacts.apis.io/aurasell/eligibility/aurasell-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/aurasell-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/aurasell/ai-preferences/aurasell-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/aurasell-ai-preferences.yml
coverage:
  checked: 2026-09-26
  detail: Support site renders docs via JavaScript, no OpenAPI spec discovered.
  evidence:
  - status: 200
    url: https://support.aurasell.ai/changelog
  reason: js-rendered-docs
  state: unreadable
created: '2026-09-26'
description: Aurasell is an AI‑native sales and go‑to‑market platform that provides a unified operating system for modern sales teams. It combines a CRM, AI‑driven prospecting, deal management, and automation tools into a single cloud service. The platform offers features such as Agent Builder for rapid GTM agent creation, AI‑native GTM OS, integrations with existing stacks, pricing plans, case studies, and a community hub. Aurasell aims to replace fragmented sales tools with an intelligent, end‑to‑end solution for operators and enterprises.
image: https://cdn.prod.website-files.com/6943823083ffa5d7dc3d96ea/697325e768adbb01d5c046a9_og-image.avif
layout: provider
modified: '2026-09-26'
name: Aurasell
nav: Providers
network: true
overview: 'Aurasell is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Artificial Intelligence, Sales, CRM, and Platform.


  Aurasell''s developer surface includes support, changelog, engineering blog, pricing, and 19 more developer resources.'
plans:
- name: Aurasell Plans Pricing
  plan_count: 1
  slug: aurasell-plans-pricing
random_paper: 17
score:
  band: thin
  composite: 28.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.66
      facet: regulatory
      mean: 15.1
      score: 19.5
      weight: 0.15
    base: 27.39
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 28.05
  coverage:
    artifact_dirs: 16
    catalog_earned: 40.0
    catalog_earned_first_party: 8.0
    catalog_gap: 75.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 72.3
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 7.0
    discoverability: 75.0
    operational_transparency: 31.0
  previous_composite: 28.1
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 19.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/aurasell/aurasell-2026-10-11T100843.png
security:
- kind: domain-security
  name: Aurasell Domain Security
  slug: aurasell-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: trust-center
  name: Aurasell Trust Center
  slug: aurasell-trust-center
  summary_line: SOC 2, ISO 27001
slug: aurasell
tags:
- Company
- Artificial Intelligence
- Sales
- CRM
- Platform
website: https://www.aurasell.ai/
---
