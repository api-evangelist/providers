---
access_model:
  confidence: medium
  label: Paid
  onboarding: unknown
  pricing: paid
  public: false
  source:
  - plans
  - authentication
  - security
  trial: false
  try_now: false
agent_readiness:
  band: human-only
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: false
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
  score: 3.7
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Public API for Lobster Public Affairs CRM (no machine-readable spec discovered)
  name: Lobster API
  slug: lobster-api
artifact_total: 4
common:
- group: commercial
  href: https://artifacts.apis.io/lobster-ist/plans/lobster-ist-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/lobster-ist-plans-pricing.yml
- group: agent
  href: https://artifacts.apis.io/lobster-ist/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: auth
  href: https://artifacts.apis.io/lobster-ist/authentication/lobster-ist-authentication.yml
  title: ''
  type: Authentication
  url: authentication/lobster-ist-authentication.yml
- group: agent
  href: https://artifacts.apis.io/lobster-ist/llms/lobster-ist-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/lobster-ist-llms.txt
- group: other
  href: https://artifacts.apis.io/lobster-ist/hosts/lobster-ist-hosts.yml
  title: ''
  type: Hosts
  url: hosts/lobster-ist-hosts.yml
- group: other
  href: https://artifacts.apis.io/lobster-ist/vendors/lobster-ist-vendors.yml
  title: ''
  type: Vendors
  url: vendors/lobster-ist-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://lobster.ist/terms-of-service/
- group: operate
  title: ''
  type: Support
  url: https://lobster.ist/support/
- group: commercial
  title: ''
  type: Pricing
  url: https://lobster.ist/pricing/
- group: company
  title: ''
  type: Blog
  url: https://lobster.ist/blog/
- group: auth
  href: https://artifacts.apis.io/lobster-ist/security/lobster-ist-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/lobster-ist-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://lobster.ist/
- group: auth
  href: https://artifacts.apis.io/lobster-ist/security/lobster-ist-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/lobster-ist-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://lobster.ist/
created: '2026-11-17'
description: Lobster Public Affairs CRM helps organizations coordinate public affairs teams efficiently, stay GDPR‑compliant, and support CSRD reporting on political influence. The platform offers a comprehensive influence database, workflow tools, and reporting features to streamline lobbying activities and ensure regulatory compliance.
image: https://lobster.ist/images/dashboard-hero.jpg
layout: provider
modified: '2026-11-17'
name: Lobster
nav: Providers
network: true
overview: 'Lobster is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Public Affairs, CRM, Lobbying, GDPR, and CSRD.


  Lobster''s developer surface includes authentication, support, pricing, engineering blog, and 10 more developer resources.'
plans:
- name: Lobster Plans Pricing
  plan_count: 3
  slug: lobster-ist-plans-pricing
random_paper: 24
score:
  band: emerging
  composite: 19.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.21
      facet: regulatory
      mean: 15.1
      score: 13.7
      weight: 0.15
    base: 19.93
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 19.72
  coverage:
    artifact_dirs: 14
    catalog_earned: 44.0
    catalog_earned_first_party: 12.0
    catalog_gap: 71.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 42.6
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 24.9
    discoverability: 64.3
    operational_transparency: 0.0
  previous_composite: 19.7
  provenance:
    mcp: unknown
    skills: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 13.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/lobster-ist/lobster-ist-2026-12-08T225107.png
security:
- kind: authentication
  name: Lobster Authentication
  slug: lobster-ist-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: Lobster Domain Security
  slug: lobster-ist-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
slug: lobster-ist
tags:
- Public Affairs
- CRM
- Lobbying
- GDPR
- CSRD
website: https://lobster.ist/
---
