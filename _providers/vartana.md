---
access_model:
  confidence: low
  label: Enterprise
  onboarding: unknown
  pricing: enterprise
  public: false
  source:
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
- group: design
  href: https://artifacts.apis.io/vartana/lifecycle/vartana-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/vartana-lifecycle.yml
- group: other
  href: https://artifacts.apis.io/vartana/hosts/vartana-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/vartana-hosts.yml
- group: build
  href: https://artifacts.apis.io/vartana/integrations/vartana-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/vartana-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/vartana/vendors/vartana-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/vartana-vendors.yml
- group: operate
  title: ''
  type: StatusPage
  url: https://status.vartana.com/
- group: auth
  href: https://artifacts.apis.io/vartana/security/vartana-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/vartana-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.vartana.com/
- group: company
  title: ''
  type: About
  url: https://www.vartana.com/company/about-us
- group: company
  title: ''
  type: Blog
  url: https://www.vartana.com/company/blogs
- group: commercial
  title: ''
  type: Pricing
  url: https://www.vartana.com/pricing
- group: operate
  title: ''
  type: Support
  url: https://www.vartana.com/support
- group: operate
  title: ''
  type: FAQ
  url: https://www.vartana.com/company/faqs
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.vartana.com/terms-and-conditions
- group: build
  title: ''
  type: Integrations
  url: https://www.vartana.com/products/integrations
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/vartana
- group: company
  title: ''
  type: Twitter
  url: https://twitter.com/VartanaInc
created: '2026-12-24'
description: Vartana is an AI-powered B2B vendor financing and sales-closing platform. It lets vendors offer buyers flexible payment options and financing at checkout, with automated credit approvals, a buyer and vendor experience embedded in the CRM, and a capital marketplace that matches buyer financing requests to banks and lenders. It serves technology, healthcare and construction sellers, enterprises and resellers. Vartana was acquired by Capchase in 2025 and now operates as a Capchase company; its vendor dashboard has moved to Capchase.
image: https://vartana-assets-stage.s3.us-east-1.amazonaws.com/website_assets/vartana-linkedin-og.png
layout: provider
modified: '2026-12-24'
name: Vartana
nav: Providers
network: true
overview: 'Vartana is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Fintech, B2B Payments, Vendor Financing, and Sales Financing.


  Vartana''s developer surface includes engineering blog, pricing, support, FAQ, and 12 more developer resources.'
plans:
- name: Vartana Plans Pricing
  plan_count: 0
  slug: vartana-plans-pricing
random_paper: 29
rate_limits:
- limit_count: 0
  name: Vartana Rate Limits
  slug: vartana-rate-limits
score:
  band: minimal
  composite: 9.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -2.11
      facet: regulatory
      mean: 19.5
      score: 5.4
      weight: 0.15
    base: 11.48
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 9.36
  coverage:
    artifact_dirs: 11
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 17.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 7.0
    discoverability: 48.2
    operational_transparency: 14.3
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Payments
    regime_id: payments
    score: 5.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Vartana Domain Security
  slug: vartana-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: vartana
tags:
- Company
- Fintech
- B2B Payments
- Vendor Financing
- Sales Financing
- Embedded Finance
- Buy Now Pay Later
website: https://www.vartana.com/
---
