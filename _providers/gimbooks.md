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
  score: 17.3
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 3
common:
- group: commercial
  href: https://artifacts.apis.io/gimbooks/plans/gimbooks-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/gimbooks-plans-pricing.yml
- group: agent
  href: https://artifacts.apis.io/gimbooks/llms/gimbooks-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/gimbooks-llms.txt
- group: agent
  href: https://artifacts.apis.io/gimbooks/well-known/gimbooks-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/gimbooks-well-known.yml
- group: other
  href: https://artifacts.apis.io/gimbooks/hosts/gimbooks-hosts.yml
  title: ''
  type: Hosts
  url: hosts/gimbooks-hosts.yml
- group: other
  href: https://artifacts.apis.io/gimbooks/vendors/gimbooks-vendors.yml
  title: ''
  type: Vendors
  url: vendors/gimbooks-vendors.yml
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/GimBooks
- group: auth
  href: https://artifacts.apis.io/gimbooks/security/gimbooks-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/gimbooks-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.gimbooks.com/
- group: company
  title: ''
  type: About
  url: https://www.gimbooks.com/about-us
- group: commercial
  title: ''
  type: Pricing
  url: https://www.gimbooks.com/pricing
- group: company
  title: ''
  type: Blog
  url: https://www.gimbooks.com/blog/
- group: operate
  title: ''
  type: ChangeLog
  url: https://www.gimbooks.com/product-updates
- group: operate
  title: ''
  type: Support
  url: https://www.gimbooks.com/contact-us
- group: learn
  title: ''
  type: Tutorials
  url: https://www.gimbooks.com/video-tutorials
- group: company
  title: ''
  type: Partners
  url: https://www.gimbooks.com/partners
- group: company
  title: ''
  type: Careers
  url: https://www.gimbooks.com/careers
- group: start
  title: ''
  type: Login
  url: https://dashboard.gimbooks.com/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.gimbooks.com/terms-and-conditions
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.gimbooks.com/privacy-policy
- group: company
  title: ''
  type: Twitter
  url: https://twitter.com/Gimbooks
created: '2026-12-16'
description: GimBooks, built by Gim Info Solutions Pvt. Ltd., is a mobile-first GST billing, invoicing and accounting platform for Indian MSMEs. Businesses use its Android, iOS and web apps to create GST and non-GST invoices, generate e-invoices (IRN and signed QR codes) and e-way bills, manage inventory, purchases, quotations, delivery challans, credit and debit notes, ledgers and expenses, and file GSTR-1 and GSTR-3B returns. The company is backed by Y Combinator. No public developer API, API documentation or developer portal was found on its website.
image: https://www.gimbooks.com/og-image.png
layout: provider
modified: '2026-12-16'
name: GimBooks
nav: Providers
network: true
overview: 'GimBooks is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, GST, Invoicing, Billing, and Accounting.


  GimBooks'' developer surface includes pricing, engineering blog, changelog, support, and 16 more developer resources.'
plans:
- name: GimBooks Plans Pricing
  plan_count: 4
  slug: gimbooks-plans-pricing
random_paper: 19
rate_limits:
- limit_count: 0
  name: GimBooks Rate Limits
  slug: gimbooks-rate-limits
score:
  band: emerging
  composite: 22.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.51
      facet: regulatory
      mean: 15.1
      score: 18.5
      weight: 0.15
    base: 21.75
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 22.26
  coverage:
    artifact_dirs: 12
    catalog_earned: 39.0
    catalog_earned_first_party: 12.0
    catalog_gap: 76.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 2.9
  facets:
    access_clarity: 61.7
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 7.0
    discoverability: 55.4
    operational_transparency: 19.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - india
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - india-south-asia
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 19.4
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 18.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: GimBooks Domain Security
  slug: gimbooks-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
slug: gimbooks
tags:
- Company
- GST
- Invoicing
- Billing
- Accounting
- E-Invoicing
- Inventory
- India
- MSME
- Y Combinator
website: https://www.gimbooks.com/
---
