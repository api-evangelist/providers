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
  score: 0.7
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 2
common:
- group: commercial
  href: https://artifacts.apis.io/vyapar/plans/vyapar-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/vyapar-plans-pricing.yml
- group: agent
  href: https://artifacts.apis.io/vyapar/llms/vyapar-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/vyapar-llms.txt
- group: agent
  href: https://artifacts.apis.io/vyapar/llms/vyapar-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/vyapar-com-llms.txt
- group: other
  href: https://artifacts.apis.io/vyapar/hosts/vyapar-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/vyapar-hosts.yml
- group: other
  href: https://artifacts.apis.io/vyapar/vendors/vyapar-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/vyapar-vendors.yml
- group: auth
  href: https://artifacts.apis.io/vyapar/security/vyapar-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/vyapar-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://vyapar.com/
- group: company
  title: ''
  type: Website
  url: https://vyaparapp.in/
- group: commercial
  title: ''
  type: Pricing
  url: https://vyaparapp.in/pricing
- group: company
  title: ''
  type: Blog
  url: https://vyaparapp.in/blog/
- group: company
  title: ''
  type: About
  url: https://vyaparapp.in/about-us
- group: operate
  title: ''
  type: Support
  url: https://vyaparapp.in/contact-us
- group: commercial
  title: ''
  type: TermsOfService
  url: https://vyaparapp.in/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://vyaparapp.in/privacy
- group: company
  title: ''
  type: Careers
  url: https://vyaparapp.in/careers
- group: other
  title: ''
  type: X
  url: https://twitter.com/vyaparapp
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/vyapar-tech-solutions/
- group: learn
  title: ''
  type: YouTube
  url: https://www.youtube.com/channel/UCPyg1bziA6iTfjjX-IwGlhQ
coverage:
  checked: '2026-12-24'
  detail: Neither vyapar.com nor vyaparapp.in (homepages, sitemaps, and the 25KB vyaparapp.in/llms.txt index of every page) links any API reference, developer portal or published contract; the only "integrations" pages cover printers, barcode scanners and UPI payment links, and fixed-path contract probes on vyapar.com, vyaparapp.in, api.vyapar.com and api.vyaparapp.in all missed.
  evidence:
  - status: 200
    url: https://vyapar.com/
  - status: 200
    url: https://vyaparapp.in/
  - status: 200
    url: https://vyaparapp.in/llms.txt
  - status: 200
    url: https://vyaparapp.in/sitemap.xml
  - status: 200
    url: https://vyapar.com/sitemap.xml
  reason: no-developer-program
  state: none
created: '2026-12-24'
description: Vyapar (Simply Vyapar Apps Pvt. Ltd.) is an Indian business management software company whose mobile and desktop app lets small businesses create GST invoices, manage inventory, keep accounts, record payments and run reports. It serves India via vyaparapp.in and international markets such as the UAE via vyapar.com, with POS, e-invoicing and OCR scanning features. No public developer API, API documentation or developer portal was found on its sites.
image: https://vyapar.com/wp-content/uploads/2024/05/Hero-Image-WEBP.webp
layout: provider
modified: '2026-12-24'
name: Vyapar
nav: Providers
network: true
overview: 'Vyapar is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Accounting, Invoicing, GST, and Inventory.


  Vyapar''s developer surface includes pricing, engineering blog, support, YouTube channel, and 14 more developer resources.'
plans:
- name: Vyapar Plans Pricing
  plan_count: 3
  slug: vyapar-plans-pricing
random_paper: 19
score:
  band: emerging
  composite: 16.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.83
      facet: regulatory
      mean: 15.1
      score: 9.6
      weight: 0.15
    base: 17.16
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 16.34
  coverage:
    artifact_dirs: 10
    catalog_earned: 39.0
    catalog_earned_first_party: 12.0
    catalog_gap: 76.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 51.1
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 7.0
    discoverability: 55.4
    operational_transparency: 0.0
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
    score: 9.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Vyapar Domain Security
  slug: vyapar-domain-security
  summary_line: TLSv1.3 · DMARC
slug: vyapar
tags:
- Company
- Accounting
- Invoicing
- GST
- Inventory
- Point-of-Sale
- Small Business
- India
website: https://vyapar.com/
---
