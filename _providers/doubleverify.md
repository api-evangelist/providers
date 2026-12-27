---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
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
    agent_skills: verified
    agentic_access: false
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: false
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: verified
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
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: served
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 33.3
  scored_at: '2026-12-26'
api_count: 2
apis:
- description: A live remote Model Context Protocol endpoint that exposes DoubleVerify's media quality, verification and performance data to an AI assistant as the DV Neura Insight Agent. DoubleVerify states that cl
  name: DV Neura MCP Server
  slug: dv-neura-mcp-server
- description: DoubleVerify's asynchronous reporting API. A caller submits a data request, receives an ID, and retrieves the result as a CSV stream once the data is available; the request ID stays valid for 30 days.
  name: DV Report Data API
  slug: dv-report-data-api
artifact_total: 10
common:
- group: auth
  href: https://artifacts.apis.io/doubleverify/security/doubleverify-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/doubleverify-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/doubleverify/security/doubleverify-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/doubleverify-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://doubleverify.com
- group: company
  title: ''
  type: About
  url: https://doubleverify.com/company/about
- group: other
  title: ''
  type: Platform
  url: https://doubleverify.com
- group: other
  title: ''
  type: Pinnacle
  url: https://pinnacle.doubleverify.com
- group: start
  title: ''
  type: DeveloperPortal
  url: https://developer.doubleverify.com
- group: other
  title: ''
  type: KnowledgeHub
  url: https://doubleverify.com/knowledge-hub
- group: company
  title: ''
  type: Newsroom
  url: https://doubleverify.com/company/newsroom
- group: company
  title: ''
  type: InvestorRelations
  url: https://ir.doubleverify.com
- group: company
  title: ''
  type: Careers
  url: https://doubleverify.com/company/careers
- group: operate
  title: ''
  type: Contact
  url: https://doubleverify.com/lp/contact
- group: operate
  title: ''
  type: Support
  url: https://doubleverify.com/lp/contact
- group: commercial
  title: ''
  type: TermsOfService
  url: https://doubleverify.com/terms-and-conditions
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://doubleverify.com/privacy-notice
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/DoubleVerify
- group: build
  title: ''
  type: GitHub
  url: https://github.com/DoubleVerify
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/doubleverify
- group: company
  title: ''
  type: Twitter
  url: https://twitter.com/doubleverify
- group: learn
  title: ''
  type: YouTube
  url: https://www.youtube.com/@DoubleVerifyInc
- group: company
  title: ''
  type: Facebook
  url: https://www.facebook.com/doubleverify
- group: company
  title: ''
  type: Blog
  url: https://doubleverify.com/blog/rss.xml
- group: agent
  href: https://artifacts.apis.io/doubleverify/mcp/doubleverify-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/doubleverify-mcp.yml
- group: auth
  href: https://artifacts.apis.io/doubleverify/authentication/doubleverify-authentication.yml
  title: ''
  type: Authentication
  url: authentication/doubleverify-authentication.yml
- group: auth
  href: https://artifacts.apis.io/doubleverify/scopes/doubleverify-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/doubleverify-scopes.yml
- group: design
  href: https://artifacts.apis.io/doubleverify/conventions/doubleverify-conventions.yml
  title: ''
  type: Conventions
  url: conventions/doubleverify-conventions.yml
- group: design
  href: https://artifacts.apis.io/doubleverify/conformance/doubleverify-conformance.yml
  title: ''
  type: Conformance
  url: conformance/doubleverify-conformance.yml
- group: auth
  title: ''
  type: Compliance
  url: https://trust.doubleverify.com/
- group: design
  href: https://artifacts.apis.io/doubleverify/lifecycle/doubleverify-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/doubleverify-lifecycle.yml
- group: operate
  title: ''
  type: StatusPage
  url: https://status.doubleverify.com
- group: agent
  href: https://artifacts.apis.io/doubleverify/well-known/doubleverify-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/doubleverify-well-known.yml
- group: build
  href: https://artifacts.apis.io/doubleverify/packages/doubleverify-packages.yml
  title: ''
  type: Packages
  url: packages/doubleverify-packages.yml
- group: agent
  href: https://artifacts.apis.io/doubleverify/llms/doubleverify-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/doubleverify-llms.txt
- group: auth
  href: https://artifacts.apis.io/doubleverify/security/doubleverify-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/doubleverify-vulnerability-disclosure.yml
- group: commercial
  href: https://artifacts.apis.io/doubleverify/plans/doubleverify-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/doubleverify-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/doubleverify/rate-limits/doubleverify-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/doubleverify-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/doubleverify/terms/doubleverify-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/doubleverify-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/doubleverify/privacy/doubleverify-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/doubleverify-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/doubleverify/eligibility/doubleverify-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/doubleverify-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/doubleverify/ai-preferences/doubleverify-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/doubleverify-ai-preferences.yml
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/doubleverify/ai-marketplace
created: '2026-05-25'
description: 'DoubleVerify (NYSE: DV) is a New York-based software platform for digital media measurement, data, and analytics. The company''s Media Effectiveness Platform — branded DV MAP (Media AdVantage Platform) — verifies ad impressions across the open web, social, connected TV, and commerce networks, detecting fraud and invalid traffic (IVT), measuring viewability and attention, scoring brand suitability and contextual relevance, and attributing outcomes. The platform analyzes trillions of media transactions per year for advertisers, publishers, supply-side platforms, and ad marketplaces. Core products include DV Authentic Attention, DV Custom Contextual (a semantic-science contextual targeting engine across 200k+ concepts), DV Authentic Brand Suitability, the DV Publisher Suite, DV Marketplace Suite, and Scibids AI for AI-powered programmatic bidding. DoubleVerify is MRC-accredited and integrates with the leading DSPs, SSPs, social platforms (Meta, TikTok, YouTube, X, Snap, Pinterest,
  Reddit, LinkedIn), CTV platforms, retail-media networks, and ad servers. Customers and partners access measurement, contextual, and optimization data primarily through DV Pinnacle — DoubleVerify''s customer-facing reporting and configuration platform — which exposes a Bearer-token protected Data API for pulling reports, and through SDK and tag-based integrations on supply and publisher endpoints. DoubleVerify does not publish an open developer portal or an OpenAPI specification; developer documentation at developer.doubleverify.com is gated, and API tokens are provisioned per partner/program through Pinnacle. As of the DV Neura launch DoubleVerify also runs a live remote Model Context Protocol server at https://mcp.doubleverify.com/mcp — the DV Neura Insight Agent — authenticated with OAuth 2.1 against its Keycloak CIAM realm and connectable today from Anthropic Claude, which makes DoubleVerify one of the few ad-verification vendors running a real agent surface even though it still ships
  no public machine-readable contract.'
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/doubleverify.png
layout: provider
mcp_servers:
- description: Remote MCP server at mcp.doubleverify.com over HTTP requiring OAuth.
  name: DV Neura MCP Server
  slug: dv-neura-mcp-server
modified: '2026-08-13'
name: DoubleVerify
nav: Providers
network: true
overview: 'DoubleVerify is listed with 2 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Ad Verification, Ad Measurement, Media Quality, Brand Suitability, and Viewability.


  DoubleVerify''s developer surface includes support, GitHub presence, YouTube channel, engineering blog, authentication, and 36 more developer resources.'
plans:
- name: DoubleVerify Plans Pricing
  plan_count: 0
  slug: doubleverify-plans-pricing
random_paper: 16
rate_limits:
- limit_count: 0
  name: DoubleVerify Rate Limits
  slug: doubleverify-rate-limits
scopes:
- name: DoubleVerify Scopes
  scope_count: 21
  slug: doubleverify-scopes
  summary_line: 21 scopes · authorizationCode/clientCredentials/deviceCode
score:
  band: thin
  composite: 32.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 4.62
      facet: regulatory
      mean: 15.1
      score: 45.9
      weight: 0.15
    base: 28.26
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 32.88
  coverage:
    artifact_dirs: 21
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
    developer_ergonomics: 34.2
    discoverability: 70.0
    operational_transparency: 28.6
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-states
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - north-america
  previous_composite: 32.9
  provenance:
    conformance: first-party
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 45.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/doubleverify/doubleverify-2026-06-20T180204.png
security:
- kind: authentication
  name: DoubleVerify Authentication
  slug: doubleverify-authentication
  summary_line: oauth2/openIdConnect/http · 3 schemes
- kind: domain-security
  name: DoubleVerify Domain Security
  slug: doubleverify-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: DoubleVerify Vulnerability Disclosure
  slug: doubleverify-vulnerability-disclosure
  summary_line: no policy recorded
- kind: trust-center
  name: DoubleVerify Trust Center
  slug: doubleverify-trust-center
  summary_line: SOC 2, ISO/IEC 27001, ISO/IEC 27001 Statement of Applicability, ISO/IEC 27701, GDPR, CCPA, CPRA, LGPD, PIPEDA, VCDPA, EU-US Data Privacy Framework, Swiss-US Data Privacy Framework, UK Extension to the EU-US Data Privacy Framework, APEC CBPR, APEC PRP, TRUSTe
slug: doubleverify
tags:
- Ad Verification
- Ad Measurement
- Media Quality
- Brand Suitability
- Viewability
- Attention Measurement
- Invalid Traffic
- Fraud Prevention
- Contextual Targeting
- Programmatic Advertising
- Connected TV
- Social Media Measurement
- Commerce Media
- Publisher Analytics
- MRC Accredited
- AdTech
website: https://doubleverify.com
---
