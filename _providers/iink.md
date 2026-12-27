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
- description: iink provides payment processing APIs as described on their pricing page.
  name: iink API
  slug: iink-api
artifact_total: 4
common:
- group: commercial
  href: https://artifacts.apis.io/iink/plans/iink-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/iink-plans-pricing.yml
- group: auth
  title: ''
  type: Compliance
  url: https://iink.com:443/
- group: other
  href: https://artifacts.apis.io/iink/hosts/iink-hosts.yml
  title: ''
  type: Hosts
  url: hosts/iink-hosts.yml
- group: other
  href: https://artifacts.apis.io/iink/vendors/iink-vendors.yml
  title: ''
  type: Vendors
  url: vendors/iink-vendors.yml
- group: operate
  title: ''
  type: Support
  url: https://help.iink.com/en/knowledge-base?hsLang=en
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://iink.com/terms/privacy-policy?hsLang=en
- group: commercial
  title: ''
  type: Pricing
  url: https://iink.com/pricing
- group: company
  title: ''
  type: Blog
  url: https://blog.iink.com/blog
- group: start
  title: ''
  type: GettingStarted
  url: https://help.iink.com/en/knowledge-base/getting-started?hsLang=en
- group: docs
  title: ''
  type: Documentation
  url: https://help.iink.com/
- group: auth
  href: https://artifacts.apis.io/iink/security/iink-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/iink-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/iink/security/iink-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/iink-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://iink.com/
coverage:
  checked: '2026-12-04'
  detail: No OpenAPI, AsyncAPI, GraphQL, gRPC, or WSDL contracts were found despite public pricing documentation.
  evidence:
  - status: 200
    url: https://iink.com/pricing
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-12-03'
description: iink Payments provides a digital payments network for property insurance claim checks. It enables public adjusters, property attorneys, contractors, homeowners, and mortgage servicers to remotely capture checks, obtain digital endorsements, and split multi‑party payments via ACH or RTP. The platform also handles mortgage company documentation and offers real‑time status tracking for claim proceeds.
layout: provider
modified: '2026-12-03'
name: iink Payments
nav: Providers
network: true
overview: 'iink Payments is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Payments, Insurance, and Mortgage.


  iink Payments'' developer surface includes support, pricing, engineering blog, getting-started guide, documentation, and 8 more developer resources.'
plans:
- name: iink Payments Plans Pricing
  plan_count: 5
  slug: iink-plans-pricing
random_paper: 27
score:
  band: emerging
  composite: 20.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.92
      facet: regulatory
      mean: 16.6
      score: 10.5
      weight: 0.15
    base: 21.1
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 20.19
  coverage:
    artifact_dirs: 11
    catalog_earned: 37.0
    catalog_earned_first_party: 12.0
    catalog_gap: 78.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 55.3
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 27.9
    discoverability: 44.6
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 20.2
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Insurance
    regime_id: insurance
    score: 10.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/iink/iink-2026-12-08T215952.png
security:
- kind: domain-security
  name: iink Payments Domain Security
  slug: iink-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: trust-center
  name: iink Payments Trust Center
  slug: iink-trust-center
  summary_line: SOC 2
slug: iink
tags:
- Payments
- Insurance
- Mortgage
website: https://iink.com/
---
