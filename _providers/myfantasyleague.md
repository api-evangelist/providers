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
  href: https://artifacts.apis.io/myfantasyleague/hosts/myfantasyleague-hosts.yml
  title: ''
  type: Hosts
  url: hosts/myfantasyleague-hosts.yml
- group: build
  href: https://artifacts.apis.io/myfantasyleague/packages/myfantasyleague-packages.yml
  title: ''
  type: SDKs
  url: packages/myfantasyleague-packages.yml
- group: build
  href: https://artifacts.apis.io/myfantasyleague/packages/myfantasyleague-packages.yml
  title: ''
  type: Packages
  url: packages/myfantasyleague-packages.yml
- group: auth
  href: https://artifacts.apis.io/myfantasyleague/security/myfantasyleague-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/myfantasyleague-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://home.myfantasyleague.com/
- group: start
  title: ''
  type: GettingStarted
  url: https://home.myfantasyleague.com/get-started.html
- group: operate
  title: ''
  type: Support
  url: https://home.myfantasyleague.com/contact.html
- group: company
  title: ''
  type: Blog
  url: https://home.myfantasyleague.com/blog.html
- group: commercial
  title: ''
  type: Pricing
  url: https://home.myfantasyleague.com/pricing.html
- group: commercial
  title: ''
  type: TermsOfService
  url: https://home.myfantasyleague.com/terms.html
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://home.myfantasyleague.com/privacy.html
- group: commercial
  href: https://artifacts.apis.io/myfantasyleague/terms/myfantasyleague-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/myfantasyleague-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/myfantasyleague/privacy/myfantasyleague-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/myfantasyleague-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/myfantasyleague/eligibility/myfantasyleague-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/myfantasyleague-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/myfantasyleague/ai-preferences/myfantasyleague-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/myfantasyleague-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/myfantasyleague/data-license/myfantasyleague-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/myfantasyleague-data-license.yml
coverage:
  checked: '2026-10-28'
  detail: The provider's documentation is static HTML with no OpenAPI, AsyncAPI, GraphQL, or other machine‑readable contract.
  evidence:
  - status: 200
    url: https://home.myfantasyleague.com/
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-10-28'
description: MyFantasyLeague provides a comprehensive fantasy football platform allowing users to create, manage, and customize leagues with various scoring formats, including standard, H2H, dynasty, and keeper options. The service offers features such as free NFL playoff leagues, mock drafts, contests, and integration with ADP. It serves fantasy enthusiasts seeking robust league management tools and a rich set of customization options for the 2026 season and beyond.
layout: provider
modified: '2026-10-28'
name: MyFantasyLeague API
nav: Providers
network: true
overview: 'MyFantasyLeague API is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Fantasy Sports, Football, League-Management, Custom Scoring, and Community.


  MyFantasyLeague API''s developer surface includes getting-started guide, support, engineering blog, pricing, and 12 more developer resources.'
random_paper: 15
score:
  band: emerging
  composite: 13.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.83
      facet: regulatory
      mean: 15.1
      score: 9.6
      weight: 0.15
    base: 14.56
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 13.74
  coverage:
    artifact_dirs: 16
    catalog_earned: 25.0
    catalog_earned_first_party: 0.0
    catalog_gap: 90.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 31.9
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 18.6
    discoverability: 44.6
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 13.7
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 9.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/myfantasyleague/myfantasyleague-2026-11-03T135935.png
security:
- kind: domain-security
  name: MyFantasyLeague API Domain Security
  slug: myfantasyleague-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: myfantasyleague
tags:
- Fantasy Sports
- Football
- League-Management
- Custom Scoring
- Community
website: https://home.myfantasyleague.com/
---
