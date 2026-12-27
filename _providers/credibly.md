---
access_model:
  confidence: low
  label: Paid · Requires approval
  onboarding: approval
  pricing: paid
  public: false
  source:
  - plans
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
    rate_limit_signal: derived
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 18.9
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: 'REST API (V2) enabling approved broker and referral partners to submit loan applications, upload supporting documentation, receive webhook-based status updates, identify outstanding stipulations, and '
  name: Credibly Lender API
  slug: credibly-lender-api
artifact_total: 5
common:
- group: auth
  href: https://artifacts.apis.io/credibly/security/credibly-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/credibly-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.credibly.com/
- group: docs
  title: ''
  type: Documentation
  url: https://www.credibly.com/where-you-can-find-our-financing/
- group: company
  title: ''
  type: Blog
  url: https://www.credibly.com/incredibly/blog/
- group: commercial
  title: ''
  type: Pricing
  url: https://www.credibly.com/working-capital-loans/
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/credibly
- group: other
  title: ''
  type: X
  url: https://x.com/credibly360
- group: start
  title: ''
  type: PartnerPortal
  url: https://portal.credibly.com/
- group: operate
  title: ''
  type: Contact
  url: https://www.credibly.com/contact/
- group: commercial
  href: https://artifacts.apis.io/credibly/plans/credibly-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/credibly-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/credibly/rate-limits/credibly-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/credibly-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/credibly/finops/credibly-finops.yml
  title: ''
  type: FinOps
  url: finops/credibly-finops.yml
created: '2026-06-13'
description: Credibly is a small business lending platform offering a REST API (API V2) for originating merchant cash advances, working capital loans, business lines of credit, equipment financing, and SBA loans through an approved broker and referral partner network. The API supports application submission, multi-part document uploads, stipulation identification, and webhook-based status notifications within a SOC 2-compliant environment.
finops:
- has_sources: false
  method: generated
  name: Credibly Finops
  primary_unit: ''
  service_category: ''
  slug: credibly-finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/credibly.png
layout: provider
modified: '2026-06-13'
name: Credibly
nav: Providers
network: true
overview: 'Credibly is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Small Business Lending, Merchant Cash Advance, Working Capital, Business Loans, and Fintech.


  Credibly''s developer surface includes documentation, engineering blog, pricing, and 9 more developer resources.'
plans:
- name: Credibly Plans Pricing
  plan_count: 7
  slug: credibly-plans-pricing
random_paper: 6
rate_limits:
- limit_count: 0
  name: Credibly Rate Limits
  slug: credibly-rate-limits
score:
  band: minimal
  composite: 10.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -2.63
      facet: regulatory
      mean: 19.5
      score: 2.0
      weight: 0.15
    base: 12.62
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 10.0
  coverage:
    artifact_dirs: 9
    catalog_earned: 40.0
    catalog_earned_first_party: 0.0
    catalog_gap: 75.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 14.9
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 11.6
    discoverability: 73.2
    operational_transparency: 0.0
  previous_composite: 10.0
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Payments
    regime_id: payments
    score: 2.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/credibly/credibly-2026-06-20T175222.png
security:
- kind: domain-security
  name: Credibly Domain Security
  slug: credibly-domain-security
  summary_line: TLSv1.3 · DMARC
slug: credibly
tags:
- Small Business Lending
- Merchant Cash Advance
- Working Capital
- Business Loans
- Fintech
- Lending API
- Partner Integration
website: https://www.credibly.com/
---
