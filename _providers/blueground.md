---
access_model:
  confidence: low
  label: Requires approval
  onboarding: approval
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
    well_known_catalog: true
  schema_version: '0.2'
  score: 2.8
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 1
common:
- group: auth
  href: https://artifacts.apis.io/blueground/security/blueground-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/blueground-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.theblueground.com/
- group: company
  title: ''
  type: Blog
  url: https://www.theblueground.com/blog
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/bluegroundltd
- group: operate
  title: ''
  type: Support
  url: https://www.theblueground.com/contact
- group: start
  title: ''
  type: SignUp
  url: https://www.theblueground.com/signup
- group: start
  title: ''
  type: Login
  url: https://www.theblueground.com/login
- group: commercial
  title: ''
  type: Pricing
  url: https://www.theblueground.com/apartments-pricing
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.theblueground.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.theblueground.com/privacy
- group: company
  title: ''
  type: About
  url: https://www.theblueground.com/about
- group: company
  title: ''
  type: Press
  url: https://www.theblueground.com/press
- group: company
  title: ''
  type: Careers
  url: https://www.theblueground.com/careers
- group: company
  title: ''
  type: Partners
  url: https://partner-network.theblueground.com/
- group: agent
  href: https://artifacts.apis.io/blueground/llms/blueground-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/blueground-llms.txt
- group: build
  href: https://artifacts.apis.io/blueground/packages/blueground-packages.yml
  title: ''
  type: Packages
  url: packages/blueground-packages.yml
- group: build
  href: https://artifacts.apis.io/blueground/integrations/_index.yml
  title: ''
  type: Integrations
  url: integrations/_index.yml
- group: commercial
  href: https://artifacts.apis.io/blueground/terms/blueground-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/blueground-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/blueground/privacy/blueground-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/blueground-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/blueground/eligibility/blueground-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/blueground-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/blueground/ai-preferences/blueground-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/blueground-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/blueground/data-license/blueground-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/blueground-data-license.yml
created: '2026-07-31'
description: 'Blueground is a global proptech company that leases, furnishes and operates move-in-ready apartments for stays of a month or longer, running thousands of units across cities in North America, Europe, the Middle East, Asia and Latin America. It operates an end-to-end technology stack: a consumer booking site and iOS/Android guest apps, an internal property, pricing and operations platform, and the Blueground Partner Network — an invite-only marketplace where third-party furnished-rental operators list supply and connect inventory through PMS and channel-manager integrations (Avantio, NextPax, Rentals United, Hostify, Hostfully, SiteMinder, Cloudbeds, Airbnb). Blueground publishes no public developer portal, API documentation or machine-readable contract: partner connectivity is brokered through channel-manager partners rather than a self-serve API. Its engineering organization does maintain a real open-source footprint on GitHub (bluegroundltd), with libraries released to Maven
  Central and npm, and the main website publishes an llms.txt.'
image: https://cdn.theblueground.com/website/static/img/logo-wordmark-blue-main.22765a5ac859b1b91802.svg
layout: provider
modified: '2026-07-31'
name: Blueground
nav: Providers
network: true
overview: 'Blueground is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Real Estate, PropTech, Travel, and Hospitality.


  Blueground''s developer surface includes engineering blog, support, signup flow, pricing, and 18 more developer resources.'
random_paper: 39
score:
  band: emerging
  composite: 17.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.48
      facet: regulatory
      mean: 15.1
      score: 11.9
      weight: 0.15
    base: 17.95
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 17.47
  coverage:
    artifact_dirs: 14
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 51.1
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 7.0
    discoverability: 57.1
    operational_transparency: 4.8
  previous_composite: 17.5
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 11.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/blueground/blueground-2026-08-07T162647.png
security:
- kind: domain-security
  name: Blueground Domain Security
  slug: blueground-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
slug: blueground
tags:
- Company
- Real Estate
- PropTech
- Travel
- Hospitality
- Furnished Rentals
- Property Management
- Corporate Housing
- Marketplace
website: https://www.theblueground.com/
---
