---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - plans
  - authentication
  - scopes
  - rate-limits
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-ready
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: false
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: documented
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: false
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 36.7
  scored_at: '2026-12-26'
api_count: 1
apis:
- baseURL: https://connect.wealthx.com/rest/v1
  baseurl_source: declared
  description: Retrieve individual and company wealth-intelligence dossiers.
  name: Wealth-X Dossiers API
  phrasing_intents:
  - id: getDossier
    intent: Get one Wealth-X dossier
    question: Can I fetch a single person or company dossier by its ID?
  - id: getAllDossiers
    intent: Bulk-download dossiers
    question: How do I download every dossier in a net-worth range?
  phrasing_ops: 2
  slug: wealth-x-dossiers-api
- baseURL: https://connect.wealthx.com/rest/v1
  baseurl_source: declared
  description: Reference / lookup data used to build searches.
  name: Wealth-X Reference API
  phrasing_intents:
  - id: getLastDossierId
    intent: Get the highest dossier ID for sync
    question: What is the most recent dossier ID for a given dossier type?
  - id: listCountries
    intent: List countries for search
    question: Which countries can I search on?
  - id: listStates
    intent: List states within a country
    question: What states or regions exist in a given country?
  - id: listIndustryTypes
    intent: List industry types for search
    question: What industry types can I search on?
  - id: listPositions
    intent: List career positions for search
    question: Which career titles can I search on?
  phrasing_ops: 5
  slug: wealth-x-reference-api
- baseURL: https://connect.wealthx.com/rest/v1
  baseurl_source: declared
  description: Advanced search across the Wealth-X database.
  name: Wealth-X Search API
  phrasing_intents:
  - id: searchDossiersAdvanced
    intent: Search ultra-high-net-worth dossiers
    question: How do I find ultra-high-net-worth individuals with a given net worth and industry?
  phrasing_ops: 1
  slug: wealth-x-search-api
- description: 'GraphQL search and enrichment across Altrata person and organization profiles, including the wealth dataset that Wealth-X contributes — net worth, wealth tier, wealth assets, charitable and political '
  name: Altrata Profile API
  slug: altrata-profile-api
- description: 'GraphQL API returning ranked relationship paths from the authenticated user to a target person or organization (1st and 2nd degree), plus the full first-degree network of any person. The successor to '
  name: Altrata Relationship API
  slug: altrata-relationship-api
- description: GraphQL API for leadership and organizational events — primarily executive role announcements — queried by person or organization altrataId and sorted by effective date, newest first. A polled query A
  name: Altrata Events API
  slug: altrata-events-api
- description: 'Asynchronous bulk matching of a customer dataset against the Altrata dataset. Submit a personsMatch or organizations mutation, receive a requestId, poll until matched, then page the results as unique '
  name: Altrata Matching API
  slug: altrata-matching-api
artifact_total: 19
collections:
- collection_type: open
  name: Wealth-X Connect Dossiers API
  slug: open-wealth-x-dossiers-api
- collection_type: open
  name: Wealth-X Connect Dossiers Reference API
  slug: open-wealth-x-reference-api
- collection_type: open
  name: Wealth-X Connect Dossiers Search API
  slug: open-wealth-x-search-api
common:
- group: commercial
  title: ''
  type: Pricing
  url: https://docs.altrata.com/data-packages-and-subscription-entitlements
- group: company
  title: ''
  type: Website
  url: https://www.wealthx.com/
- group: other
  href: https://artifacts.apis.io/wealth-x/overlays/wealth-x-connect-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/wealth-x-connect-overlay.yaml
- group: start
  title: ''
  type: DeveloperPortal
  url: https://developers.wealthx.com/api/main.html
- group: docs
  title: ''
  type: Documentation
  url: https://developers.wealthx.com/docs/api/index.html
- group: docs
  title: ''
  type: APIReference
  url: https://developers.wealthx.com/docs/api/index.html
- group: start
  title: ''
  type: Portal
  url: https://wealthx.com/products/api
- group: operate
  title: ''
  type: Support
  url: https://wealthx.com/contact-us
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://wealthx.com/privacy-policy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://wealthx.com/terms-of-use
- group: build
  title: ''
  type: Postman
  url: https://developers.wealthx.com/api/Wealth-X%20API%20Samples.postman_collection.json
- group: auth
  href: https://artifacts.apis.io/wealth-x/security/wealth-x-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/wealth-x-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/wealth-x/authentication/wealth-x-authentication.yml
  title: ''
  type: Authentication
  url: authentication/wealth-x-authentication.yml
- group: design
  href: https://artifacts.apis.io/wealth-x/conventions/wealth-x-conventions.yml
  title: ''
  type: Conventions
  url: conventions/wealth-x-conventions.yml
- group: design
  href: https://artifacts.apis.io/wealth-x/errors/wealth-x-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/wealth-x-problem-types.yml
- group: design
  href: https://artifacts.apis.io/wealth-x/data-model/wealth-x-data-model.yml
  title: ''
  type: DataModel
  url: data-model/wealth-x-data-model.yml
- group: design
  href: https://artifacts.apis.io/wealth-x/lifecycle/wealth-x-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/wealth-x-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/wealth-x/conformance/wealth-x-conformance.yml
  title: ''
  type: Conformance
  url: conformance/wealth-x-conformance.yml
- group: agent
  href: https://artifacts.apis.io/wealth-x/mcp/wealth-x-mcp.yml
  title: ''
  type: X-MCPServerCandidate
  url: mcp/wealth-x-mcp.yml
- group: agent
  href: https://artifacts.apis.io/wealth-x/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: agent
  href: https://artifacts.apis.io/wealth-x/llms/wealth-x-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/wealth-x-llms.txt
- group: build
  href: https://artifacts.apis.io/wealth-x/packages/wealth-x-packages.yml
  title: ''
  type: Packages
  url: packages/wealth-x-packages.yml
- group: commercial
  href: https://artifacts.apis.io/wealth-x/plans/wealth-x-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/wealth-x-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/wealth-x/rate-limits/wealth-x-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/wealth-x-rate-limits.yml
- group: operate
  href: https://artifacts.apis.io/wealth-x/changelog/wealth-x-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/wealth-x-changelog.yml
- group: auth
  href: https://artifacts.apis.io/wealth-x/scopes/wealth-x-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/wealth-x-scopes.yml
- group: auth
  href: https://artifacts.apis.io/wealth-x/security/wealth-x-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/wealth-x-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/wealth-x/security/wealth-x-trust-center.yml
  title: ''
  type: Compliance
  url: security/wealth-x-trust-center.yml
- group: agent
  href: https://artifacts.apis.io/wealth-x/well-known/wealth-x-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/wealth-x-well-known.yml
- group: operate
  href: https://artifacts.apis.io/wealth-x/lifecycle/wealth-x-lifecycle.yml
  title: ''
  type: Deprecation
  url: lifecycle/wealth-x-lifecycle.yml
- group: agent
  href: https://artifacts.apis.io/wealth-x/llms/wealth-x-llms-published.txt
  title: ''
  type: LLMsTxt
  url: llms/wealth-x-llms-published.txt
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.altrata.com/service-user-credentials
- group: start
  title: ''
  type: Login
  url: https://app.altrata.com/login
- group: company
  title: ''
  type: Blog
  url: https://altrata.com/resources/types/articles
- group: commercial
  href: https://artifacts.apis.io/wealth-x/terms/wealth-x-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/wealth-x-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/wealth-x/compliance/wealth-x-compliance.yml
  title: ''
  type: Attestations
  url: compliance/wealth-x-compliance.yml
- group: docs
  href: https://artifacts.apis.io/wealth-x/ai-preferences/wealth-x-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/wealth-x-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/wealth-x/data-license/wealth-x-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/wealth-x-data-license.yml
created: '2026-07-17'
description: Wealth-X, an Altrata company founded in 2010, provides curated wealth intelligence on ultra-high-net-worth (UHNW) and very-high-net-worth (VHNW) individuals and their privately held companies. Its Connect API delivers Wealth-X dossiers — net worth, careers, interests, philanthropy and relationship networks — plus advanced prospect search and bulk/incremental sync directly into a subscriber's CRM or data platform. Wealth-X serves financial services, luxury, nonprofit and education clients for prospect qualification, relationship intelligence and compliance. Altrata's developer documentation names Wealth-X as a legacy product migrating to the unified Altrata GraphQL platform (Profile, Relationship, Events and Matching APIs), which also fronts a live OAuth-protected remote MCP server.
finops:
- has_sources: true
  method: derived
  name: Wealth-X Finops
  primary_unit: ''
  service_category: ''
  slug: wealth-x-finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/wealth-x.png
layout: provider
modified: '2026-08-14'
name: Wealth-X
nav: Providers
network: true
overview: 'Wealth-X publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 7 APIs, including Dossiers API, Reference API, Search API, and 4 more. Tagged areas include Company, Wealth Intelligence, Data, UHNW, and Prospecting.


  The Wealth-X catalog on APIs.io includes 1 Spectral governance ruleset.


  Wealth-X''s developer surface includes pricing, documentation, API reference, developer portal, support, authentication, changelog, and 31 more developer resources.'
plans:
- name: Wealth-X Plans Pricing
  plan_count: 5
  slug: wealth-x-plans-pricing
random_paper: 10
rate_limits:
- limit_count: 5
  name: Wealth-X Rate Limits
  slug: wealth-x-rate-limits
rules:
- authorship: generated
  effective_rule_count: 104
  extends:
  - spectral:oas
  name: Wealth-X API Rules
  rule_count: 63
  severity_counts:
    error: 61
    hint: 0
    info: 1
    warn: 1
  slug: wealth-x-rules
score:
  band: developing
  composite: 53.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.79
      facet: regulatory
      mean: 15.1
      score: 33.7
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 51.32
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 53.4
  coverage:
    artifact_dirs: 35
    catalog_earned: 65.5
    catalog_earned_first_party: 24.0
    catalog_gap: 49.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 87.2
    contract_governance: 31.8
    contract_quality: 15.2
    developer_ergonomics: 62.2
    discoverability: 73.2
    operational_transparency: 50.0
  previous_composite: 53.4
  provenance:
    conformance: first-party
    contracts:
      callable: 100.0
      derived: 3
      marker_coverage: 100.0
      total: 3
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    jurisdictions:
    - jurisdiction: US
      standard: ccpa
    jurisdictions_satisfied: 1
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 33.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/wealth-x/wealth-x-2026-08-17T082844.png
security:
- kind: authentication
  name: Wealth-X Authentication
  slug: wealth-x-authentication
  summary_line: apiKey/http/oauth2 · 7 schemes
- kind: domain-security
  name: Wealth-X Domain Security
  slug: wealth-x-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: trust-center
  name: Wealth-X Trust Center
  slug: wealth-x-trust-center
  summary_line: SOC 2, CCPA Validation
skill_count: 2
skills:
- name: Build a targeted UHNW prospect list from Wealth-X
  slug: wealth-x-build-prospect-list
  url: https://artifacts.apis.io/wealth-x/skills/wealth-x-build-prospect-list.md
- name: Screen a contact against Wealth-X and pull the dossier
  slug: wealth-x-screen-and-enrich
  url: https://artifacts.apis.io/wealth-x/skills/wealth-x-screen-and-enrich.md
slug: wealth-x
tags:
- Company
- Wealth Intelligence
- Data
- UHNW
- Prospecting
- Financial Services
- CRM
- People Data
- Altrata
- GraphQL
- MCP
- Wealth Screening
website: https://www.wealthx.com/
---
