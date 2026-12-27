---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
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
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 19.2
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 1
common:
- group: agent
  href: https://artifacts.apis.io/commonwealth-joe/llms/commonwealth-joe-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/commonwealth-joe-llms.txt
- group: agent
  href: https://artifacts.apis.io/commonwealth-joe/well-known/commonwealth-joe-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/commonwealth-joe-well-known.yml
- group: other
  href: https://artifacts.apis.io/commonwealth-joe/hosts/commonwealth-joe-hosts.yml
  title: ''
  type: Hosts
  url: hosts/commonwealth-joe-hosts.yml
- group: other
  href: https://artifacts.apis.io/commonwealth-joe/vendors/commonwealth-joe-vendors.yml
  title: ''
  type: Vendors
  url: vendors/commonwealth-joe-vendors.yml
- group: company
  title: ''
  type: Newsroom
  url: https://commonwealthjoe.com/pages/press
- group: start
  title: ''
  type: Login
  url: https://commonwealthjoe.com/account/login
- group: auth
  href: https://artifacts.apis.io/commonwealth-joe/security/commonwealth-joe-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/commonwealth-joe-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://commonwealthjoe.com
- group: company
  title: ''
  type: About
  url: https://commonwealthjoe.com/pages/about
- group: company
  title: ''
  type: Blog
  url: https://commonwealthjoe.com/blogs/blog
- group: operate
  title: ''
  type: Contact
  url: https://commonwealthjoe.com/pages/contact
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://commonwealthjoe.com/pages/privacy-policy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://commonwealthjoe.com/pages/terms-conditions
- group: commercial
  href: https://artifacts.apis.io/commonwealth-joe/terms/commonwealth-joe-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/commonwealth-joe-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/commonwealth-joe/privacy/commonwealth-joe-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/commonwealth-joe-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/commonwealth-joe/eligibility/commonwealth-joe-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/commonwealth-joe-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/commonwealth-joe/ai-preferences/commonwealth-joe-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/commonwealth-joe-ai-preferences.yml
coverage:
  checked: '2026-10-09'
  detail: Commonwealth Joe provides no public developer program or API documentation.
  evidence:
  - status: 200
    url: https://commonwealthjoe.com/api/graphql
  reason: no-developer-program
  state: none
created: '2026-10-09'
description: Commonwealth Joe Coffee Roasters is a specialty coffee company based in Washington, D.C., offering freshly roasted beans, cold brew, and coffee‑as‑a‑service for offices and retail customers. They operate retail cafés, an online shop, and wholesale programs, emphasizing sustainability and community values. Their website provides product catalogs, subscription options, a blog, and corporate information, but no public API documentation is currently available.
image: http://commonwealthjoe.com/cdn/shop/files/Image_11-4-25_at_7.35_PM_1200x1200.jpg?v=1762303040
layout: provider
modified: '2026-10-09'
name: Commonwealth Joe
nav: Providers
network: true
overview: 'Commonwealth Joe is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Coffee, Retail, Subscription, and Wholesale.


  Commonwealth Joe''s developer surface includes engineering blog and 16 more developer resources.'
random_paper: 17
score:
  band: emerging
  composite: 13.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.66
      facet: regulatory
      mean: 15.1
      score: 10.7
      weight: 0.15
    base: 14.25
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 13.59
  coverage:
    artifact_dirs: 13
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 40.4
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 2.3
    discoverability: 57.1
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-states
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - north-america
  previous_composite: 13.6
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 10.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/commonwealth-joe/commonwealth-joe-2026-11-03T124945.png
security:
- kind: domain-security
  name: Commonwealth Joe Domain Security
  slug: commonwealth-joe-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: commonwealth-joe
tags:
- Company
- Coffee
- Retail
- Subscription
- Wholesale
- WashingtonDC
website: https://commonwealthjoe.com
---
