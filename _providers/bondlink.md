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
  href: https://artifacts.apis.io/bondlink/hosts/bondlink-hosts.yml
  title: ''
  type: Hosts
  url: hosts/bondlink-hosts.yml
- group: company
  title: ''
  type: Newsroom
  url: https://www.bondlink.com/resources/news
- group: start
  title: ''
  type: Login
  url: https://www.bondlink.com/login
- group: auth
  href: https://artifacts.apis.io/bondlink/security/bondlink-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/bondlink-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.bondlink.com/
- group: docs
  title: ''
  type: Documentation
  url: https://www.bondlink.com/platform
- group: start
  title: ''
  type: GettingStarted
  url: https://www.bondlink.com/platform
- group: operate
  title: ''
  type: Support
  url: https://www.bondlink.com/about-us/contact
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.bondlink.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.bondlink.com/privacy
- group: commercial
  href: https://artifacts.apis.io/bondlink/terms/bondlink-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/bondlink-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/bondlink/privacy/bondlink-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/bondlink-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/bondlink/eligibility/bondlink-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/bondlink-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/bondlink/ai-preferences/bondlink-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/bondlink-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/bondlink/data-license/bondlink-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/bondlink-data-license.yml
created: '2026-10-22'
description: BondLink provides a trusted software platform for municipal bond issuers, offering tools for bond sale marketing, investor relations, debt management, and analytics. The service includes modern deal pages, printing, distribution, and dedicated support, helping finance teams bring every bond sale to market with confidence.
image: https://www.bondlink.com/assets/img/logos/bondlink-social-share.png
layout: provider
modified: '2026-10-22'
name: BondLink
nav: Providers
network: true
overview: 'BondLink is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Finance, Software, Municipal Bonds, and Platform.


  BondLink''s developer surface includes documentation, getting-started guide, support, and 12 more developer resources.'
random_paper: 9
score:
  band: emerging
  composite: 18.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.21
      facet: regulatory
      mean: 13.3
      score: 11.9
      weight: 0.15
    base: 18.64
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 18.43
  coverage:
    artifact_dirs: 14
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 42.6
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 25.6
    discoverability: 50.0
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 18.4
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: tags
    regime: Government & Public Sector
    regime_id: government
    score: 11.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/bondlink/bondlink-2026-11-03T122205.png
security:
- kind: domain-security
  name: BondLink Domain Security
  slug: bondlink-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: bondlink
tags:
- Company
- Finance
- Software
- Municipal Bonds
- Platform
website: https://www.bondlink.com/
---
