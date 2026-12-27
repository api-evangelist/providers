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
api_count: 1
apis:
- description: Haven's API for mortgage servicers and subservicers. Its developer documentation at docs.havenservicing.com sits behind a password page (/password?redirect=%2F), so the public cannot read the referenc
  name: Haven API
  slug: haven-api
artifact_total: 4
common:
- group: auth
  title: ''
  type: Compliance
  url: https://havenservicing.com/security/
- group: design
  href: https://artifacts.apis.io/havenservicing-com/conformance/havenservicing-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/havenservicing-com-conformance.yml
- group: other
  href: https://artifacts.apis.io/havenservicing-com/hosts/havenservicing-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/havenservicing-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/havenservicing-com/vendors/havenservicing-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/havenservicing-com-vendors.yml
- group: company
  title: ''
  type: Website
  url: https://havenservicing.com/
- group: auth
  href: https://artifacts.apis.io/havenservicing-com/security/havenservicing-com-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/havenservicing-com-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/havenservicing-com/security/havenservicing-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/havenservicing-com-domain-security.yml
- group: auth
  title: ''
  type: Security
  url: https://havenservicing.com/security/
- group: auth
  title: ''
  type: VulnerabilityDisclosure
  url: https://havenservicing.com/coordinated-disclosure-policy/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://havenservicing.com/privacy-policy/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://havenservicing.com/terms-of-use/
- group: operate
  title: ''
  type: Support
  url: https://havenservicing.com/contact/
- group: company
  title: ''
  type: About
  url: https://havenservicing.com/about/
- group: company
  title: ''
  type: Careers
  url: https://havenservicing.com/careers/
- group: company
  title: ''
  type: Press
  url: https://havenservicing.com/pressroom/
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/haven-2/
coverage:
  checked: '2026-12-16'
  detail: docs.havenservicing.com redirects every path to a password page (/password?redirect=%2F), and Haven publishes no OpenAPI. The only machine-readable contract, an "HDS API" FastAPI document, is served from unadvertised non-production hosts (hds-api.development/uat/pt.havenservicing.com) and was left unsaved.
  evidence:
  - status: 200
    url: https://docs.havenservicing.com/
  - status: 200
    url: https://hds-api.development.havenservicing.com/openapi.json
  - status: 404
    url: https://hds-api.development.havenservicing.com/
  reason: customer-only-docs
  state: gated
created: '2026-12-16'
description: Haven (havenservicing.com) is a digital relationship platform purpose built for mortgage servicers, subservicers and lenders to engage and retain homeowners. It gives borrowers a digital homeownership experience that integrates into an existing servicing stack, whether servicing is done in-house or through a subservicer, and lets servicers launch deeper engagement with their borrowers in weeks rather than months. Haven is a Y Combinator-backed company. Its developer documentation at docs.havenservicing.com is password-protected.
image: https://havenservicing.com/favicon.ico
layout: provider
modified: '2026-12-16'
name: Haven
nav: Providers
network: true
overview: 'Haven is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Mortgage Servicing, Mortgage Lending, Homeowners, and Borrower Engagement.


  Haven''s developer surface includes support and 15 more developer resources.'
plans:
- name: Haven Plans Pricing
  plan_count: 0
  slug: havenservicing-com-plans-pricing
random_paper: 24
score:
  band: emerging
  composite: 20.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.52
      facet: regulatory
      mean: 15.1
      score: 31.9
      weight: 0.15
    base: 18.07
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 20.59
  coverage:
    artifact_dirs: 10
    catalog_earned: 32.0
    catalog_earned_first_party: 0.0
    catalog_gap: 83.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 4.6
  facets:
    access_clarity: 29.8
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 14.0
    discoverability: 58.9
    operational_transparency: 9.5
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 16.0
  provenance:
    conformance: first-party
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 31.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Haven Domain Security
  slug: havenservicing-com-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: trust-center
  name: Haven Trust Center
  slug: havenservicing-com-trust-center
  summary_line: SOC 2
slug: havenservicing-com
tags:
- Company
- Mortgage Servicing
- Mortgage Lending
- Homeowners
- Borrower Engagement
- Customer Retention
- Fintech
- Real Estate
website: https://havenservicing.com/
---
