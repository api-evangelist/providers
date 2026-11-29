---
access_model:
  confidence: high
  gated: none
  gated_source:
  - onboarding
  label: Freemium · Self-serve signup
  onboarding: self-serve
  pricing: freemium
  public: false
  source:
  - plans
  - authentication
  - rate-limits
  - security
  - sandbox
  trial: false
  try_now: true
agent_readiness:
  band: agent-ready
  band_gated_from: agent-native
  dimensions:
    agent_card: false
    agent_skills: derived
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: served
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: documented
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_server: documented
    mcp_tool_quality: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: distinct
    pagination_ratio: na
    protected_resource_metadata: verified
    rate_limit_signal: documented
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 50.0
  scored_at: '2026-11-28'
agentic_access:
- acting_count: 101
  human_in_the_loop: 0
  name: APIVerve Agentic Access
  operation_count: 367
  slug: apiverve-agentic-access
  summary_line: 367 operations · 101 acting
api_count: 1
apis:
- description: Single GraphQL endpoint that fans out to multiple APIs in one request. Explicitly labeled alpha / not for production.
  name: APIVerve GraphQL API (alpha)
  slug: apiverve-graphql-api-alpha
- description: 'Hosted remote MCP server (streamable HTTP) exposing every catalog endpoint as individual MCP tools with input/output schemas. Auth is negotiated: OAuth 2.0 by default or API key via x-api-key. New end'
  name: APIVerve MCP Server
  slug: apiverve-mcp-server
- baseURL: https://api.apiverve.com/v1
  baseurl_source: declared
  description: The AI/Computer Vision API from APIVerve — 6 operation(s) for ai/computer vision.
  name: APIVerve AI/Computer Vision API
  slug: apiverve-ai-computer-vision-api
- baseURL: https://api.apiverve.com/v1
  baseurl_source: declared
  description: The Astrology API from APIVerve — 6 operation(s) for astrology.
  name: APIVerve Astrology API
  slug: apiverve-astrology-api
- baseURL: https://api.apiverve.com/v1
  baseurl_source: declared
  description: The Calendar API from APIVerve — 5 operation(s) for calendar.
  name: APIVerve Calendar API
  slug: apiverve-calendar-api
- baseURL: https://api.apiverve.com/v1
  baseurl_source: declared
  description: The Data Conversion API from APIVerve — 33 operation(s) for data conversion.
  name: APIVerve Data Conversion API
  slug: apiverve-data-conversion-api
- baseURL: https://api.apiverve.com/v1
  baseurl_source: declared
  description: The Data Generation API from APIVerve — 32 operation(s) for data generation.
  name: APIVerve Data Generation API
  slug: apiverve-data-generation-api
- baseURL: https://api.apiverve.com/v1
  baseurl_source: declared
  description: The Data Lookup API from APIVerve — 17 operation(s) for data lookup.
  name: APIVerve Data Lookup API
  slug: apiverve-data-lookup-api
- baseURL: https://api.apiverve.com/v1
  baseurl_source: declared
  description: The Data Processing API from APIVerve — 6 operation(s) for data processing.
  name: APIVerve Data Processing API
  slug: apiverve-data-processing-api
- baseURL: https://api.apiverve.com/v1
  baseurl_source: declared
  description: The Data Scraping API from APIVerve — 5 operation(s) for data scraping.
  name: APIVerve Data Scraping API
  slug: apiverve-data-scraping-api
- baseURL: https://api.apiverve.com/v1
  baseurl_source: declared
  description: The Data Validation API from APIVerve — 9 operation(s) for data validation.
  name: APIVerve Data Validation API
  slug: apiverve-data-validation-api
- baseURL: https://api.apiverve.com/v1
  baseurl_source: declared
  description: The Documents API from APIVerve — 3 operation(s) for documents.
  name: APIVerve Documents API
  slug: apiverve-documents-api
- baseURL: https://api.apiverve.com/v1
  baseurl_source: declared
  description: The Domain Data API from APIVerve — 18 operation(s) for domain data.
  name: APIVerve Domain Data API
  slug: apiverve-domain-data-api
- baseURL: https://api.apiverve.com/v1
  baseurl_source: declared
  description: The Entertainment API from APIVerve — 24 operation(s) for entertainment.
  name: APIVerve Entertainment API
  slug: apiverve-entertainment-api
- baseURL: https://api.apiverve.com/v1
  baseurl_source: declared
  description: The Finance API from APIVerve — 49 operation(s) for finance.
  name: APIVerve Finance API
  slug: apiverve-finance-api
- baseURL: https://api.apiverve.com/v1
  baseurl_source: declared
  description: The Food API from APIVerve — 3 operation(s) for food.
  name: APIVerve Food API
  slug: apiverve-food-api
- baseURL: https://api.apiverve.com/v1
  baseurl_source: declared
  description: The Games API from APIVerve — 21 operation(s) for games.
  name: APIVerve Games API
  slug: apiverve-games-api
- baseURL: https://api.apiverve.com/v1
  baseurl_source: declared
  description: The Geography API from APIVerve — 13 operation(s) for geography.
  name: APIVerve Geography API
  slug: apiverve-geography-api
- baseURL: https://api.apiverve.com/v1
  baseurl_source: declared
  description: The Health/Wellness API from APIVerve — 2 operation(s) for health/wellness.
  name: APIVerve Health/Wellness API
  slug: apiverve-health-wellness-api
- baseURL: https://api.apiverve.com/v1
  baseurl_source: declared
  description: The Images API from APIVerve — 7 operation(s) for images.
  name: APIVerve Images API
  slug: apiverve-images-api
- baseURL: https://api.apiverve.com/v1
  baseurl_source: declared
  description: The Lifestyle API from APIVerve — 3 operation(s) for lifestyle.
  name: APIVerve Lifestyle API
  slug: apiverve-lifestyle-api
- baseURL: https://api.apiverve.com/v1
  baseurl_source: declared
  description: The Math/Calculations API from APIVerve — 8 operation(s) for math/calculations.
  name: APIVerve Math/Calculations API
  slug: apiverve-math-calculations-api
- baseURL: https://api.apiverve.com/v1
  baseurl_source: declared
  description: The Networking API from APIVerve — 14 operation(s) for networking.
  name: APIVerve Networking API
  slug: apiverve-networking-api
- baseURL: https://api.apiverve.com/v1
  baseurl_source: declared
  description: The News API from APIVerve — 1 operation(s) for news.
  name: APIVerve News API
  slug: apiverve-news-api
- baseURL: https://api.apiverve.com/v1
  baseurl_source: declared
  description: The Parsers API from APIVerve — 4 operation(s) for parsers.
  name: APIVerve Parsers API
  slug: apiverve-parsers-api
- baseURL: https://api.apiverve.com/v1
  baseurl_source: declared
  description: The Reference Data API from APIVerve — 11 operation(s) for reference data.
  name: APIVerve Reference Data API
  slug: apiverve-reference-data-api
- baseURL: https://api.apiverve.com/v1
  baseurl_source: declared
  description: The Science API from APIVerve — 4 operation(s) for science.
  name: APIVerve Science API
  slug: apiverve-science-api
- baseURL: https://api.apiverve.com/v1
  baseurl_source: declared
  description: The Security API from APIVerve — 4 operation(s) for security.
  name: APIVerve Security API
  slug: apiverve-security-api
- baseURL: https://api.apiverve.com/v1
  baseurl_source: declared
  description: The Text Processing API from APIVerve — 45 operation(s) for text processing.
  name: APIVerve Text Processing API
  slug: apiverve-text-processing-api
- baseURL: https://api.apiverve.com/v1
  baseurl_source: declared
  description: The Transportation API from APIVerve — 6 operation(s) for transportation.
  name: APIVerve Transportation API
  slug: apiverve-transportation-api
- baseURL: https://api.apiverve.com/v1
  baseurl_source: declared
  description: The Weather API from APIVerve — 8 operation(s) for weather.
  name: APIVerve Weather API
  slug: apiverve-weather-api
artifact_total: 45
common:
- group: commercial
  href: https://artifacts.apis.io/apiverve/finops/apiverve-finops.yml
  title: ''
  type: FinOps
  url: finops/apiverve-finops.yml
- group: design
  href: https://artifacts.apis.io/apiverve/rules/apiverve-rules.yml
  title: ''
  type: Spectral
  url: rules/apiverve-rules.yml
- group: design
  href: https://artifacts.apis.io/apiverve/vocabulary/apiverve-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/apiverve-vocabulary.yml
- group: operate
  href: https://artifacts.apis.io/apiverve/changelog/apiverve-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/apiverve-changelog.yml
- group: auth
  title: ''
  type: Compliance
  url: https://apiverve.com/security
- group: other
  href: https://artifacts.apis.io/apiverve/hosts/apiverve-hosts.yml
  title: ''
  type: Hosts
  url: hosts/apiverve-hosts.yml
- group: build
  href: https://artifacts.apis.io/apiverve/integrations/apiverve-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/apiverve-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/apiverve/vendors/apiverve-vendors.yml
  title: ''
  type: Vendors
  url: vendors/apiverve-vendors.yml
- group: auth
  title: ''
  type: Security
  url: https://apiverve.com/security
- group: company
  title: ''
  type: Newsroom
  url: https://apiverve.com/marketplace/news
- group: auth
  href: https://artifacts.apis.io/apiverve/security/apiverve-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/apiverve-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/apiverve/security/apiverve-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/apiverve-vulnerability-disclosure.yml
- group: company
  title: ''
  type: BlogRSS
  url: https://blog.apiverve.com/rss.xml
- group: agent
  href: https://artifacts.apis.io/apiverve/agentic-access/apiverve-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/apiverve-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/apiverve/security/apiverve-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/apiverve-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/apiverve/authentication/apiverve-authentication.yml
  title: ''
  type: Authentication
  url: authentication/apiverve-authentication.yml
- group: company
  title: ''
  type: Website
  url: https://apiverve.com
- group: start
  title: ''
  type: DeveloperPortal
  url: https://dashboard.apiverve.com
- group: docs
  title: ''
  type: Documentation
  url: https://docs.apiverve.com
- group: docs
  title: ''
  type: APIReference
  url: https://docs.apiverve.com/api-endpoints
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.apiverve.com/quickstart
- group: operate
  title: ''
  type: Support
  url: https://apiverve.com/contact
- group: company
  title: ''
  type: Blog
  url: https://apiverve.com/blog
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/apiverve
- group: operate
  title: ''
  type: Roadmap
  url: https://apiverve.com/roadmap
- group: commercial
  title: ''
  type: Pricing
  url: https://apiverve.com/pricing
- group: start
  title: ''
  type: SignUp
  url: https://dashboard.apiverve.com/signup
- group: commercial
  title: ''
  type: TermsOfService
  url: https://evlarsoft.com/legal/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://evlarsoft.com/legal/privacy
- group: build
  title: ''
  type: Postman
  url: https://www.postman.com/apiverve
- group: operate
  title: ''
  type: StatusPage
  url: https://status.apiverve.com
- group: operate
  title: ''
  type: ChangeLog
  url: https://apiverve.com/changelog
- group: build
  href: https://artifacts.apis.io/apiverve/packages/apiverve-packages.yml
  title: ''
  type: Packages
  url: packages/apiverve-packages.yml
- group: build
  href: https://artifacts.apis.io/apiverve/packages/apiverve-packages.yml
  title: ''
  type: SDKs
  url: packages/apiverve-packages.yml
- group: build
  href: https://artifacts.apis.io/apiverve/cli/apiverve-cli.yml
  title: ''
  type: CLI
  url: cli/apiverve-cli.yml
- group: agent
  href: https://artifacts.apis.io/apiverve/well-known/apiverve-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/apiverve-well-known.yml
- group: agent
  href: https://artifacts.apis.io/apiverve/llms/apiverve-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/apiverve-llms.txt
- group: design
  href: https://artifacts.apis.io/apiverve/conformance/apiverve-conformance.yml
  title: ''
  type: Conformance
  url: conformance/apiverve-conformance.yml
- group: design
  href: https://artifacts.apis.io/apiverve/errors/apiverve-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/apiverve-problem-types.yml
- group: design
  href: https://artifacts.apis.io/apiverve/lifecycle/apiverve-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/apiverve-lifecycle.yml
- group: operate
  href: https://artifacts.apis.io/apiverve/rate-limits/apiverve-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/apiverve-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/apiverve/plans/apiverve-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/apiverve-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/apiverve/conventions/apiverve-conventions.yml
  title: ''
  type: Conventions
  url: conventions/apiverve-conventions.yml
- group: start
  href: https://artifacts.apis.io/apiverve/sandbox/apiverve-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/apiverve-sandbox.yml
- group: design
  href: https://artifacts.apis.io/apiverve/components/apiverve-components.yml
  title: ''
  type: Components
  url: components/apiverve-components.yml
- group: other
  href: https://artifacts.apis.io/apiverve/overlays/apiverve-openapi-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/apiverve-openapi-overlay.yaml
- group: agent
  href: https://artifacts.apis.io/apiverve/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: build
  href: https://artifacts.apis.io/apiverve/mcp/apiverve-tool-crosswalk.yml
  title: ''
  type: ToolCrosswalk
  url: mcp/apiverve-tool-crosswalk.yml
- group: other
  title: ''
  type: Subprocessors
  url: https://evlarsoft.com/legal/subprocessors
- group: operate
  title: ''
  type: IncidentNotification
  url: https://evlarsoft.com/legal/data-processing
- group: commercial
  href: https://artifacts.apis.io/apiverve/terms/apiverve-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/apiverve-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/apiverve/privacy/apiverve-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/apiverve-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/apiverve/compliance/apiverve-compliance.yml
  title: ''
  type: Attestations
  url: compliance/apiverve-compliance.yml
- group: other
  href: https://artifacts.apis.io/apiverve/eligibility/apiverve-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/apiverve-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/apiverve/ai-preferences/apiverve-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/apiverve-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/apiverve/data-license/apiverve-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/apiverve-data-license.yml
created: '2026-09-19'
description: An agent-native API marketplace exposing 300+ (367+ enumerated) ready-made REST APIs behind a single API key with a uniform JSON envelope. Offers REST, an alpha GraphQL gateway, OpenAPI + Postman contracts, a self-hosted apis.json, an llms.txt, and a hosted remote MCP server that turns the whole catalog into agent tools.
finops:
- has_sources: true
  method: derived
  name: APIVerve Finops
  primary_unit: credits
  service_category: ''
  slug: apiverve-finops
  template: false
image: https://apiverve.com/images/favicon.png
layout: provider
mcp_servers:
- description: ''
  name: APIVerve MCP Server
  slug: mcp
modified: '2026-10-06'
name: APIVerve
nav: Providers
network: true
overview: 'APIVerve publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 31 APIs, including AI/Computer Vision API, Astrology API, Calendar API, and 28 more. Tagged areas include API Marketplace, REST, JSON, GraphQL, and OpenAPI.


  The APIVerve catalog on APIs.io includes 1 Spectral governance ruleset.


  APIVerve''s developer surface includes changelog, authentication, documentation, API reference, getting-started guide, support, engineering blog, and 49 more developer resources.'
plans:
- name: APIVerve Plans Pricing
  plan_count: 5
  slug: apiverve-plans-pricing
- name: APIVerve Price Estimates
  plan_count: 0
  slug: apiverve-price-estimates
random_paper: 8
rate_limits:
- limit_count: 8
  name: APIVerve Rate Limits
  slug: apiverve-rate-limits
rules:
- authorship: generated
  effective_rule_count: 105
  extends:
  - spectral:oas
  name: APIVerve API Rules
  rule_count: 64
  severity_counts:
    error: 59
    hint: 0
    info: 1
    warn: 4
  slug: apiverve-rules
score:
  band: exemplar
  composite: 75.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 4.2
      facet: regulatory
      mean: 15.1
      score: 43.1
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 72.22
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 75.72
  coverage:
    artifact_dirs: 46
    catalog_earned: 69.8
    catalog_earned_first_party: 24.0
    catalog_gap: 45.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 100.0
    contract_governance: 22.0
    contract_quality: 57.3
    developer_ergonomics: 85.1
    discoverability: 83.3
    operational_transparency: 76.2
  previous_composite: 75.7
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 29
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 43.1
  schema_version: 0.30.0
  scored_at: '2026-11-28'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/apiverve/apiverve-2026-10-11T095934.png
security:
- kind: authentication
  name: APIVerve Authentication
  slug: apiverve-authentication
  summary_line: apiKey · 1 scheme
- kind: domain-security
  name: APIVerve Domain Security
  slug: apiverve-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: APIVerve Vulnerability Disclosure
  slug: apiverve-vulnerability-disclosure
  summary_line: no policy recorded
- kind: trust-center
  name: APIVerve Trust Center
  slug: apiverve-trust-center
  summary_line: ISO 27001, GDPR
skill_count: 3
skills:
- name: domain-intelligence-sweep-with-apiverve
  slug: apiverve-domain-intelligence
- name: ip-risk-geolocation-check-with-apiverve
  slug: apiverve-ip-risk-check
- name: validate-a-signup-with-apiverve
  slug: apiverve-validate-signup
slug: apiverve
tags:
- API Marketplace
- REST
- JSON
- GraphQL
- OpenAPI
- Postman
- MCP
- llms.txt
- Agent-Native
- APIKeys
- IP Geolocation
- DNS
- WHOIS
- SSL
- Email Verification
- Phone Validation
- Exchange Rates
- metals prices
- Weather
- Geocoding
- Text Processing
- Developer Tools
website: https://apiverve.com
---
