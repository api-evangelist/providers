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
artifact_total: 1
common:
- group: other
  href: https://artifacts.apis.io/tessitura/hosts/tessitura-hosts.yml
  title: ''
  type: Hosts
  url: hosts/tessitura-hosts.yml
- group: other
  href: https://artifacts.apis.io/tessitura/vendors/tessitura-vendors.yml
  title: ''
  type: Vendors
  url: vendors/tessitura-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.tessitura.com/About/Terms-of-Use
- group: auth
  title: ''
  type: Security
  url: https://www.tessitura.com/support/security
- group: commercial
  title: ''
  type: Pricing
  url: https://www.tessitura.com/items/support/alerts/2024/pricing-rules-fix
- group: start
  title: ''
  type: Login
  url: https://www.tessitura.com/login
- group: other
  title: ''
  type: Leadership
  url: https://www.tessitura.com/about/team
- group: start
  title: ''
  type: DeveloperPortal
  url: https://www.tessitura.com/support/start/developers
- group: operate
  title: ''
  type: ChangeLog
  url: https://www.tessitura.com/files/misc/links/release-notes
- group: auth
  href: https://artifacts.apis.io/tessitura/security/tessitura-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/tessitura-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://tessitura.com/
- group: docs
  title: ''
  type: Documentation
  url: https://www.tessitura.com/about
- group: operate
  title: ''
  type: Support
  url: https://www.tessitura.com/support
- group: company
  title: ''
  type: Blog
  url: https://www.tessitura.com/about/news
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.tessitura.com/about/privacy
- group: commercial
  href: https://artifacts.apis.io/tessitura/terms/tessitura-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/tessitura-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/tessitura/privacy/tessitura-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/tessitura-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/tessitura/eligibility/tessitura-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/tessitura-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/tessitura/data-license/tessitura-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/tessitura-data-license.yml
coverage:
  checked: '2026-10-27'
  detail: The Tessitura website provides no machine‑readable API specification despite having a corporate site.
  evidence:
  - status: 200
    url: https://www.tessitura.com/
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-10-27'
description: Tessitura provides a unified platform for arts and cultural organizations, delivering integrated CRM, ticketing, admissions, fundraising, memberships, marketing, education, and e‑commerce solutions. Their cloud‑based system helps nonprofits manage audiences, revenue, and engagement across multiple channels, supporting venues, museums, festivals, orchestras, and other cultural institutions worldwide.
image: https://edge.sitecorecloud.io/tessituraneab9a-tessiturane5642-staging-5396/media/Images/Logos/Tessitura-Logo.png?h=696&iar=0&w=1700
layout: provider
modified: '2026-10-27'
name: Tessitura
nav: Providers
network: true
overview: 'Tessitura is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Arts, Culture, Non-Profit, and CRM.


  Tessitura''s developer surface includes pricing, changelog, documentation, support, engineering blog, and 14 more developer resources.'
random_paper: 36
score:
  band: emerging
  composite: 23.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.01
      facet: regulatory
      mean: 15.1
      score: 15.2
      weight: 0.15
    base: 22.99
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 23.01
  coverage:
    artifact_dirs: 11
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 48.9
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 25.6
    discoverability: 50.0
    operational_transparency: 23.8
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 23.0
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 15.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/tessitura/tessitura-2026-11-03T144503.png
security:
- kind: domain-security
  name: Tessitura Domain Security
  slug: tessitura-domain-security
  summary_line: TLSv1.3 · HSTS
slug: tessitura
tags:
- Company
- Arts
- Culture
- Non-Profit
- CRM
- Ticketing
website: https://tessitura.com/
---
