---
access_model:
  confidence: low
  gated: none
  gated_source:
  - onboarding
  label: Self-serve signup
  onboarding: self-serve
  pricing: unknown
  public: false
  source:
  - authentication
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-aware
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
    protected_resource_metadata: verified
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 6.6
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: An API for checking the context of inputs and managing contextChecks and visionAnalyses.
  name: Compass API
  slug: compass-api
artifact_total: 3
common:
- group: auth
  href: https://artifacts.apis.io/blackbirdai/authentication/blackbirdai-authentication.yml
  title: ''
  type: Authentication
  url: authentication/blackbirdai-authentication.yml
- group: design
  href: https://artifacts.apis.io/blackbirdai/conformance/blackbirdai-conformance.yml
  title: ''
  type: Conformance
  url: conformance/blackbirdai-conformance.yml
- group: other
  href: https://artifacts.apis.io/blackbirdai/overlays/blackbirdai-compass-openapi-overlay.yml
  title: ''
  type: Overlay
  url: overlays/blackbirdai-compass-openapi-overlay.yml
- group: agent
  href: https://artifacts.apis.io/blackbirdai/llms/blackbirdai-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/blackbirdai-llms.txt
- group: agent
  href: https://artifacts.apis.io/blackbirdai/well-known/blackbirdai-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/blackbirdai-well-known.yml
- group: other
  href: https://artifacts.apis.io/blackbirdai/hosts/blackbirdai-hosts.yml
  title: ''
  type: Hosts
  url: hosts/blackbirdai-hosts.yml
- group: other
  href: https://artifacts.apis.io/blackbirdai/vendors/blackbirdai-vendors.yml
  title: ''
  type: Vendors
  url: vendors/blackbirdai-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://blackbird.ai/terms-of-service
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://blackbird.ai/privacy-policy
- group: commercial
  title: ''
  type: Pricing
  url: https://blackbird.ai/pricing
- group: company
  title: ''
  type: Newsroom
  url: https://blackbird.ai/news
- group: start
  title: ''
  type: Login
  url: https://app.blackbird.ai/login
- group: other
  title: ''
  type: Leadership
  url: https://blackbird.ai/team
- group: company
  title: ''
  type: Blog
  url: https://blackbird.ai/blog
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.blackbird.ai/quickstart
- group: docs
  title: ''
  type: Documentation
  url: https://docs.blackbird.ai/
- group: auth
  href: https://artifacts.apis.io/blackbirdai/security/blackbirdai-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/blackbirdai-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://blackbird.ai
- group: commercial
  href: https://artifacts.apis.io/blackbirdai/terms/blackbirdai-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/blackbirdai-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/blackbirdai/privacy/blackbirdai-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/blackbirdai-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/blackbirdai/eligibility/blackbirdai-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/blackbirdai-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/blackbirdai/ai-preferences/blackbirdai-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/blackbirdai-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/blackbirdai/data-license/blackbirdai-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/blackbirdai-data-license.yml
coverage:
  detail: the company serves an API surface but requires credentials before any description of it can be read
  evidence:
  - status: 401
    url: https://app.blackbird.ai/api/graphql
  - status: 403
    url: https://api.blackbird.ai/mcp
  - status: 403
    url: https://forgeglobal.com/blackbirdai_stock/
  reason: partner-login
  state: gated
created: '2026-09-29'
description: Blackbird.AI provides a Narrative & Risk Intelligence Platform that aggregates and analyzes public data to deliver actionable insights for enterprises. Their solutions include Constellation Platform, Compass Context, RAV3N Watch, and other tools that help organizations monitor brand risk, supply chain threats, geopolitical events, and financial market manipulations. The platform serves sectors such as finance, healthcare, media, and public sector, offering APIs for real-time data access and integration.
image: https://blackbird.ai/wp-content/uploads/2024/04/social-media-default-image.jpg
layout: provider
modified: '2026-09-29'
name: Blackbird.AI
nav: Providers
network: true
overview: 'Blackbird.AI is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Artificial Intelligence, Risk Intelligence, Data Analytics, and Enterprise.


  Blackbird.AI''s developer surface includes authentication, pricing, engineering blog, getting-started guide, documentation, and 18 more developer resources.'
random_paper: 8
score:
  band: emerging
  composite: 25.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.49
      facet: regulatory
      mean: 15.1
      score: 18.4
      weight: 0.15
    base: 25.42
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 25.92
  coverage:
    artifact_dirs: 17
    catalog_earned: 37.0
    catalog_earned_first_party: 0.0
    catalog_gap: 78.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 51.1
    contract_governance: 4.5
    contract_quality: 0.0
    developer_ergonomics: 34.9
    discoverability: 76.8
    operational_transparency: 0.0
  previous_composite: 25.9
  provenance:
    conformance: derived
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 18.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/blackbirdai/blackbirdai-2026-11-03T121829.png
security:
- kind: authentication
  name: Blackbird.AI Authentication
  slug: blackbirdai-authentication
  summary_line: 2 schemes
- kind: domain-security
  name: Blackbird.AI Domain Security
  slug: blackbirdai-domain-security
  summary_line: TLSv1.3 · DMARC
slug: blackbirdai
tags:
- Company
- Artificial Intelligence
- Risk Intelligence
- Data Analytics
- Enterprise
website: https://blackbird.ai
---
