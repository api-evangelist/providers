---
access_model:
  confidence: low
  label: Enterprise
  onboarding: unknown
  pricing: enterprise
  public: false
  source:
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
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 2.5
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 3
common:
- group: other
  href: https://artifacts.apis.io/progyny/hosts/progyny-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/progyny-hosts.yml
- group: other
  href: https://artifacts.apis.io/progyny/vendors/progyny-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/progyny-vendors.yml
- group: auth
  href: https://artifacts.apis.io/progyny/security/progyny-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/progyny-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.progyny.com/
- group: operate
  title: ''
  type: Support
  url: https://progyny.com/support/individuals
- group: company
  title: ''
  type: Blog
  url: https://progyny.com/blog
- group: company
  title: ''
  type: Newsroom
  url: https://progyny.com/newsroom
- group: commercial
  title: ''
  type: TermsOfService
  url: https://progyny.com/terms-of-use
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://progyny.com/privacy-policy
- group: start
  title: ''
  type: Login
  url: https://member.progyny.com/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/progyny
- group: operate
  title: ''
  type: Contact
  url: https://progyny.com/contact-us
- group: other
  title: ''
  type: DataSubjectRequest
  url: https://progyny.com/lp/consumer-rights-request-form/
- group: commercial
  title: ''
  type: GlobalPrivacyControl
  url: https://progyny.com/privacy-policy
coverage:
  checked: '2026-12-23'
  detail: Progyny's site (sitemap, about, support and health-plan pages) carries no developer, API or integration documentation; /developers and /api return 404, its GitHub org holds only three forked libraries, and the only machine surface is the login-gated Flutter member portal at member.progyny.com.
  evidence:
  - status: 404
    url: https://progyny.com/developers
  - status: 404
    url: https://progyny.com/api
  - status: 404
    url: https://progyny.com/llms.txt
  - status: 200
    url: https://progyny.com/sitemap.xml
  - status: 200
    url: https://member.progyny.com/
  reason: no-developer-program
  state: none
created: '2026-12-23'
description: Progyny, Inc. is a New York-based benefits management company, founded in 2016, that delivers fertility, family-building and women's health benefits (preconception and fertility, pregnancy and postpartum, parent and child well-being, menopause and midlife, leave and benefits navigation) to employers, health plans, consultants, labor and public-sector groups, PEOs and individuals, supported by Progyny Care Advocates and a member portal. It publishes no public API or developer program.
layout: provider
modified: '2026-12-23'
name: Progyny
nav: Providers
network: true
overview: 'Progyny is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Healthcare, Fertility, Women''s Health, and Employee Benefits.


  Progyny''s developer surface includes support, engineering blog, and 12 more developer resources.'
plans:
- name: Progyny Plans Pricing
  plan_count: 0
  slug: progyny-plans-pricing
random_paper: 32
rate_limits:
- limit_count: 0
  name: Progyny Rate Limits
  slug: progyny-rate-limits
score:
  band: emerging
  composite: 12.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.38
      facet: regulatory
      mean: 12.1
      score: 14.6
      weight: 0.15
    base: 12.2
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 12.58
  coverage:
    artifact_dirs: 8
    catalog_earned: 25.0
    catalog_earned_first_party: 0.0
    catalog_gap: 90.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 27.7
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 7.0
    discoverability: 46.4
    operational_transparency: 4.8
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 14.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Progyny Domain Security
  slug: progyny-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: progyny
tags:
- Company
- Healthcare
- Fertility
- Women's Health
- Employee Benefits
- Family Building
website: https://www.progyny.com/
---
