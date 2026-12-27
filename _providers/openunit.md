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
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 2.5
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 3
common:
- group: other
  title: ''
  type: Leadership
  url: https://www.openunit.com/product/management
- group: commercial
  href: https://artifacts.apis.io/openunit/plans/openunit-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/openunit-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/openunit/conformance/openunit-conformance.yml
  title: ''
  type: Conformance
  url: conformance/openunit-conformance.yml
- group: other
  href: https://artifacts.apis.io/openunit/hosts/openunit-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/openunit-hosts.yml
- group: build
  href: https://artifacts.apis.io/openunit/integrations/openunit-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/openunit-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/openunit/vendors/openunit-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/openunit-vendors.yml
- group: operate
  title: ''
  type: Support
  url: https://www.openunit.com/help
- group: auth
  title: ''
  type: Security
  url: https://www.openunit.com/about/policies/security
- group: auth
  href: https://artifacts.apis.io/openunit/security/openunit-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/openunit-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.openunit.com/
- group: commercial
  title: ''
  type: Pricing
  url: https://www.openunit.com/pricing
- group: start
  title: ''
  type: Login
  url: https://www.openunit.com/login
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.openunit.com/about/policies/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.openunit.com/about/policies/privacy
- group: company
  title: ''
  type: Newsroom
  url: https://www.openunit.com/press
- group: company
  title: ''
  type: About
  url: https://www.openunit.com/about
- group: design
  title: ''
  type: AccessibilityConformance
  url: https://www.openunit.com/about/policies/accessibility
- group: other
  title: ''
  type: DataSubjectRequest
  url: https://www.openunit.com/about/policies/privacy
coverage:
  checked: '2026-12-23'
  detail: OpenUnit's enterprise page advertises 'easy-to-use APIs' for headless commerce and custom checkout but publishes no reference, docs host or contract, routing every enquiry to 'Get a demo' / 'Talk to our team', and its Help Center (/help) redirects to the customer login.
  evidence:
  - status: 200
    url: https://www.openunit.com/enterprise
  - status: 200
    url: https://www.openunit.com/help
  - status: 404
    url: https://www.openunit.com/developers
  - status: 404
    url: https://www.openunit.com/llms.txt
  reason: sales-gate
  state: gated
created: '2026-12-23'
description: 'OpenUnit, Inc. builds self-storage management software for facility operators: a CRM and management back office, a marketing website and online rental/reservation system, team chat, accounting, and OpenUnit Payments with point-of-sale and card readers. The software is free to use and OpenUnit earns on card processing. Its enterprise offering advertises API-connected infrastructure for headless commerce and custom checkout experiences, but no public API documentation is published. Backed by Y Combinator.'
image: https://www.openunit.com/assets/openunit-social-270bb50a3e2f446ffea34cd37c1b039f64f9d8ed8f79b7130fbd6835ee07b7af.jpg
layout: provider
modified: '2026-12-23'
name: OpenUnit
nav: Providers
network: true
overview: 'OpenUnit is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Self Storage, Property Management, Payments, and Point-of-Sale.


  OpenUnit''s developer surface includes support, pricing, and 16 more developer resources.'
plans:
- name: OpenUnit Plans Pricing
  plan_count: 5
  slug: openunit-plans-pricing
random_paper: 2
rate_limits:
- limit_count: 0
  name: OpenUnit Rate Limits
  slug: openunit-rate-limits
score:
  band: emerging
  composite: 23.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.83
      facet: regulatory
      mean: 19.5
      score: 31.7
      weight: 0.15
    base: 21.88
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 23.71
  coverage:
    artifact_dirs: 9
    catalog_earned: 39.0
    catalog_earned_first_party: 12.0
    catalog_gap: 76.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 61.7
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 4.7
    discoverability: 51.8
    operational_transparency: 9.5
  provenance:
    conformance: first-party
  regulatory:
    applies: true
    matched_via: tags
    regime: Payments
    regime_id: payments
    score: 31.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: OpenUnit Domain Security
  slug: openunit-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: openunit
tags:
- Company
- Self Storage
- Property Management
- Payments
- Point-of-Sale
- CRM
- Real Estate
website: https://www.openunit.com/
---
