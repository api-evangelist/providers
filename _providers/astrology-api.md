---
access_model:
  confidence: high
  label: Paid
  onboarding: unknown
  pricing: paid
  public: false
  source:
  - plans
  - authentication
  - scopes
  - rate-limits
  - security
  - sandbox
  trial: false
  try_now: false
agent_readiness:
  band: agent-ready
  band_gated_from: agent-native
  dimensions:
    agent_card: false
    agent_skills: derived
    agentic_access: false
    agentic_commerce: false
    auth_clarity: served
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: verified
    event_surface_described: verified
    idempotency: false
    markdown_negotiation: na
    mcp_server: verified
    mcp_tool_quality: na
    onboarding_descriptor: false
    openapi_examples: partial
    operation_distinctiveness: distinct
    pagination_ratio: na
    protected_resource_metadata: verified
    rate_limit_signal: documented
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 56.0
  scored_at: '2026-11-28'
api_count: 4
apis:
- description: First-party hosted Model Context Protocol server exposing AstrologyAPI's calculation engine to LLM agents and IDEs. The provider advertises 109 tools spanning Vedic and Western astrology, configured w
  name: AstrologyAPI MCP Server
  slug: astrology-api-mcp
- baseURL: https://json.astrologyapi.com/v1
  baseurl_source: declared
  description: The Astrocartography API from Astrology API — 3 operation(s) for astrocartography.
  name: Astrology API Astrocartography API
  slug: astrology-api-astrocartography-api
- baseURL: https://vision.astrologyapi.com/face-reading
  baseurl_source: contract
  description: The Face Reading API from Astrology API — 24 operation(s) for face reading.
  name: Astrology API Face Reading API
  slug: astrology-api-face-reading-api
- baseURL: https://json.astrologyapi.com/v1
  baseurl_source: declared
  description: The Human Design API from Astrology API — 5 operation(s) for human design.
  name: Astrology API Human Design API
  slug: astrology-api-human-design-api
- baseURL: https://json.astrologyapi.com/v1
  baseurl_source: declared
  description: The Palm Reading API from Astrology API — 18 operation(s) for palm reading.
  name: Astrology API Palm Reading API
  slug: astrology-api-palm-reading-api
- baseURL: https://json.astrologyapi.com/v1
  baseurl_source: declared
  description: The Palmistry Service API API from Astrology API — 1 operation(s) for palmistry service api.
  name: Astrology API Palmistry Service API
  slug: astrology-api-palmistry-service-api-api
- baseURL: https://pdf.astrologyapi.com/v1
  baseurl_source: contract
  description: The PDF Reports API from Astrology API — 12 operation(s) for pdf reports.
  name: Astrology API PDF Reports API
  slug: astrology-api-pdf-reports-api
- baseURL: https://json.astrologyapi.com/v1
  baseurl_source: declared
  description: The Prediction API from Astrology API — 3 operation(s) for prediction.
  name: Astrology API Prediction API
  slug: astrology-api-prediction-api
- baseURL: https://json.astrologyapi.com/v1
  baseurl_source: declared
  description: The Vedic Astrology API from Astrology API — 99 operation(s) for vedic astrology.
  name: Astrology API Vedic Astrology API
  slug: astrology-api-vedic-astrology-api
- baseURL: https://json.astrologyapi.com/v1
  baseurl_source: declared
  description: The Western Astrology API from Astrology API — 51 operation(s) for western astrology.
  name: Astrology API Western Astrology API
  slug: astrology-api-western-astrology-api
- baseURL: https://mcp.astrologyapi.com/mcp
  baseurl_source: declared
  description: The Compatibility API from Astrology API — 4 operation(s) for compatibility.
  name: Astrology API Compatibility API
  slug: astrology-api-compatibility-api
- baseURL: https://mcp.astrologyapi.com/mcp
  baseurl_source: declared
  description: The Compatibility Report API from Astrology API — 1 operation(s) for compatibility report.
  name: Astrology API Compatibility Report API
  slug: astrology-api-compatibility-report-api
- baseURL: https://mcp.astrologyapi.com/mcp
  baseurl_source: declared
  description: The Palm Query API from Astrology API — 1 operation(s) for palm query.
  name: Astrology API Palm Query API
  slug: astrology-api-palm-query-api
- baseURL: https://mcp.astrologyapi.com/mcp
  baseurl_source: declared
  description: The Palm Report API from Astrology API — 1 operation(s) for palm report.
  name: Astrology API Palm Report API
  slug: astrology-api-palm-report-api
- baseURL: https://mcp.astrologyapi.com/mcp
  baseurl_source: declared
  description: The Report Status API from Astrology API — 1 operation(s) for report status.
  name: Astrology API Report Status API
  slug: astrology-api-report-status-api
artifact_total: 43
asyncapis:
- description: ''
  name: Astrology Api Webhooks
  slug: astrology-api-webhooks
collections:
- collection_type: postman
  name: Astrocartography Collection
  slug: postman-ACG
- collection_type: postman
  name: Human Design APIs Collection
  slug: postman-HD_Collection
- collection_type: open
  name: API Collection
  slug: open-astrology-api
common:
- group: other
  href: https://artifacts.apis.io/astrology-api/overlays/astrology-api-json-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/astrology-api-json-overlay.yaml
- group: other
  href: https://artifacts.apis.io/astrology-api/overlays/astrology-api-pdf-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/astrology-api-pdf-overlay.yaml
- group: other
  href: https://artifacts.apis.io/astrology-api/overlays/astrology-api-palmistry-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/astrology-api-palmistry-overlay.yaml
- group: other
  href: https://artifacts.apis.io/astrology-api/overlays/astrology-api-face-reading-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/astrology-api-face-reading-overlay.yaml
- group: company
  title: ''
  type: Website
  url: https://www.astrologyapi.com/
- group: start
  title: Developer Hub
  type: DeveloperPortal
  url: https://astrologyapi.com/developers/v1
- group: docs
  title: Documentation
  type: Documentation
  url: https://astrologyapi.com/docs
- group: docs
  title: API Reference
  type: APIReference
  url: https://astrologyapi.com/developers/v1/api-reference
- group: docs
  title: Guides & Tutorials
  type: Documentation
  url: https://astrologyapi.com/developers/v1/guides
- group: start
  title: Quick Start
  type: GettingStarted
  url: https://astrologyapi.com/developers/v1/quick-start
- group: start
  title: Sign Up — 150 free credits
  type: SignUp
  url: https://astrologyapi.com/signup
- group: start
  title: Sign In
  type: Login
  url: https://astrologyapi.com/login
- group: commercial
  title: Pricing
  type: Pricing
  url: https://astrologyapi.com/pricing
- group: operate
  title: Contact Support
  type: Support
  url: https://astrologyapi.com/contact
- group: operate
  title: FAQ
  type: HelpCenter
  url: https://www.astrologyapi.com/faq
- group: company
  title: Blog
  type: Blog
  url: https://astrologyapi.com/blog
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/astrologyapi
- group: build
  title: Postman Collections
  type: Postman
  url: https://astrologyapi.com/developers/v1/postman-collection
- group: commercial
  title: Terms of Service
  type: TermsOfService
  url: https://astrologyapi.com/legal/terms-service
- group: commercial
  title: Privacy Policy
  type: PrivacyPolicy
  url: https://astrologyapi.com/legal/privacy-policy
- group: operate
  title: API Status
  type: StatusPage
  url: https://www.astrologyapi.com/api-status
- group: operate
  title: Change Log
  type: ChangeLog
  url: https://astrologyapi.com/developers/v1/change-log
- group: operate
  href: https://artifacts.apis.io/astrology-api/changelog/astrology-api-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/astrology-api-changelog.yml
- group: design
  href: https://artifacts.apis.io/astrology-api/lifecycle/astrology-api-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/astrology-api-lifecycle.yml
- group: build
  href: https://artifacts.apis.io/astrology-api/packages/astrology-api-packages.yml
  title: ''
  type: SDKs
  url: packages/astrology-api-packages.yml
- group: build
  href: https://artifacts.apis.io/astrology-api/packages/astrology-api-packages.yml
  title: ''
  type: Packages
  url: packages/astrology-api-packages.yml
- group: agent
  href: https://artifacts.apis.io/astrology-api/mcp/astrology-api-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/astrology-api-mcp.yml
- group: build
  href: https://artifacts.apis.io/astrology-api/mcp/astrology-api-tool-crosswalk.yml
  title: ''
  type: ToolCrosswalk
  url: mcp/astrology-api-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/astrology-api/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: agent
  href: https://artifacts.apis.io/astrology-api/llms/astrology-api-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/astrology-api-llms.txt
- group: agent
  href: https://artifacts.apis.io/astrology-api/well-known/astrology-api-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/astrology-api-well-known.yml
- group: auth
  href: https://artifacts.apis.io/astrology-api/authentication/astrology-api-authentication.yml
  title: ''
  type: Authentication
  url: authentication/astrology-api-authentication.yml
- group: auth
  href: https://artifacts.apis.io/astrology-api/scopes/astrology-api-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/astrology-api-scopes.yml
- group: design
  href: https://artifacts.apis.io/astrology-api/conventions/astrology-api-conventions.yml
  title: ''
  type: Conventions
  url: conventions/astrology-api-conventions.yml
- group: design
  href: https://artifacts.apis.io/astrology-api/errors/astrology-api-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/astrology-api-problem-types.yml
- group: design
  href: https://artifacts.apis.io/astrology-api/conformance/astrology-api-conformance.yml
  title: ''
  type: Conformance
  url: conformance/astrology-api-conformance.yml
- group: design
  href: https://artifacts.apis.io/astrology-api/data-model/astrology-api-data-model.yml
  title: ''
  type: DataModel
  url: data-model/astrology-api-data-model.yml
- group: design
  href: https://artifacts.apis.io/astrology-api/components/astrology-api-components.yml
  title: ''
  type: Components
  url: components/astrology-api-components.yml
- group: start
  href: https://artifacts.apis.io/astrology-api/sandbox/astrology-api-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/astrology-api-sandbox.yml
- group: commercial
  href: https://artifacts.apis.io/astrology-api/plans/astrology-api-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/astrology-api-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/astrology-api/rate-limits/astrology-api-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/astrology-api-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/astrology-api/finops/astrology-api-finops.yml
  title: ''
  type: FinOps
  url: finops/astrology-api-finops.yml
- group: auth
  href: https://artifacts.apis.io/astrology-api/security/astrology-api-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/astrology-api-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/astrology-api/security/astrology-api-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/astrology-api-vulnerability-disclosure.yml
- group: commercial
  href: https://artifacts.apis.io/astrology-api/terms/astrology-api-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/astrology-api-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/astrology-api/privacy/astrology-api-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/astrology-api-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/astrology-api/eligibility/astrology-api-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/astrology-api-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/astrology-api/ai-preferences/astrology-api-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/astrology-api-ai-preferences.yml
created: '2025-01-07'
description: AstrologyAPI (astrologyapi.com) is a developer-first astrology calculation platform, in production since 2013, providing 300+ REST endpoints across Vedic (Jyotish) and Western traditions under a single API key. Coverage includes Kundli and divisional charts, Vimshottari and Yogini dashas, KP sub-lords, Lal Kitab, Varshaphal, Shadbala and Bhavabala strength scoring, panchang and muhurta, Ashtakoot and Dashakoot matchmaking, natal, synastry, composite and solar-return charts, transits, AstroCartoGraphy, Human Design, numerology, tarot, palmistry and face reading, plus multi-language horoscope content feeds and white-labeled PDF report generation. The platform also runs a hosted MCP server exposing its calculation tools to LLM agents, and a chart-grounded AI chat product. Billing is a pay-as-you-go credit wallet in INR with optional suite subscriptions.
features:
- description: Vedic astrology data including birth chart basics, horoscope dosha analysis, yearly predictions (Varshaphal), daily nakshatra forecasts, and panchang (Hindu almanac) data.
  name: Indian (Vedic) Astrology
- description: Western astrology data including birth chart basics, numerology, synastry (relationship analysis), moon phases, planetary transits, and zodiac compatibility.
  name: Western Astrology
- description: Daily, weekly, and monthly horoscope predictions for all sun signs in both Western and Vedic astrology traditions.
  name: Horoscope Predictions
- description: General tarot card readings and yes/no tarot predictions for integrating tarot functionality into applications.
  name: Tarot API
- description: Generate detailed PDF horoscope reports in five types covering both Western and Indian astrology formats for end-user delivery.
  name: PDF Report Generation
finops:
- has_sources: true
  method: derived
  name: Astrology API Finops
  primary_unit: report
  service_category: ''
  slug: astrology-api-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/astrology-api.png
integrations:
- description: Official Postman collection available for testing Astrology API endpoints before integration.
  name: Postman Collection
- description: Language-specific SDK downloads available for easier integration with the Astrology API.
  name: SDK Downloads
layout: provider
mcp_servers:
- description: AstrologyAPI operates a first-party hosted MCP server that exposes its astrology calculation engine to LLM agents and IDEs. The endpoint, the header name and the tool count below are quoted from the p
  name: AstrologyAPI MCP Server
  slug: astrologyapi-mcp-server
modified: '2026-09-07'
name: Astrology API
nav: Providers
network: true
overview: 'Astrology API publishes 4 API contracts, indexed on the [APIs.io](https://apis.io/) network as 15 APIs, including Astrocartography API, Face Reading API, Human Design API, and 12 more. Tagged areas include Astrology, Horoscopes, Zodiac, Vedic Astrology, and Western Astrology.


  The Astrology API catalog on APIs.io includes 1 event-driven AsyncAPI specification and 1 Spectral governance ruleset.


  Astrology API''s developer surface includes documentation, API reference, getting-started guide, signup flow, pricing, support, engineering blog, and 41 more developer resources.'
plans:
- name: Astrology API Plans Pricing
  plan_count: 11
  slug: astrology-api-plans-pricing
random_paper: 3
rate_limits:
- limit_count: 0
  name: Astrology API Rate Limits
  slug: astrology-api-rate-limits
rules:
- authorship: generated
  effective_rule_count: 106
  extends:
  - spectral:oas
  name: Astrology API API Rules
  rule_count: 65
  severity_counts:
    error: 51
    hint: 0
    info: 5
    warn: 9
  slug: astrology-api-rules
scopes:
- name: Astrology API Scopes
  scope_count: 1
  slug: astrology-api-scopes
  summary_line: 1 scope
score:
  band: strong
  composite: 66.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 3.77
      facet: regulatory
      mean: 15.1
      score: 40.2
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 63.02
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 66.08
  coverage:
    artifact_dirs: 40
    catalog_earned: 59.5
    catalog_earned_first_party: 12.0
    catalog_gap: 55.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 80.9
    contract_governance: 31.8
    contract_quality: 55.4
    developer_ergonomics: 78.0
    discoverability: 80.0
    operational_transparency: 42.9
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 66.1
  provenance:
    conformance: first-party
    contracts:
      callable: 33.3
      derived: 0
      marker_coverage: 44.4
      total: 18
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 40.2
  schema_version: 0.30.0
  scored_at: '2026-11-28'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/astrology-api/astrology-api-2026-06-20T172511.png
security:
- kind: authentication
  name: Astrology API Authentication
  slug: astrology-api-authentication
  summary_line: apiKey/http · 2 schemes
- kind: domain-security
  name: Astrology API Domain Security
  slug: astrology-api-domain-security
  summary_line: TLSv1.3 · DMARC
- kind: vulnerability-disclosure
  name: Astrology API Vulnerability Disclosure
  slug: astrology-api-vulnerability-disclosure
  summary_line: Hackerone
skill_count: 5
skills:
- name: astrology-api-daily-horoscope
  slug: astrology-api-daily-horoscope
- name: astrology-api-kundli-matching
  slug: astrology-api-kundli-matching
- name: astrology-api-pdf-reports
  slug: astrology-api-pdf-reports
- name: astrology-api-vedic-kundli
  slug: astrology-api-vedic-kundli
- name: astrology-api-western-natal
  slug: astrology-api-western-natal
slug: astrology-api
tags:
- Astrology
- Horoscopes
- Zodiac
- Vedic Astrology
- Western Astrology
- Kundli
- Panchang
- Numerology
- Tarot
- Palmistry
- Human Design
- Astrocartography
- PDF Reports
- MCP
- Ephemeris
use_cases:
- description: Developers build mobile and web astrology applications integrating daily horoscopes, birth charts, and compatibility analysis.
  name: Astrology App Development
- description: Content websites add personalized horoscope sections using the Astrology API's daily and monthly prediction endpoints.
  name: Horoscope Website Integration
- description: Astrology consultation platforms use the Vedic API for birth chart calculations and panchang data to support professional astrologers.
  name: Vedic Consultation Platforms
website: https://www.astrologyapi.com/
---
