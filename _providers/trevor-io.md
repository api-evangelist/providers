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
    rate_limit_signal: documented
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
- description: 'Server-side authorization endpoint for Trevor embedded dashboards. When a customer opens an embedded dashboard, Trevor redirects the browser to the integrator''s Redirect URL; the integrator''s backend '
  name: Trevor Embedded Dashboards API
  slug: trevor-io-embedded-dashboards-api
artifact_total: 5
common:
- group: commercial
  href: https://artifacts.apis.io/trevor-io/plans/trevor-io-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/trevor-io-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/trevor-io/components/trevor-io-components.yml
  title: ''
  type: Components
  url: components/trevor-io-components.yml
- group: design
  href: https://artifacts.apis.io/trevor-io/conventions/trevor-io-conventions.yml
  title: ''
  type: Conventions
  url: conventions/trevor-io-conventions.yml
- group: auth
  href: https://artifacts.apis.io/trevor-io/authentication/trevor-io-authentication.yml
  title: ''
  type: Authentication
  url: authentication/trevor-io-authentication.yml
- group: agent
  href: https://artifacts.apis.io/trevor-io/well-known/trevor-io-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/trevor-io-well-known.yml
- group: other
  href: https://artifacts.apis.io/trevor-io/hosts/trevor-io-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/trevor-io-hosts.yml
- group: build
  href: https://artifacts.apis.io/trevor-io/integrations/trevor-io-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/trevor-io-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/trevor-io/vendors/trevor-io-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/trevor-io-vendors.yml
- group: auth
  title: ''
  type: Security
  url: https://trevor.io/security
- group: auth
  href: https://artifacts.apis.io/trevor-io/security/trevor-io-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/trevor-io-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://trevor.io/
- group: docs
  title: ''
  type: Documentation
  url: https://guide.trevor.io/hc/en-us
- group: operate
  title: ''
  type: Support
  url: https://guide.trevor.io/hc/en-us
- group: company
  title: ''
  type: Blog
  url: https://trevor.io/blog
- group: commercial
  title: ''
  type: Pricing
  url: https://trevor.io/pricing
- group: start
  title: ''
  type: Login
  url: https://app.trevor.io/
- group: start
  title: ''
  type: SignUp
  url: https://app.trevor.io/login/sign-up
- group: commercial
  title: ''
  type: TermsOfService
  url: https://trevor.io/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://trevor.io/privacy
- group: other
  title: ''
  type: Subprocessors
  url: https://trevor.io/subprocessors
- group: other
  title: ''
  type: DataSubjectRequest
  url: https://trevor.io/privacy
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/trevor-io
created: '2026-12-24'
description: Trevor.io (TMD Technology Limited, registered in England) is a business intelligence platform that lets teams query their own databases with a no-code query builder or SQL, build dashboards, send alerts to Slack, stream data to Google Sheets and trigger Zapier workflows. Its Embedded Dashboards feature lets software companies embed customer-filtered Trevor dashboards in their own applications through an OAuth-like server-side authorization call authenticated with an API key. Trevor is offered as a hosted service and as a self-hosted deployment. The same team also builds Embeddable, a developer toolkit for embedded analytics profiled separately in this catalog as embeddable.
image: https://cdn.prod.website-files.com/630e3428eec8a9908c388a87/637cade584254ded0b2a3ff9_15-min.png
layout: provider
modified: '2026-12-24'
name: Trevor.io
nav: Providers
network: true
overview: 'Trevor.io is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Business Intelligence, Analytics, Dashboards, and Embedded Analytics.


  Trevor.io''s developer surface includes authentication, documentation, support, engineering blog, pricing, signup flow, and 16 more developer resources.'
plans:
- name: Trevor.io Plans Pricing
  plan_count: 3
  slug: trevor-io-plans-pricing
random_paper: 15
rate_limits:
- limit_count: 0
  name: Trevor.io Rate Limits
  slug: trevor-io-rate-limits
score:
  band: thin
  composite: 30.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.13
      facet: regulatory
      mean: 15.1
      score: 29.3
      weight: 0.15
    base: 28.71
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 30.84
  coverage:
    artifact_dirs: 12
    catalog_earned: 49.0
    catalog_earned_first_party: 12.0
    catalog_gap: 66.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 61.7
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 39.5
    discoverability: 66.1
    operational_transparency: 14.3
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 29.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: Trevor.io Authentication
  slug: trevor-io-authentication
  summary_line: 3 schemes
- kind: domain-security
  name: Trevor.io Domain Security
  slug: trevor-io-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: trevor-io
tags:
- Company
- Business Intelligence
- Analytics
- Dashboards
- Embedded Analytics
- SQL
- No-Code
- Data
website: https://trevor.io/
---
