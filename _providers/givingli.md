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
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 6.3
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 2
common:
- group: commercial
  href: https://artifacts.apis.io/givingli/plans/givingli-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/givingli-plans-pricing.yml
- group: agent
  href: https://artifacts.apis.io/givingli/well-known/givingli-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/givingli-well-known.yml
- group: other
  href: https://artifacts.apis.io/givingli/hosts/givingli-hosts.yml
  title: ''
  type: Hosts
  url: hosts/givingli-hosts.yml
- group: other
  href: https://artifacts.apis.io/givingli/vendors/givingli-vendors.yml
  title: ''
  type: Vendors
  url: vendors/givingli-vendors.yml
- group: commercial
  title: ''
  type: Pricing
  url: https://givingli.com/business-gifting-platform/pricing
- group: docs
  title: ''
  type: Documentation
  url: https://help.givingli.com/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/Givingli
- group: auth
  href: https://artifacts.apis.io/givingli/security/givingli-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/givingli-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://givingli.com
- group: company
  title: ''
  type: About
  url: https://givingli.com/about
- group: company
  title: ''
  type: Blog
  url: https://givingli.com/blog-posts
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://givingli.com/privacy-policy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://givingli.com/terms-of-service
- group: operate
  title: ''
  type: Support
  url: https://help.givingli.com/hc/en-us
coverage:
  checked: '2026-12-02'
  detail: The provider's website does not expose any machine‑readable API specification.
  evidence:
  - status: 200
    url: https://givingli.com
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-12-02'
description: Givingli is an online gifting platform that enables businesses and individuals to send digital gift cards, cash, and physical gifts for any occasion. Users can choose from hundreds of brands, customize messages, and schedule deliveries. The service offers a Pro version for corporate gifting, providing bulk ordering, branding, and payout options. Givingli aims to simplify the gifting experience with a web‑based app and mobile support, allowing recipients to redeem or swap gifts via a digital wallet.
image: https://givingli.com/og/default.png
layout: provider
modified: '2026-12-02'
name: Givingli
nav: Providers
network: true
overview: 'Givingli is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Digital Gift Cards, Corporate Gifting, Consumer Gifting, Gift Wallet, and Pro Business Platform.


  Givingli''s developer surface includes pricing, documentation, engineering blog, support, and 10 more developer resources.'
plans:
- name: Givingli Plans Pricing
  plan_count: 2
  slug: givingli-plans-pricing
random_paper: 17
score:
  band: emerging
  composite: 16.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.84
      facet: regulatory
      mean: 19.5
      score: 13.9
      weight: 0.15
    base: 17.22
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 16.38
  coverage:
    artifact_dirs: 11
    catalog_earned: 35.0
    catalog_earned_first_party: 8.0
    catalog_gap: 80.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 42.6
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 16.3
    discoverability: 48.2
    operational_transparency: 4.8
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 16.4
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: tags
    regime: Payments
    regime_id: payments
    score: 13.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/givingli/givingli-2026-12-08T212427.png
security:
- kind: domain-security
  name: Givingli Domain Security
  slug: givingli-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: givingli
tags:
- Digital Gift Cards
- Corporate Gifting
- Consumer Gifting
- Gift Wallet
- Pro Business Platform
website: https://givingli.com
---
