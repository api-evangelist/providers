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
- group: agent
  href: https://artifacts.apis.io/givewithlegacy-com/llms/givewithlegacy-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/givewithlegacy-com-llms.txt
- group: other
  href: https://artifacts.apis.io/givewithlegacy-com/hosts/givewithlegacy-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/givewithlegacy-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/givewithlegacy-com/vendors/givewithlegacy-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/givewithlegacy-com-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.givewithlegacy.com/legal/terms-and-conditions/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.givewithlegacy.com/legal/privacy-policy
- group: company
  title: ''
  type: Newsroom
  url: https://www.givewithlegacy.com/app/home/news/
- group: auth
  href: https://artifacts.apis.io/givewithlegacy-com/security/givewithlegacy-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/givewithlegacy-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://givewithlegacy.com/
- group: docs
  title: ''
  type: Documentation
  url: https://www.givewithlegacy.com/
- group: company
  title: ''
  type: Blog
  url: https://www.givewithlegacy.com/blog/
- group: operate
  title: ''
  type: Support
  url: https://www.givewithlegacy.com/support/
- group: start
  title: ''
  type: GettingStarted
  url: https://www.givewithlegacy.com/get-legacy/
created: '2026-11-10'
description: Give With Legacy is a UK‑based charity donation app that lets users set a monthly direct debit to support thousands of verified charities. The platform offers a single bill for multiple causes, impact tracking, tax‑friendly features and a transparent, privacy‑first experience. It aims to simplify charitable giving for creators and donors alike, providing tools for discovery, flexible giving and detailed reporting.
image: https://www.givewithlegacy.com/_astro/social_og.BUH_fNwY.png
layout: provider
modified: '2026-11-10'
name: Give With Legacy
nav: Providers
network: true
overview: 'Give With Legacy is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Charity, Donation App, Non-Profit, Gift Aid, and Impact Tracking.


  Give With Legacy''s developer surface includes documentation, engineering blog, support, getting-started guide, and 8 more developer resources.'
random_paper: 24
score:
  band: emerging
  composite: 13.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.99
      facet: regulatory
      mean: 15.1
      score: 8.5
      weight: 0.15
    base: 14.69
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 13.7
  coverage:
    artifact_dirs: 10
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 17.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 27.9
    discoverability: 57.1
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-kingdom
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 13.7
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
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/givewithlegacy-com/givewithlegacy-com-2026-12-08T212425.png
security:
- kind: domain-security
  name: Give With Legacy Domain Security
  slug: givewithlegacy-com-domain-security
  summary_line: TLSv1.3 · DMARC
slug: givewithlegacy-com
tags:
- Charity
- Donation App
- Non-Profit
- Gift Aid
- Impact Tracking
- Direct Debit
- UK Charities
website: https://givewithlegacy.com/
---
