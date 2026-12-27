---
access_model:
  confidence: low
  label: Paid
  onboarding: unknown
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
    markdown_negotiation: true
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
  score: 15.4
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 2
common:
- group: commercial
  href: https://artifacts.apis.io/elevate-formerly-bloom/plans/elevate-formerly-bloom-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/elevate-formerly-bloom-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/elevate-formerly-bloom/conformance/elevate-formerly-bloom-conformance.yml
  title: ''
  type: Conformance
  url: conformance/elevate-formerly-bloom-conformance.yml
- group: agent
  href: https://artifacts.apis.io/elevate-formerly-bloom/well-known/elevate-formerly-bloom-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/elevate-formerly-bloom-well-known.yml
- group: other
  href: https://artifacts.apis.io/elevate-formerly-bloom/hosts/elevate-formerly-bloom-hosts.yml
  title: ''
  type: Hosts
  url: hosts/elevate-formerly-bloom-hosts.yml
- group: build
  href: https://artifacts.apis.io/elevate-formerly-bloom/integrations/elevate-formerly-bloom-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/elevate-formerly-bloom-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/elevate-formerly-bloom/vendors/elevate-formerly-bloom-vendors.yml
  title: ''
  type: Vendors
  url: vendors/elevate-formerly-bloom-vendors.yml
- group: docs
  title: ''
  type: Documentation
  url: https://help.elevatepay.co/
- group: auth
  href: https://artifacts.apis.io/elevate-formerly-bloom/security/elevate-formerly-bloom-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/elevate-formerly-bloom-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.elevatepay.co
- group: company
  title: ''
  type: Blog
  url: https://www.elevatepay.co/blog
- group: commercial
  title: ''
  type: Pricing
  url: https://www.elevatepay.co/card-pricing
- group: operate
  title: ''
  type: Support
  url: https://help.elevatepay.co/hc/en-us
- group: operate
  title: ''
  type: StatusPage
  url: https://www.elevatepay.co/status
- group: start
  title: ''
  type: Login
  url: https://app.elevatepay.co/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://app.elevatepay.co/terms-and-conditions.html
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://app.elevatepay.co/privacy-policy.html
- group: other
  title: ''
  type: Feedback
  url: https://elevatepay.canny.io/wishlist
- group: company
  title: ''
  type: Twitter
  url: https://twitter.com/elevatepayhq
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/elevatepay
created: '2026-12-15'
description: Elevate Pay (legal entity Bloom Financial Technologies Inc, trading as Elevate Pay; listed in the Y Combinator portfolio as Elevate, formerly Bloom) is a financial technology company, not a bank, that offers USD accounts for freelancers and remote workers globally so they can receive payments from international employers and platforms such as Upwork, Deel and Fiverr. Banking services are provided through Merchants Commercial Bank, Member FDIC, and it also offers the Elevate Pay Secured Credit Visa Card issued by Zenus Bank International. No public developer API was found on its site.
image: https://framerusercontent.com/assets/gAp2cqksHtjegcaBxVESuRYM8g.png
layout: provider
modified: '2026-12-15'
name: Elevate Pay
nav: Providers
network: true
overview: 'Elevate Pay is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Fintech, Banking, Payments, and Freelancers.


  Elevate Pay''s developer surface includes documentation, engineering blog, pricing, support, and 15 more developer resources.'
plans:
- name: Elevate Pay Plans Pricing
  plan_count: 1
  slug: elevate-formerly-bloom-plans-pricing
random_paper: 9
score:
  band: emerging
  composite: 22.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.4
      facet: regulatory
      mean: 20.4
      score: 17.7
      weight: 0.15
    base: 22.76
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 22.36
  coverage:
    artifact_dirs: 11
    catalog_earned: 35.0
    catalog_earned_first_party: 8.0
    catalog_gap: 80.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 4.3
  facets:
    access_clarity: 53.2
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 16.3
    discoverability: 48.2
    operational_transparency: 14.3
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 18.1
  provenance:
    conformance: first-party
    mcp: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Banking & Open Finance
    regime_id: banking_open_finance
    score: 17.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Elevate Pay Domain Security
  slug: elevate-formerly-bloom-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: elevate-formerly-bloom
tags:
- Company
- Fintech
- Banking
- Payments
- Freelancers
- Remote Work
- Cross-Border Payments
website: https://www.elevatepay.co
---
