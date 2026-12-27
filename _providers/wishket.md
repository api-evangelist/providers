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
- group: other
  href: https://artifacts.apis.io/wishket/vendors/wishket-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/wishket-vendors.yml
- group: commercial
  href: https://artifacts.apis.io/wishket/plans/wishket-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/wishket-plans-pricing.yml
- group: agent
  href: https://artifacts.apis.io/wishket/llms/wishket-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/wishket-llms.txt
- group: other
  href: https://artifacts.apis.io/wishket/hosts/wishket-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/wishket-hosts.yml
- group: build
  href: https://artifacts.apis.io/wishket/packages/wishket-packages.yml
  title: ''
  type: SDKs
  url: packages/wishket-packages.yml
- group: build
  href: https://artifacts.apis.io/wishket/packages/wishket-packages.yml
  title: ''
  type: Packages
  url: packages/wishket-packages.yml
- group: start
  title: ''
  type: SignUp
  url: https://auth.wishket.com/signup?next=/project/create/
- group: auth
  href: https://artifacts.apis.io/wishket/security/wishket-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/wishket-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.wishket.com/
- group: company
  title: ''
  type: About
  url: https://www.wishket.com/company-intro/
- group: operate
  title: ''
  type: Support
  url: https://www.wishket.com/customer-support/client/
- group: commercial
  title: ''
  type: Pricing
  url: https://www.wishket.com/customer-support/price/
- group: company
  title: ''
  type: Blog
  url: https://blog.wishket.com/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/wishket
- group: commercial
  title: ''
  type: TermsOfService
  url: https://auth.wishket.com/terms/service
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://auth.wishket.com/terms/privacy
created: '2026-12-25'
description: Wishket (위시켓, operated by (주)위시켓) is a South Korean IT project outsourcing marketplace that connects businesses with vetted freelance developers and software development agencies. Clients post web, app, AI and other software projects, receive quotes and are matched with partners, with escrow-style payment protection, enterprise outsourcing management, a project case search, a store of packaged solutions, and the Yozm IT and Wishket blog content channels. No public developer API is published on its site.
image: https://media.wishket.com/images/wishket/packages/seo/wishket_og_image.png
layout: provider
modified: '2026-12-25'
name: Wishket
nav: Providers
network: true
overview: 'Wishket is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Freelance Marketplace, IT Outsourcing, Software Development, and South Korea.


  Wishket''s developer surface includes signup flow, support, pricing, engineering blog, and 12 more developer resources.'
plans:
- name: Wishket Plans Pricing
  plan_count: 5
  slug: wishket-plans-pricing
random_paper: 7
score:
  band: emerging
  composite: 20.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.99
      facet: regulatory
      mean: 15.1
      score: 8.5
      weight: 0.15
    base: 21.3
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 20.31
  coverage:
    artifact_dirs: 10
    catalog_earned: 39.0
    catalog_earned_first_party: 12.0
    catalog_gap: 76.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 61.7
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 14.0
    discoverability: 55.4
    operational_transparency: 4.8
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
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 8.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Wishket Domain Security
  slug: wishket-domain-security
  summary_line: TLSv1.2 · DMARC
slug: wishket
tags:
- Company
- Freelance Marketplace
- IT Outsourcing
- Software Development
- South Korea
- Marketplace
- Freelancers
website: https://www.wishket.com/
---
