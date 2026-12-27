---
access_model:
  confidence: low
  gated: none
  gated_source:
  - onboarding
  label: Self-serve signup
  onboarding: self-serve
  pricing: unknown
  public: false
  source:
  - authentication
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
  score: 2.5
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: API to retrieve facility-specific compliance obligations and legal foundations.
  name: Compliance Intelligence
  slug: compliance-intelligence
artifact_total: 3
common:
- group: design
  href: https://artifacts.apis.io/enhesa/conventions/enhesa-conventions.yml
  title: ''
  type: Conventions
  url: conventions/enhesa-conventions.yml
- group: auth
  href: https://artifacts.apis.io/enhesa/authentication/enhesa-authentication.yml
  title: ''
  type: Authentication
  url: authentication/enhesa-authentication.yml
- group: design
  href: https://artifacts.apis.io/enhesa/conformance/enhesa-conformance.yml
  title: ''
  type: Conformance
  url: conformance/enhesa-conformance.yml
- group: other
  href: https://artifacts.apis.io/enhesa/hosts/enhesa-hosts.yml
  title: ''
  type: Hosts
  url: hosts/enhesa-hosts.yml
- group: other
  href: https://artifacts.apis.io/enhesa/vendors/enhesa-vendors.yml
  title: ''
  type: Vendors
  url: vendors/enhesa-vendors.yml
- group: auth
  title: ''
  type: TrustCenter
  url: https://trust.enhesa.com
- group: operate
  title: ''
  type: Support
  url: https://www.enhesa.com/product-intelligence/help
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.enhesa.com/privacy-policy
- group: company
  title: ''
  type: Newsroom
  url: https://www.enhesa.com/press
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.enhesa.com/compliance-intelligence#getting-started
- group: docs
  title: ''
  type: APIReference
  url: https://docs.enhesa.com/
- group: auth
  href: https://artifacts.apis.io/enhesa/security/enhesa-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/enhesa-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.enhesa.com
- group: company
  title: ''
  type: About
  url: https://www.enhesa.com/about
- group: operate
  title: ''
  type: Contact
  url: https://www.enhesa.com/contact-us
- group: commercial
  title: ''
  type: Pricing
  url: https://www.enhesa.com/pricing
- group: company
  title: ''
  type: Careers
  url: https://www.enhesa.com/careers
created: '2026-11-06'
description: Enhesa provides an AI‑powered regulatory compliance platform that helps organizations track environmental, health, safety, product, chemical and sustainability regulations across more than 450 jurisdictions. Leveraging AI‑enhanced intelligence, the service is trusted by over two hundred companies in the Global Fortune 500, offering real‑time insights, risk management, and automated reporting to ensure compliance and reduce operational risk.
image: https://cdn.prod.website-files.com/6a6c9be928935c472692d3a5/6a95925e0c69bf6abd1f3ee6_og.jpg
layout: provider
modified: '2026-11-06'
name: Enhesa
nav: Providers
network: true
overview: 'Enhesa is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Artificial Intelligence, Compliance, Environmental, and Sustainability.


  Enhesa''s developer surface includes authentication, support, getting-started guide, API reference, pricing, and 12 more developer resources.'
random_paper: 28
score:
  band: emerging
  composite: 15.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.63
      facet: regulatory
      mean: 15.1
      score: 19.3
      weight: 0.15
    base: 15.27
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 15.9
  coverage:
    artifact_dirs: 11
    catalog_earned: 37.0
    catalog_earned_first_party: 0.0
    catalog_gap: 78.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 23.4
    contract_governance: 4.5
    contract_quality: 0.0
    developer_ergonomics: 16.3
    discoverability: 67.9
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 15.9
  provenance:
    conformance: derived
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 19.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: Enhesa Authentication
  slug: enhesa-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: Enhesa Domain Security
  slug: enhesa-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: enhesa
tags:
- Company
- Artificial Intelligence
- Compliance
- Environmental
- Sustainability
website: https://www.enhesa.com
---
