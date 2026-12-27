---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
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
    protected_resource_metadata: verified
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 18.3
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Public API documentation is gated behind a login page.
  name: Tribble API
  slug: tribble-api
artifact_total: 3
common:
- group: agent
  href: https://artifacts.apis.io/tribble/llms/tribble-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/tribble-llms.txt
- group: agent
  href: https://artifacts.apis.io/tribble/well-known/tribble-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/tribble-well-known.yml
- group: other
  href: https://artifacts.apis.io/tribble/hosts/tribble-hosts.yml
  title: ''
  type: Hosts
  url: hosts/tribble-hosts.yml
- group: other
  href: https://artifacts.apis.io/tribble/vendors/tribble-vendors.yml
  title: ''
  type: Vendors
  url: vendors/tribble-vendors.yml
- group: auth
  href: https://artifacts.apis.io/tribble/security/tribble-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/tribble-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://tribble.ai
- group: company
  title: ''
  type: Blog
  url: https://tribble.ai/blog/
- group: other
  title: ''
  type: Leadership
  url: https://tribble.ai/about/
- group: commercial
  title: ''
  type: Pricing
  url: https://tribble.ai/pricing/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://tribble.ai/privacy/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://tribble.ai/terms/
- group: operate
  title: ''
  type: Support
  url: https://help.tribble.ai/
created: '2026-12-17'
description: Tribble provides a unified integration platform that connects SaaS applications, automates workflows, and offers a low‑code environment for building custom integrations. The service includes a web‑based console, API access for developers, and extensive documentation covering onboarding, pricing, and support. Tribble’s platform emphasizes security and data privacy, offering features such as granular access controls, audit logs, and compliance with global data protection regulations. Customers can manage integrations through the Tribble dashboard, access API references, and receive assistance via the help portal.
image: https://tribble.ai/assets/images/og/home.png
layout: provider
modified: '2026-12-17'
name: Tribble
nav: Providers
network: true
overview: 'Tribble is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Integration, Low-Code, Automation, Software-as-a-Service, and Security.


  Tribble''s developer surface includes engineering blog, pricing, support, and 9 more developer resources.'
plans:
- name: Tribble Plans Pricing
  plan_count: 0
  slug: tribble-plans-pricing
random_paper: 20
score:
  band: emerging
  composite: 13.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.18
      facet: regulatory
      mean: 15.1
      score: 16.3
      weight: 0.15
    base: 13.11
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 13.29
  coverage:
    artifact_dirs: 9
    catalog_earned: 32.0
    catalog_earned_first_party: 0.0
    catalog_gap: 83.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 25.5
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 7.0
    discoverability: 66.1
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 13.3
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 16.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Tribble Domain Security
  slug: tribble-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: tribble
tags:
- Integration
- Low-Code
- Automation
- Software-as-a-Service
- Security
- Company
website: https://tribble.ai
---
