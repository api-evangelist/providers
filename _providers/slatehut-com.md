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
- description: SlateHut provides a REST API (v1) for generating site content, managing custom domains, and integrating with AI assistants. Documentation is at https://slatehut.com/docs.
  name: SlateHut API
  slug: slatehut-api
artifact_total: 4
common:
- group: commercial
  href: https://artifacts.apis.io/slatehut-com/plans/slatehut-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/slatehut-com-plans-pricing.yml
- group: auth
  href: https://artifacts.apis.io/slatehut-com/authentication/slatehut-com-authentication.yml
  title: ''
  type: Authentication
  url: authentication/slatehut-com-authentication.yml
- group: agent
  href: https://artifacts.apis.io/slatehut-com/well-known/slatehut-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/slatehut-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/slatehut-com/hosts/slatehut-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/slatehut-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/slatehut-com/vendors/slatehut-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/slatehut-com-vendors.yml
- group: auth
  href: https://artifacts.apis.io/slatehut-com/security/slatehut-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/slatehut-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://slatehut.com/
- group: docs
  title: ''
  type: Documentation
  url: https://slatehut.com/docs
- group: start
  title: ''
  type: GettingStarted
  url: https://slatehut.com/signup
- group: commercial
  title: ''
  type: Pricing
  url: https://slatehut.com/pricing
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://slatehut.com/privacy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://slatehut.com/terms
- group: start
  title: ''
  type: Login
  url: https://slatehut.com/login
- group: start
  title: ''
  type: SignUp
  url: https://slatehut.com/signup
- group: operate
  title: ''
  type: ChangeLog
  url: https://slatehut.com/docs/changelog
coverage:
  checked: '2026-11-25'
  detail: Documentation pages exist but no OpenAPI, AsyncAPI, GraphQL, gRPC, or WSDL contracts were found.
  evidence:
  - status: 200
    url: https://slatehut.com/docs
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-24'
description: SlateHut is a SaaS platform that enables users to quickly create AI‑enhanced websites using a single prompt. It offers a REST API (v1) for generating site content, managing custom domains, and integrating with popular AI assistants like ChatGPT and Claude. The service targets small businesses, freelancers, agencies, and creators, providing pricing plans, a showcase of templates, and extensive documentation. SlateHut emphasizes simplicity, speed, and no‑code customization, positioning itself as an alternative to traditional website builders.
image: https://slatehut.com/slatehut-og.jpeg
layout: provider
modified: '2026-11-24'
name: SlateHut
nav: Providers
network: true
overview: 'SlateHut is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Software-as-a-Service, Website Builder, Artificial Intelligence, and No-Code.


  SlateHut''s developer surface includes authentication, documentation, getting-started guide, pricing, signup flow, changelog, and 9 more developer resources.'
plans:
- name: SlateHut Plans Pricing
  plan_count: 4
  slug: slatehut-com-plans-pricing
random_paper: 38
score:
  band: emerging
  composite: 25.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.15
      facet: regulatory
      mean: 15.1
      score: 14.1
      weight: 0.15
    base: 25.54
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 25.39
  coverage:
    artifact_dirs: 9
    catalog_earned: 39.0
    catalog_earned_first_party: 12.0
    catalog_gap: 76.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 61.7
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 32.6
    discoverability: 48.2
    operational_transparency: 14.3
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 25.4
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 14.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: SlateHut Authentication
  slug: slatehut-com-authentication
  summary_line: 2 schemes
- kind: domain-security
  name: SlateHut Domain Security
  slug: slatehut-com-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: slatehut-com
tags:
- Software-as-a-Service
- Website Builder
- Artificial Intelligence
- No-Code
website: https://slatehut.com/
---
