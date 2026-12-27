---
access_model:
  confidence: low
  label: Freemium
  onboarding: unknown
  pricing: freemium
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
- description: Employee assistance platform API documented at the Getting Started page.
  name: MindFi API
  slug: mindfi-api
artifact_total: 4
common:
- group: commercial
  href: https://artifacts.apis.io/mindfi/plans/mindfi-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/mindfi-plans-pricing.yml
- group: auth
  title: ''
  type: Compliance
  url: https://mindfi.co/security
- group: agent
  href: https://artifacts.apis.io/mindfi/llms/mindfi-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/mindfi-llms.txt
- group: auth
  href: https://artifacts.apis.io/mindfi/well-known/mindfi-help-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/mindfi-help-security.txt
- group: agent
  href: https://artifacts.apis.io/mindfi/well-known/mindfi-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/mindfi-well-known.yml
- group: other
  href: https://artifacts.apis.io/mindfi/hosts/mindfi-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/mindfi-hosts.yml
- group: other
  href: https://artifacts.apis.io/mindfi/vendors/mindfi-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/mindfi-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://mindfi.co/terms-of-service
- group: operate
  title: ''
  type: Support
  url: https://help.mindfi.co/en/
- group: auth
  title: ''
  type: Security
  url: https://mindfi.co/security
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://mindfi.co/privacy-policy
- group: commercial
  title: ''
  type: Pricing
  url: https://mindfi.co/pricing
- group: start
  title: ''
  type: Login
  url: https://mindfi.co/login
- group: company
  title: ''
  type: Blog
  url: https://mindfi.co/blog
- group: start
  title: ''
  type: GettingStarted
  url: https://help.mindfi.co/en/articles/10209863-check-your-tech-setup
- group: docs
  title: ''
  type: Documentation
  url: https://help.mindfi.co/
- group: auth
  href: https://artifacts.apis.io/mindfi/security/mindfi-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/mindfi-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/mindfi/security/mindfi-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/mindfi-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.mindfi.co
coverage:
  checked: '2026-12-22'
  detail: No OpenAPI or other machine‑readable contract was found on the API host or docs.
  evidence:
  - status: 0
    url: https://api.mindfi.co/openapi.json
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-12-21'
description: MindFi provides a modern employee assistance platform (EAP) delivering next‑day access to therapy, coaching, and mental‑health support for distributed and remote teams across 70+ countries and languages. The service helps organizations improve workplace wellbeing, offering customizable budgets and pay‑as‑you‑go pricing, with a focus on privacy, security, and global compliance.
image: https://mindfi.co/assets/og-image-variant-2.png
layout: provider
modified: '2026-12-21'
name: MindFi
nav: Providers
network: true
overview: 'MindFi is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Employee Assistance, Mental Health, Remote Work, and Wellness Platform.


  MindFi''s developer surface includes support, pricing, engineering blog, getting-started guide, documentation, and 14 more developer resources.'
plans:
- name: MindFi Plans Pricing
  plan_count: 6
  slug: mindfi-plans-pricing
random_paper: 31
score:
  band: thin
  composite: 29.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.59
      facet: regulatory
      mean: 12.1
      score: 16.0
      weight: 0.15
    base: 29.22
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 29.8
  coverage:
    artifact_dirs: 9
    catalog_earned: 44.0
    catalog_earned_first_party: 12.0
    catalog_gap: 71.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 74.5
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 27.9
    discoverability: 75.0
    operational_transparency: 9.5
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 16.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: MindFi Domain Security
  slug: mindfi-domain-security
  summary_line: TLSv1.3 · DMARC
- kind: trust-center
  name: MindFi Trust Center
  slug: mindfi-trust-center
  summary_line: SOC 2, ISO 27001, GDPR
slug: mindfi
tags:
- Company
- Employee Assistance
- Mental Health
- Remote Work
- Wellness Platform
website: https://www.mindfi.co
---
