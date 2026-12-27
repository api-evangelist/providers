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
  title: Software
  type: ParentCompany
  url: https://apis.io/providers/software/
- group: auth
  href: https://artifacts.apis.io/commitchange/security/commitchange-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/commitchange-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://commitchange.com
- group: start
  title: ''
  type: DeveloperPortal
  url: https://commitchange.com/developers
- group: commercial
  title: ''
  type: Pricing
  url: https://commitchange.com/pricing
- group: company
  title: ''
  type: Blog
  url: https://commitchange.com/blog
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://commitchange.com/privacy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://commitchange.com/privacy
- group: start
  title: ''
  type: SignUp
  url: https://us.commitchange.com/onboard
- group: start
  title: ''
  type: Login
  url: https://us.commitchange.com/users/sign_in
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/houdiniproject
- group: agent
  href: https://artifacts.apis.io/commitchange/llms/commitchange-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/commitchange-llms.txt
- group: commercial
  href: https://artifacts.apis.io/commitchange/terms/commitchange-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/commitchange-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/commitchange/privacy/commitchange-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/commitchange-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/commitchange/eligibility/commitchange-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/commitchange-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/commitchange/data-license/commitchange-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/commitchange-data-license.yml
created: '2026-07-17'
description: CommitChange is an all-in-one nonprofit fundraising platform providing online donation processing, recurring giving, embeddable donation widgets, crowdfunding and peer-to-peer fundraising campaigns, professional event pages with ticketing, donor management, and a real-time analytics dashboard. Founded in 2012 and acquired by Software for Good (Minneapolis, MN) in 2022, the platform charges no monthly fees or long-term contracts, taking 5% + $0.30 per transaction with payments processed securely via Stripe. CommitChange is built on the open-source Houdini Project (AGPL) and has helped 1,000+ nonprofits raise $82M+ across 4,700+ campaigns and 2,900+ events.
image: https://commitchange.com/favicon.ico
layout: provider
modified: '2026-07-18'
name: CommitChange
nav: Providers
network: true
overview: 'CommitChange is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Non-Profit, Fundraising, Donations, and Payments.


  CommitChange''s developer surface includes pricing, engineering blog, signup flow, and 13 more developer resources.'
random_paper: 23
score:
  band: emerging
  composite: 17.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.31
      facet: regulatory
      mean: 19.5
      score: 10.8
      weight: 0.15
    base: 18.26
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 16.96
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
    developer_ergonomics: 11.6
    discoverability: 55.4
    operational_transparency: 4.8
  previous_composite: 17.0
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Payments
    regime_id: payments
    score: 10.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/commitchange/commitchange-2026-07-25T210130.png
security:
- kind: domain-security
  name: CommitChange Domain Security
  slug: commitchange-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
slug: commitchange
tags:
- Company
- Non-Profit
- Fundraising
- Donations
- Payments
- Event
- Ticketing
- Donor Management
- Crowdfunding
- Open Source
website: https://commitchange.com
---
