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
  href: https://artifacts.apis.io/textnow/plans/textnow-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/textnow-plans-pricing.yml
- group: agent
  href: https://artifacts.apis.io/textnow/well-known/textnow-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/textnow-well-known.yml
- group: other
  href: https://artifacts.apis.io/textnow/hosts/textnow-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/textnow-hosts.yml
- group: other
  href: https://artifacts.apis.io/textnow/vendors/textnow-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/textnow-vendors.yml
- group: build
  href: https://artifacts.apis.io/textnow/packages/textnow-packages.yml
  title: ''
  type: SDKs
  url: packages/textnow-packages.yml
- group: build
  href: https://artifacts.apis.io/textnow/packages/textnow-packages.yml
  title: ''
  type: Packages
  url: packages/textnow-packages.yml
- group: operate
  title: ''
  type: Support
  url: https://help.textnow.com/hc/en-us
- group: company
  title: ''
  type: Newsroom
  url: https://www.textnow.com/press
- group: start
  title: ''
  type: Login
  url: https://www.textnow.com/login
- group: company
  title: ''
  type: Blog
  url: https://www.textnow.com/blog
- group: docs
  title: ''
  type: Documentation
  url: https://help.textnow.com/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/textnow
- group: auth
  href: https://artifacts.apis.io/textnow/security/textnow-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/textnow-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.textnow.com
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.textnow.com/legal/privacy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.textnow.com/legal/terms-of-use
- group: operate
  title: ''
  type: Contact
  url: https://www.textnow.com/contact
- group: company
  title: ''
  type: Careers
  url: https://www.textnow.com/careers
coverage:
  checked: '2026-12-23'
  detail: TextNow provides consumer communication services but does not publish a public developer program or API documentation.
  evidence:
  - status: dns_error
    url: https://api.textnow.com
  reason: no-developer-program
  state: none
created: '2026-12-23'
description: TextNow provides free calling and texting services over 5G and Wi‑Fi, offering unlimited talk and text plans, optional data add‑ons, and a virtual phone number. The company emphasizes no hidden fees, no contracts, and a kid‑friendly, ad‑free experience. It serves users in the United States with a mobile app on iOS, Android, and desktop, and supports international calling, voicemail, and messaging features. TextNow’s mission is to make communication accessible and affordable for everyone.
layout: provider
modified: '2026-12-23'
name: TextNow
nav: Providers
network: true
overview: 'TextNow is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Phone Service, Wireless, Texting, Calling, and International Calling.


  TextNow''s developer surface includes support, engineering blog, documentation, and 15 more developer resources.'
plans:
- name: TextNow Plans Pricing
  plan_count: 7
  slug: textnow-plans-pricing
random_paper: 33
score:
  band: emerging
  composite: 20.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.18
      facet: regulatory
      mean: 15.1
      score: 16.3
      weight: 0.15
    base: 20.56
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 20.74
  coverage:
    artifact_dirs: 9
    catalog_earned: 37.0
    catalog_earned_first_party: 12.0
    catalog_gap: 78.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 53.2
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 23.3
    discoverability: 46.4
    operational_transparency: 4.8
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 16.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: TextNow Domain Security
  slug: textnow-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: textnow
tags:
- Phone Service
- Wireless
- Texting
- Calling
- International Calling
- Data Plans
website: https://www.textnow.com
---
