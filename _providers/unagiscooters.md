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
    agentic_commerce: platform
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
    mcp_server: documented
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
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 10.2
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 4
common:
- group: commercial
  href: https://artifacts.apis.io/unagiscooters/plans/unagiscooters-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/unagiscooters-plans-pricing.yml
- group: auth
  href: https://artifacts.apis.io/unagiscooters/security/unagiscooters-vulnerability-disclosure.yml
  title: ''
  type: Security
  url: security/unagiscooters-vulnerability-disclosure.yml
- group: agent
  href: https://artifacts.apis.io/unagiscooters/llms/unagiscooters-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/unagiscooters-llms.txt
- group: auth
  href: https://artifacts.apis.io/unagiscooters/well-known/unagiscooters-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/unagiscooters-security.txt
- group: agent
  href: https://artifacts.apis.io/unagiscooters/well-known/unagiscooters-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/unagiscooters-well-known.yml
- group: other
  href: https://artifacts.apis.io/unagiscooters/hosts/unagiscooters-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/unagiscooters-hosts.yml
- group: other
  href: https://artifacts.apis.io/unagiscooters/vendors/unagiscooters-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/unagiscooters-vendors.yml
- group: company
  title: ''
  type: Newsroom
  url: https://unagiscooters.com/press/1/
- group: auth
  href: https://artifacts.apis.io/unagiscooters/security/unagiscooters-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/unagiscooters-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/unagiscooters/security/unagiscooters-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/unagiscooters-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://unagiscooters.com/
- group: company
  title: ''
  type: AboutUs
  url: https://unagiscooters.com/pages/about-us/
- group: operate
  title: ''
  type: Support
  url: https://unagiscooters.com/pages/customer-service/
- group: operate
  title: ''
  type: FAQ
  url: https://unagiscooters.com/pages/faq/
- group: company
  title: ''
  type: Blog
  url: https://unagiscooters.com/news/page/1/
- group: commercial
  title: ''
  type: Pricing
  url: https://unagiscooters.com/pages/unagi-all-access-scooter-subscription/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://unagiscooters.com/pages/terms-conditions/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://unagiscooters.com/pages/privacy-policy/
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/unagi-inc
- group: other
  title: ''
  type: EquityZen
  url: https://equityzen.com/company/unagiscooters
created: '2026-12-24'
description: Unagi Scooters (Unagi) is a US consumer micromobility brand that designs ultra-light, portable electric scooters such as the Model One and Model One Voyager, sold outright and through the All-Access Membership, a flat monthly subscription that bundles the scooter with servicing, theft and damage coverage. It also sells accessories, refurbished scooters and corporate discounts, and ships companion mobile apps for iOS and Android. The site footer names the operating entity as Scooter ORA ABC LLC dba Unagi. No public developer API, API documentation or developer portal is published on unagiscooters.com.
image: https://cdn.sanity.io/images/xl8ls2xi/production/640d58d8df990c4b2edd3ab84100baf0f1a8d4a0-1280x800.jpg?rect=0,64,1280,672&w=1200&h=630&q=85&auto=format
layout: provider
modified: '2026-12-24'
name: Unagi Scooters
nav: Providers
network: true
overview: 'Unagi Scooters is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Electric Scooters, Micromobility, Transportation, and Subscription.


  Unagi Scooters'' developer surface includes support, FAQ, engineering blog, pricing, and 16 more developer resources.'
plans:
- name: Unagi Scooters Plans Pricing
  plan_count: 1
  slug: unagiscooters-plans-pricing
random_paper: 14
rate_limits:
- limit_count: 0
  name: Unagi Scooters Rate Limits
  slug: unagiscooters-rate-limits
score:
  band: emerging
  composite: 19.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.84
      facet: regulatory
      mean: 15.1
      score: 20.7
      weight: 0.15
    base: 18.16
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 19.0
  coverage:
    artifact_dirs: 11
    catalog_earned: 35.0
    catalog_earned_first_party: 8.0
    catalog_gap: 80.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 42.6
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 7.0
    discoverability: 70.0
    operational_transparency: 9.5
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  provenance:
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 20.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Unagi Scooters Domain Security
  slug: unagiscooters-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Unagi Scooters Vulnerability Disclosure
  slug: unagiscooters-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: unagiscooters
tags:
- Company
- Electric Scooters
- Micromobility
- Transportation
- Subscription
- Consumer Electronics
- E-Commerce
website: https://unagiscooters.com/
---
