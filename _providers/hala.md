---
access_model:
  confidence: low
  label: Free
  onboarding: unknown
  pricing: free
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
artifact_total: 2
common:
- group: commercial
  href: https://artifacts.apis.io/hala/plans/hala-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/hala-plans-pricing.yml
- group: other
  href: https://artifacts.apis.io/hala/hosts/hala-hosts.yml
  title: ''
  type: Hosts
  url: hosts/hala-hosts.yml
- group: build
  href: https://artifacts.apis.io/hala/integrations/hala-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/hala-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/hala/vendors/hala-vendors.yml
  title: ''
  type: Vendors
  url: vendors/hala-vendors.yml
- group: auth
  href: https://artifacts.apis.io/hala/security/hala-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/hala-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://hala.com/
- group: commercial
  title: ''
  type: Pricing
  url: https://hala.com/en/pricing
- group: operate
  title: ''
  type: Support
  url: https://hala.com/en/contact-us
- group: operate
  title: ''
  type: FAQ
  url: https://hala.com/en/faqs
- group: company
  title: ''
  type: About
  url: https://hala.com/en/about-us
- group: commercial
  title: ''
  type: TermsOfService
  url: https://hala.com/static/tcs-merchants-en.html
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://hala.com/static/privacy-policy-en.html
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/halapayments
- group: other
  title: ''
  type: X
  url: https://x.com/Hala_payment
- group: company
  title: ''
  type: Instagram
  url: https://www.instagram.com/hala.payment
created: '2026-12-16'
description: Hala (Hala Payments Company) is a Saudi Arabian fintech platform for small and medium enterprises and freelancers, regulated as an EMI by the Saudi Central Bank (SAMA). It offers an all-in-one business account (SME, corporate, freelancer and multi-user accounts), Hala debit and corporate cards, local transfers, SADAD bill payments, wallet-to-wallet transfers, online payments, payment terminals and SoftPOS, expense management, payroll and POS financing. Hala does not publish a public developer portal or API reference on hala.com. Backed by QED Investors.
image: https://cdn.hala.com/website/images/logos/logo.svg
layout: provider
modified: '2026-12-16'
name: Hala
nav: Providers
network: true
overview: 'Hala is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Fintech, Payments, Business Banking, and Small Business.


  Hala''s developer surface includes pricing, support, FAQ, and 12 more developer resources.'
plans:
- name: Hala Plans Pricing
  plan_count: 1
  slug: hala-plans-pricing
random_paper: 6
score:
  band: emerging
  composite: 12.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.34
      facet: regulatory
      mean: 19.5
      score: 10.6
      weight: 0.15
    base: 14.28
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 12.95
  coverage:
    artifact_dirs: 9
    catalog_earned: 35.0
    catalog_earned_first_party: 8.0
    catalog_gap: 80.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.8
  facets:
    access_clarity: 42.6
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 4.7
    discoverability: 48.2
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - saudi-arabia
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - mena
    - middle-east
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 12.1
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Payments
    regime_id: payments
    score: 10.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Hala Domain Security
  slug: hala-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
slug: hala
tags:
- Company
- Fintech
- Payments
- Business Banking
- Small Business
- Point-of-Sale
- Expense Management
- Saudi Arabia
website: https://hala.com/
---
