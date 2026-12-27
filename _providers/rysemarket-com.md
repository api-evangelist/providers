---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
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
api_count: 0
artifact_total: 3
common:
- group: start
  title: ''
  type: GettingStarted
  url: https://www.rysemarket.com/resources/onboarding-action-plan
- group: commercial
  href: https://artifacts.apis.io/rysemarket-com/plans/rysemarket-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/rysemarket-com-plans-pricing.yml
- group: auth
  title: ''
  type: Compliance
  url: https://www.rysemarket.com/security
- group: auth
  href: https://artifacts.apis.io/rysemarket-com/security/rysemarket-com-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/rysemarket-com-trust-center.yml
- group: design
  href: https://artifacts.apis.io/rysemarket-com/conformance/rysemarket-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/rysemarket-com-conformance.yml
- group: other
  href: https://artifacts.apis.io/rysemarket-com/hosts/rysemarket-com-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/rysemarket-com-hosts.yml
- group: build
  href: https://artifacts.apis.io/rysemarket-com/integrations/rysemarket-com-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/rysemarket-com-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/rysemarket-com/vendors/rysemarket-com-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/rysemarket-com-vendors.yml
- group: auth
  title: ''
  type: Security
  url: https://www.rysemarket.com/security
- group: other
  title: ''
  type: Leadership
  url: https://www.rysemarket.com/team/tom
- group: auth
  href: https://artifacts.apis.io/rysemarket-com/security/rysemarket-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/rysemarket-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.rysemarket.com/
- group: start
  title: ''
  type: SignUp
  url: https://www.rysemarket.com/get-started
- group: commercial
  title: ''
  type: Pricing
  url: https://www.rysemarket.com/pricing
- group: operate
  title: ''
  type: Support
  url: https://www.rysemarket.com/contact
- group: company
  title: ''
  type: Blog
  url: https://www.rysemarket.com/reads
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.rysemarket.com/legal/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.rysemarket.com/legal/privacy
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/ryse-market/
- group: commercial
  title: ''
  type: GlobalPrivacyControl
  url: https://www.rysemarket.com/legal/privacy
coverage:
  checked: '2026-12-23'
  detail: Ryse sells rent advances to property owners through property managers via its own web app (app.rysemarket.com behind a Keycloak login at auth.rysemarket.com); its site publishes no API, developer docs or contract, and its only integrations consume Rent Manager's RM12 API and Buildium rather than expose one.
  evidence:
  - status: 200
    url: https://www.rysemarket.com/
  - status: 200
    url: https://www.rysemarket.com/reads/ryse-rent-manager-integration
  - status: 200
    url: https://www.rysemarket.com/pricing
  reason: no-developer-program
  state: none
created: '2026-12-23'
description: Ryse provides rent‑advance financing to property owners that is delivered through the property managers they work with. Property managers can sign up, invite owners, and earn a 2 % commission on each advance without providing capital or assuming risk. The service is white‑labeled, automated, and marketed as a new revenue stream for property‑management businesses.
image: https://www.rysemarket.com/cover.png
layout: provider
modified: '2026-12-23'
name: Ryse
nav: Providers
network: true
overview: 'Ryse is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Rent Advances, Property Management, Financial Services, Real Estate, and Fintech.


  Ryse''s developer surface includes getting-started guide, signup flow, pricing, support, engineering blog, and 15 more developer resources.'
plans:
- name: Ryse Plans Pricing
  plan_count: 2
  slug: rysemarket-com-plans-pricing
random_paper: 19
score:
  band: thin
  composite: 27.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.95
      facet: regulatory
      mean: 15.1
      score: 28.1
      weight: 0.15
    base: 25.34
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 27.29
  coverage:
    artifact_dirs: 8
    catalog_earned: 35.0
    catalog_earned_first_party: 8.0
    catalog_gap: 80.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 66.0
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 18.6
    discoverability: 50.0
    operational_transparency: 9.5
  provenance:
    conformance: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 28.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Ryse Domain Security
  slug: rysemarket-com-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: trust-center
  name: Ryse Trust Center
  slug: rysemarket-com-trust-center
  summary_line: SOC 2 Type I
slug: rysemarket-com
tags:
- Rent Advances
- Property Management
- Financial Services
- Real Estate
- Fintech
- Rent Advance Marketplace
website: https://www.rysemarket.com/
---
