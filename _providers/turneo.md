---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - authentication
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
    auth_clarity: bearer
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
  score: 2.5
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: REST booking API for searching experiences, retrieving options and availability, and assembling and confirming booking orders. Authenticated with an X-API-Key header; versioned in the URI path (/v2).
  name: Turneo v2 API
  slug: turneo-v2-api
artifact_total: 3
common:
- group: company
  title: ''
  type: Website
  url: https://www.turneo.com/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://www.turneo.com/developers
- group: docs
  title: ''
  type: Documentation
  url: https://www.turneo.com/developers/guides
- group: docs
  title: ''
  type: APIReference
  url: https://www.turneo.com/developers
- group: start
  title: ''
  type: GettingStarted
  url: https://www.turneo.com/developers/guides/getting-started
- group: operate
  title: ''
  type: HelpCenter
  url: https://help.turneo.com
- group: company
  title: ''
  type: Blog
  url: https://www.turneo.com/blog
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.turneo.com/partner-terms-conditions
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.turneo.com/privacy-policy
- group: start
  title: ''
  type: Login
  url: https://app.turneo.co
- group: auth
  href: https://artifacts.apis.io/turneo/authentication/turneo-authentication.yml
  title: ''
  type: Authentication
  url: authentication/turneo-authentication.yml
- group: design
  href: https://artifacts.apis.io/turneo/conventions/turneo-conventions.yml
  title: ''
  type: Conventions
  url: conventions/turneo-conventions.yml
- group: design
  href: https://artifacts.apis.io/turneo/components/turneo-components.yml
  title: ''
  type: Components
  url: components/turneo-components.yml
- group: agent
  href: https://artifacts.apis.io/turneo/mcp/turneo-mcp.yml
  title: ''
  type: X-MCPServerCandidate
  url: mcp/turneo-mcp.yml
- group: agent
  href: https://artifacts.apis.io/turneo/llms/turneo-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/turneo-llms.txt
- group: design
  href: https://artifacts.apis.io/turneo/lifecycle/turneo-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/turneo-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/turneo/data-model/turneo-data-model.yml
  title: ''
  type: DataModel
  url: data-model/turneo-data-model.yml
- group: auth
  href: https://artifacts.apis.io/turneo/security/turneo-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/turneo-domain-security.yml
- group: commercial
  href: https://artifacts.apis.io/turneo/terms/turneo-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/turneo-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/turneo/privacy/turneo-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/turneo-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/turneo/eligibility/turneo-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/turneo-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/turneo/ai-preferences/turneo-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/turneo-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/turneo/data-license/turneo-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/turneo-data-license.yml
created: '2026-07-17'
description: Turneo is an operating system for hotel experiences and services, backed by Bessemer Venture Partners. It digitizes the activities, spa & wellness, dining, rentals, transfers, and tickets a hotel offers, makes them bookable across guest touchpoints, and deploys AI agents to automate the operations behind them. Hotels and partners integrate through the Turneo v2 REST API (https://api.turneo.co, API-key authenticated) to search experiences, retrieve options and availability, and assemble and confirm booking orders, and through embeddable Turneo Elements widgets that add browse-and-book surfaces (with Apple Pay) directly to a partner website. It also plugs into existing tools such as Bokun, OPERA Cloud, apaleo, MEWS, and REGIONDO.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/turneo.png
layout: provider
modified: '2026-07-21'
name: Turneo
nav: Providers
network: true
overview: 'Turneo is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Marketplace, Travel, Hospitality, and Hotels.


  Turneo''s developer surface includes documentation, API reference, getting-started guide, engineering blog, authentication, and 18 more developer resources.'
random_paper: 29
score:
  band: emerging
  composite: 25.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.15
      facet: regulatory
      mean: 15.1
      score: 14.1
      weight: 0.15
    base: 26.08
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 25.93
  coverage:
    artifact_dirs: 18
    catalog_earned: 37.0
    catalog_earned_first_party: 0.0
    catalog_gap: 78.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 42.6
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 51.2
    discoverability: 73.2
    operational_transparency: 0.0
  previous_composite: 25.9
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 14.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/turneo/turneo-2026-09-02T164536.png
security:
- kind: authentication
  name: Turneo Authentication
  slug: turneo-authentication
  summary_line: apiKey · 1 scheme
- kind: domain-security
  name: Turneo Domain Security
  slug: turneo-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: turneo
tags:
- Company
- Marketplace
- Travel
- Hospitality
- Hotels
- Experience
- Booking
- Activities
- Tours
website: https://www.turneo.com/
---
