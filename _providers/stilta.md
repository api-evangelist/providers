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
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: false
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
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 26.8
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: First-party backend API for the Stilta / Patrona patent search platform. Live and rate-limited (600 req window observed) but undocumented publicly — no OpenAPI, no developer docs (docs_url is null; /o
  name: Stilta Platform API
  slug: stilta-platform-api
artifact_total: 5
common:
- group: auth
  href: https://artifacts.apis.io/stilta/security/stilta-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/stilta-trust-center.yml
- group: auth
  title: ''
  type: Compliance
  url: https://trust.stilta.com/
- group: auth
  href: https://artifacts.apis.io/stilta/security/stilta-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/stilta-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.stilta.com
- group: start
  title: ''
  type: Login
  url: https://auth.stilta.com/en/login
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.stilta.com/dpa/privacy-policy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.stilta.com/dpa/terms
- group: operate
  title: ''
  type: Support
  url: https://www.stilta.com/contact-us
- group: company
  title: ''
  type: Blog
  url: https://www.stilta.com/news-page
- group: company
  title: ''
  type: Careers
  url: https://www.stilta.com/careers
- group: agent
  href: https://artifacts.apis.io/stilta/well-known/stilta-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/stilta-well-known.yml
- group: auth
  href: https://artifacts.apis.io/stilta/authentication/stilta-authentication.yml
  title: ''
  type: Authentication
  url: authentication/stilta-authentication.yml
- group: other
  href: https://artifacts.apis.io/stilta/privacy/stilta-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/stilta-privacy-policy.yml
- group: docs
  href: https://artifacts.apis.io/stilta/ai-preferences/stilta-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/stilta-ai-preferences.yml
created: '2026-07-17'
description: Stilta is an agentic AI platform for high-stakes patent and intellectual property work, backed by a16z, NVIDIA, and Y Combinator (W26). Its agents automate evidence gathering and analysis across 180M+ patents, scientific literature, and archived web content to deliver source-cited invalidity analysis, infringement analysis, and freedom-to-operate assessments for in-house IP teams and intellectual property law firms. The platform markets a defensible first answer in roughly seventeen minutes, fully autonomous, with citations pulled from original documents. Stilta exposes a first-party backend API (api.stilta.com, "Patrona Patent Search Platform API") and a PropelAuth-based OpenID Connect identity surface at auth.stilta.com, but does not publish public developer documentation, an OpenAPI specification, or SDKs at this time. This profile was surfaced as an a16z / Y Combinator portfolio company and enriched from Stilta's public web surface.
image: https://www.stilta.com/favicon.ico
layout: provider
mcp_servers:
- description: Remote MCP server at mcp.stilta.com over HTTP.
  name: Stilta MCP Server
  slug: stilta
modified: '2026-07-21'
name: Stilta
nav: Providers
network: true
overview: 'Stilta is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Patents, Intellectual Property, Legal Tech, and Artificial Intelligence.


  Stilta''s developer surface includes support, engineering blog, authentication, and 11 more developer resources.'
random_paper: 17
score:
  band: emerging
  composite: 20.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.49
      facet: regulatory
      mean: 15.1
      score: 18.4
      weight: 0.15
    base: 19.91
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 20.41
  coverage:
    artifact_dirs: 11
    catalog_earned: 37.0
    catalog_earned_first_party: 0.0
    catalog_gap: 78.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 46.8
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 18.6
    discoverability: 68.3
    operational_transparency: 0.0
  previous_composite: 20.4
  provenance:
    mcp: first-party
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
screenshot: https://apis.io/screenshots/stilta/stilta-2026-09-02T160905.png
security:
- kind: authentication
  name: Stilta Authentication
  slug: stilta-authentication
  summary_line: openIdConnect/oauth2 · 2 schemes
- kind: domain-security
  name: Stilta Domain Security
  slug: stilta-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: trust-center
  name: Stilta Trust Center
  slug: stilta-trust-center
  summary_line: SOC 2, ISO 27001, GDPR
slug: stilta
tags:
- Company
- Patents
- Intellectual Property
- Legal Tech
- Artificial Intelligence
- AI Agents
- Patent Search
- Prior Art
website: https://www.stilta.com
---
