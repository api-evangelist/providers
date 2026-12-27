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
  score: 3.1
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Archipelago's customer-facing API is a GraphQL API that lets customers access and use their property and SOV data in custom applications. Access is credential-based; Archipelago provisions credentials
  name: Archipelago GraphQL API
  slug: archipelago-graphql-api
artifact_total: 3
common:
- group: company
  title: ''
  type: BlogRSS
  url: https://www.onarchipelago.com/blog/rss.xml
- group: company
  title: ''
  type: Website
  url: https://www.onarchipelago.com
- group: start
  title: ''
  type: DeveloperPortal
  url: https://docs.onarchipelago.com/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.onarchipelago.com/
- group: docs
  title: ''
  type: APIReference
  url: https://docs.onarchipelago.com/api
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.onarchipelago.com/get-started-with-archipelago
- group: company
  title: ''
  type: Blog
  url: https://www.onarchipelago.com/blog
- group: operate
  title: ''
  type: Support
  url: https://www.onarchipelago.com/contact-us
- group: start
  title: ''
  type: SignUp
  url: https://platform.onarchipelago.com
- group: start
  title: ''
  type: Login
  url: https://platform.onarchipelago.com
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.onarchipelago.com/user-terms-of-service
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.onarchipelago.com/customers/privacy-policy
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/onarchipelago
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/onarchipelago
- group: company
  title: ''
  type: Twitter
  url: https://twitter.com/OnArchipelago
- group: auth
  title: ''
  type: Security
  url: https://www.onarchipelago.com/security
- group: auth
  title: ''
  type: Compliance
  url: https://www.onarchipelago.com/security
- group: agent
  href: https://artifacts.apis.io/archipelago/llms/archipelago-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/archipelago-llms.txt
- group: auth
  href: https://artifacts.apis.io/archipelago/authentication/archipelago-authentication.yml
  title: ''
  type: Authentication
  url: authentication/archipelago-authentication.yml
- group: design
  href: https://artifacts.apis.io/archipelago/conformance/archipelago-conformance.yml
  title: ''
  type: Conformance
  url: conformance/archipelago-conformance.yml
- group: auth
  href: https://artifacts.apis.io/archipelago/security/archipelago-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/archipelago-domain-security.yml
- group: commercial
  href: https://artifacts.apis.io/archipelago/terms/archipelago-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/archipelago-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/archipelago/privacy/archipelago-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/archipelago-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/archipelago/compliance/archipelago-compliance.yml
  title: ''
  type: Attestations
  url: compliance/archipelago-compliance.yml
- group: other
  href: https://artifacts.apis.io/archipelago/eligibility/archipelago-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/archipelago-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/archipelago/ai-preferences/archipelago-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/archipelago-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/archipelago/data-license/archipelago-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/archipelago-data-license.yml
created: '2026-07-17'
description: Archipelago is a San Francisco-based insurtech company, founded in 2018, that operates an AI-powered platform and agent for property and casualty (P&C) insurance risk data. Its software helps commercial property owners, brokers, and insurance underwriters ingest, remediate, enrich, and centralize Statement of Values (SOV) data and property documents, making risk information model-ready for submission to insurance markets. Archipelago exposes a customer-facing GraphQL API so customers can use their property data in custom applications, and the platform holds a SOC 2 Type 2 attestation. The company is backed by Canaan Partners, Scale Venture Partners, Ignition Partners, Prologis Ventures, Stone Point Capital, and Zigg Capital.
image: https://platform.onarchipelago.com/android-chrome-256x256.png
layout: provider
modified: '2026-10-06'
name: Archipelago
nav: Providers
network: true
overview: 'Archipelago is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Insurance, Insurtech, Property Risk, and Underwriting.


  Archipelago''s developer surface includes documentation, API reference, getting-started guide, engineering blog, support, signup flow, authentication, and 20 more developer resources.'
random_paper: 31
score:
  band: thin
  composite: 32.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.56
      facet: regulatory
      mean: 16.6
      score: 27.0
      weight: 0.15
    base: 31.04
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 32.6
  coverage:
    artifact_dirs: 15
    catalog_earned: 37.0
    catalog_earned_first_party: 0.0
    catalog_gap: 78.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 42.6
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 55.8
    discoverability: 73.2
    operational_transparency: 14.3
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-states
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - north-america
  previous_composite: 32.6
  provenance:
    conformance: first-party
  regulatory:
    applies: true
    matched_via: tags
    regime: Insurance
    regime_id: insurance
    score: 27.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/archipelago/archipelago-2026-07-25T201034.png
security:
- kind: authentication
  name: Archipelago Authentication
  slug: archipelago-authentication
  summary_line: credential · 1 scheme
- kind: domain-security
  name: Archipelago Domain Security
  slug: archipelago-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: archipelago
tags:
- Company
- Insurance
- Insurtech
- Property Risk
- Underwriting
- Risk Management
- Commercial Property
- GraphQL
- Data
- AI Agents
website: https://www.onarchipelago.com
---
