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
api_count: 0
artifact_total: 2
common:
- group: company
  title: ''
  type: Website
  url: https://rakam.io
- group: start
  title: ''
  type: DeveloperPortal
  url: https://docs.rakam.io
- group: docs
  title: ''
  type: Documentation
  url: https://docs.rakam.io/docs
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.rakam.io/docs/introduction
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/rakam-io
- group: company
  title: ''
  type: Blog
  url: https://rakam.io/blog
- group: commercial
  title: ''
  type: Pricing
  url: https://rakam.io/pricing
- group: start
  title: ''
  type: SignUp
  url: https://rakam.io/demo
- group: start
  title: ''
  type: Login
  url: https://app.rakam.io/login
- group: operate
  title: ''
  type: Support
  url: https://rakam.io/contact-us
- group: commercial
  title: ''
  type: TermsOfService
  url: https://rakam.io/policy
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://rakam.io/policy
- group: agent
  href: https://artifacts.apis.io/rakam/llms/rakam-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/rakam-llms.txt
- group: build
  href: https://artifacts.apis.io/rakam/packages/rakam-packages.yml
  title: ''
  type: Packages
  url: packages/rakam-packages.yml
- group: build
  href: https://artifacts.apis.io/rakam/packages/rakam-packages.yml
  title: ''
  type: SDKs
  url: packages/rakam-packages.yml
- group: auth
  href: https://artifacts.apis.io/rakam/authentication/rakam-authentication.yml
  title: ''
  type: Authentication
  url: authentication/rakam-authentication.yml
- group: design
  href: https://artifacts.apis.io/rakam/components/rakam-components.yml
  title: ''
  type: Components
  url: components/rakam-components.yml
- group: agent
  href: https://artifacts.apis.io/rakam/well-known/rakam-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/rakam-well-known.yml
- group: auth
  href: https://artifacts.apis.io/rakam/security/rakam-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/rakam-domain-security.yml
- group: commercial
  href: https://artifacts.apis.io/rakam/terms/rakam-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/rakam-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/rakam/privacy/rakam-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/rakam-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/rakam/eligibility/rakam-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/rakam-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/rakam/ai-preferences/rakam-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/rakam-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/rakam/data-license/rakam-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/rakam-data-license.yml
created: '2026-07-17'
description: Rakam is a warehouse-native product analytics platform that lets business and data teams build analytics interfaces without coding, operating directly on the data warehouse (Snowflake, BigQuery, Redshift, Postgres, ClickHouse) without moving or duplicating data. It models data as code via dbt-style recipes and a semantic layer, and offers segmentation, funnel, retention, flow, and SQL reporting plus embeddable dashboards. Rakam originated as an open-source event-collection API (the AGPL rakam-api Java server with Android, iOS, and JavaScript tracker SDKs) and now ships the no-code Rakam Data Platform; the company is joining LiveRamp. Surfaced as a portfolio company of 500 Global and enriched into the API Evangelist network.
image: https://rakam.io/favicon.ico
layout: provider
modified: '2026-07-20'
name: rakam
nav: Providers
network: true
overview: 'rakam is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Analytics, Product Analytics, Data Warehouse, and Business Intelligence.


  rakam''s developer surface includes documentation, getting-started guide, engineering blog, pricing, signup flow, support, authentication, and 17 more developer resources.'
random_paper: 4
score:
  band: thin
  composite: 26.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.18
      facet: regulatory
      mean: 15.1
      score: 16.3
      weight: 0.15
    base: 26.62
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 26.8
  coverage:
    artifact_dirs: 16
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
    developer_ergonomics: 51.2
    discoverability: 55.4
    operational_transparency: 4.8
  previous_composite: 26.8
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 16.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/rakam/rakam-2026-09-02T152829.png
security:
- kind: authentication
  name: rakam Authentication
  slug: rakam-authentication
  summary_line: saml/oauth2/apiKey · 3 schemes
- kind: domain-security
  name: rakam Domain Security
  slug: rakam-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: rakam
tags:
- Company
- Analytics
- Product Analytics
- Data Warehouse
- Business Intelligence
- Event Tracking
- dbt
- Embedded Analytics
- Semantic Layer
- Open Source
website: https://rakam.io
---
