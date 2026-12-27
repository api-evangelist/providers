---
access_model:
  confidence: low
  label: Paid (free trial)
  onboarding: unknown
  pricing: paid
  public: false
  source:
  - plans
  - security
  trial: true
  try_now: false
agent_readiness:
  band: agent-aware
  dimensions:
    agent_card: conformant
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
    idempotency: documented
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
  score: 8.8
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: 'A2A 1.0 agent over JSON-RPC for comparing Pakish.NET shared hosting plans and published PKR offers without an account, and, with explicit customer consent, persisting a hosting inquiry, preparing and '
  name: Pakish.NET Shared Hosting Assistant
  slug: shared-hosting-assistant
artifact_total: 3
common:
- group: agent
  href: https://artifacts.apis.io/pakish-net/llms/pakish-net-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/pakish-net-llms.txt
- group: start
  title: ''
  type: DeveloperPortal
  url: https://portal.pakish.net/
- group: commercial
  href: https://artifacts.apis.io/pakish-net/plans/pakish-net-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/pakish-net-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/pakish-net/conventions/pakish-net-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/pakish-net-conventions.yml
- group: design
  href: https://artifacts.apis.io/pakish-net/conventions/pakish-net-conventions.yml
  title: ''
  type: Conventions
  url: conventions/pakish-net-conventions.yml
- group: other
  href: https://artifacts.apis.io/pakish-net/a2a/pakish-net-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/pakish-net-a2a.yml
- group: other
  href: https://artifacts.apis.io/pakish-net/hosts/pakish-net-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/pakish-net-hosts.yml
- group: build
  href: https://artifacts.apis.io/pakish-net/integrations/pakish-net-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/pakish-net-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/pakish-net/vendors/pakish-net-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/pakish-net-vendors.yml
- group: auth
  href: https://artifacts.apis.io/pakish-net/security/pakish-net-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/pakish-net-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://pakish.net/
- group: docs
  title: ''
  type: Documentation
  url: https://pakish.net/ai-agent-integrations
- group: commercial
  title: ''
  type: Pricing
  url: https://pakish.net/hosting
- group: company
  title: ''
  type: Blog
  url: https://pakish.net/blog
- group: operate
  title: ''
  type: Support
  url: https://pakish.net/contact
- group: start
  title: ''
  type: Login
  url: https://portal.pakish.net/login
- group: commercial
  title: ''
  type: TermsOfService
  url: https://pakish.net/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://pakish.net/privacy
- group: operate
  title: ''
  type: ChangeLog
  url: https://pakish.net/whats-new
created: '2026-12-24'
description: Pakish.NET is a Pakistani web hosting company (serving customers since 1999, per its site) selling cPanel shared hosting, managed WordPress, agency and reseller hosting, business email, Google Workspace, managed cloud VPS, Windows RDP and dedicated servers, plus .pk and generic domain registration, with transparent PKR billing. Its agent surface is the Pakish.NET Shared Hosting Assistant, an A2A 1.0 agent (JSON-RPC) that lets AI agents compare published shared hosting plans and offers, and, with customer consent, save a hosting inquiry, prepare a private nonbinding estimate and request human sales review. It does not place orders, take payments or provision services.
image: https://pakish.net/og
layout: provider
modified: '2026-12-24'
name: Pakish.NET
nav: Providers
network: true
overview: 'Pakish.NET is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Web Hosting, Domains, Pakistan, and A2A.


  Pakish.NET''s developer surface includes documentation, pricing, engineering blog, support, changelog, and 14 more developer resources.'
plans:
- name: Pakish.NET Plans Pricing
  plan_count: 4
  slug: pakish-net-plans-pricing
random_paper: 12
score:
  band: emerging
  composite: 25.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.83
      facet: regulatory
      mean: 15.1
      score: 9.6
      weight: 0.15
    base: 26.64
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 25.81
  coverage:
    artifact_dirs: 9
    catalog_earned: 49.0
    catalog_earned_first_party: 12.0
    catalog_gap: 66.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 61.7
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 25.6
    discoverability: 73.2
    operational_transparency: 14.3
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 9.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Pakish.NET Domain Security
  slug: pakish-net-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
slug: pakish-net
tags:
- Company
- Web Hosting
- Domains
- Pakistan
- A2A
- AI Agents
- Shared Hosting
website: https://pakish.net/
---
