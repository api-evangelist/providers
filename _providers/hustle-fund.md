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
    consent_identity: signal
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
  score: 1.7
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 1
common:
- group: auth
  href: https://artifacts.apis.io/hustle-fund/security/hustle-fund-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/hustle-fund-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.hustlefund.vc
- group: other
  title: ''
  type: Team
  url: https://hustlefund.vc/team
- group: other
  title: ''
  type: Portfolio
  url: https://hustlefund.vc/founders
- group: company
  title: ''
  type: Blog
  url: https://hustlefund.vc/small-bets
- group: company
  title: ''
  type: Newsletter
  url: https://hustlefund.vc/newsletters
- group: commercial
  title: ''
  type: TermsOfService
  url: https://hustlefund.vc/disclaimers
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://hustlefund.vc/privacy
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/hustle-fund/
- group: company
  title: ''
  type: Twitter
  url: https://twitter.com/hustlefundvc
- group: learn
  title: ''
  type: YouTube
  url: https://www.youtube.com/hustlefund
- group: commercial
  href: https://artifacts.apis.io/hustle-fund/terms/hustle-fund-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/hustle-fund-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/hustle-fund/privacy/hustle-fund-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/hustle-fund-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/hustle-fund/eligibility/hustle-fund-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/hustle-fund-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/hustle-fund/data-license/hustle-fund-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/hustle-fund-data-license.yml
created: '2026-07-17'
description: 'Hustle Fund is a pre-seed and seed-stage venture capital firm that invests in "hilariously early" software and technology startups, backing founders often within one or two meetings. Beyond writing early checks through its funds and angel investor network, Hustle Fund publishes tactical, BS-free educational content and newsletters for founders (The Founder Playbook) and investors (Small Bets), and runs programs that help operators learn to angel invest. It was surfaced in the API Evangelist network as a portfolio company of foundry-group. Sector: venture-capital.'
image: https://cdn.prod.website-files.com/6331a9a50eb8aa687c52dd23/6331a9a50eb8aaf6a952dde1_open%20graph_home.webp
layout: provider
modified: '2026-07-19'
name: Hustle Fund
nav: Providers
network: true
overview: 'Hustle Fund is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Venture Capital, Pre-Seed, Seed, and Startups.


  Hustle Fund''s developer surface includes engineering blog, YouTube channel, and 13 more developer resources.'
random_paper: 15
score:
  band: minimal
  composite: 10.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.99
      facet: regulatory
      mean: 15.1
      score: 8.5
      weight: 0.15
    base: 11.24
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 10.25
  coverage:
    artifact_dirs: 8
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 29.8
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 2.3
    discoverability: 48.2
    operational_transparency: 0.0
  previous_composite: 10.3
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 8.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/hustle-fund/hustle-fund-2026-07-25T221746.png
security:
- kind: domain-security
  name: Hustle Fund Domain Security
  slug: hustle-fund-domain-security
  summary_line: TLSv1.3 · DMARC
slug: hustle-fund
tags:
- Company
- Venture Capital
- Pre-Seed
- Seed
- Startups
- Angel Investing
- Investor
- Fund
website: https://www.hustlefund.vc
---
