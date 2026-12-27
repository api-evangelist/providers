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
  - scopes
  - security
  - sandbox
  trial: false
  try_now: true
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
- description: REST API for programmatic access to your Violet data. The Explore endpoint (POST /api/explore) accepts a rich query payload (keyword, filterModel, sort, grouping, pagination) and returns a paginated P
  name: Violet Explore API
  slug: violet-explore-api
artifact_total: 9
common:
- group: commercial
  href: https://artifacts.apis.io/violetlabs/plans/violetlabs-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/violetlabs-plans-pricing.yml
- group: auth
  href: https://artifacts.apis.io/violetlabs/security/violetlabs-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/violetlabs-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/violetlabs/security/violetlabs-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/violetlabs-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://violetlabs.com
- group: start
  title: ''
  type: DeveloperPortal
  url: https://docs.violetlabs.com
- group: docs
  title: ''
  type: Documentation
  url: https://docs.violetlabs.com
- group: docs
  title: ''
  type: APIReference
  url: https://docs.violetlabs.com/features/api/endpoints
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.violetlabs.com/features/api/generate-an-api-key
- group: start
  title: ''
  type: SignUp
  url: https://app.violetlabs.com/login
- group: start
  title: ''
  type: Login
  url: https://app.violetlabs.com/login
- group: company
  title: ''
  type: Blog
  url: https://www.violetlabs.com/blog
- group: commercial
  title: ''
  type: Pricing
  url: https://docs.violetlabs.com/resources/pricing
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.violetlabs.com/terms-of-service
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.violetlabs.com/privacy-policy
- group: operate
  title: ''
  type: Support
  url: https://www.violetlabs.com/contact-us
- group: operate
  title: ''
  type: StatusPage
  url: https://violetlabs.statuspage.io/
- group: operate
  title: ''
  type: ChangeLog
  url: https://changelog.violetlabs.com/changelog
- group: auth
  title: ''
  type: Compliance
  url: https://trust.violetlabs.com/
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/violetlabsinc/
- group: company
  title: ''
  type: Careers
  url: https://jobs.violetlabs.com/
- group: agent
  href: https://artifacts.apis.io/violetlabs/mcp/violetlabs-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/violetlabs-mcp.yml
- group: auth
  href: https://artifacts.apis.io/violetlabs/authentication/violetlabs-authentication.yml
  title: ''
  type: Authentication
  url: authentication/violetlabs-authentication.yml
- group: auth
  href: https://artifacts.apis.io/violetlabs/scopes/violetlabs-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/violetlabs-scopes.yml
- group: design
  href: https://artifacts.apis.io/violetlabs/conventions/violetlabs-conventions.yml
  title: ''
  type: Conventions
  url: conventions/violetlabs-conventions.yml
- group: operate
  href: https://artifacts.apis.io/violetlabs/changelog/violetlabs-changelog.yml
  title: Violet Labs Changelog (artifact)
  type: ChangeLog
  url: changelog/violetlabs-changelog.yml
- group: design
  href: https://artifacts.apis.io/violetlabs/lifecycle/violetlabs-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/violetlabs-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/violetlabs/conformance/violetlabs-conformance.yml
  title: ''
  type: Conformance
  url: conformance/violetlabs-conformance.yml
- group: start
  href: https://artifacts.apis.io/violetlabs/sandbox/violetlabs-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/violetlabs-sandbox.yml
- group: agent
  href: https://artifacts.apis.io/violetlabs/well-known/violetlabs-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/violetlabs-well-known.yml
- group: agent
  href: https://artifacts.apis.io/violetlabs/llms/violetlabs-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/violetlabs-llms.txt
- group: commercial
  href: https://artifacts.apis.io/violetlabs/terms/violetlabs-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/violetlabs-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/violetlabs/privacy/violetlabs-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/violetlabs-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/violetlabs/compliance/violetlabs-compliance.yml
  title: ''
  type: Attestations
  url: compliance/violetlabs-compliance.yml
- group: other
  href: https://artifacts.apis.io/violetlabs/eligibility/violetlabs-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/violetlabs-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/violetlabs/ai-preferences/violetlabs-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/violetlabs-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/violetlabs/data-license/violetlabs-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/violetlabs-data-license.yml
created: '2026-07-17'
description: Violet Labs is the connective tissue for hardware engineering data. Its cloud platform gives hardware, systems, and manufacturing teams a single workspace that harmonizes the software stack — PLM, ERP, CAD, PDM, MES, requirements, and procurement tools — through no-code integrations, data-sync workflows, parameters, native Python/Julia/MATLAB scripts, requirements management, reporting, and dashboards. Violet exposes a REST API (the Explore endpoint) authenticated with an x-api-key header, an OAuth 2.0 authorization server with dynamic client registration for its hosted Model Context Protocol (MCP) server, and an AI chat/agent surface. The platform is ITAR/EAR-aware, SOC 2 certified, and NIST/CMMC/FedRAMP-aligned, with on-premises and VioletGov deployment options for defense and regulated hardware programs.
finops:
- has_sources: true
  method: derived
  name: Violetlabs Finops
  primary_unit: platform
  service_category: ''
  slug: violetlabs-finops
  template: false
image: https://cdn.prod.website-files.com/681bdb35ddf11baf679e267f/689288c5b6e253d5a804b2cf_Share%20Image.webp
layout: provider
mcp_servers:
- description: Violet Labs operates an official hosted (remote) Model Context Protocol server that gives agents secure access to a workspace's structured Violet data — to answer questions, build insights, and assemb
  name: Violetlabs MCP Server
  slug: violet
modified: '2026-07-21'
name: Violetlabs
nav: Providers
network: true
overview: 'Violetlabs is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Hardware, Engineering, Manufacturing, and PLM.


  Violetlabs'' developer surface includes documentation, API reference, getting-started guide, signup flow, engineering blog, pricing, support, and 29 more developer resources.'
plans:
- name: Violetlabs Plans Pricing
  plan_count: 17
  slug: violetlabs-plans-pricing
- name: Violetlabs Price Estimates
  plan_count: 0
  slug: violetlabs-price-estimates
random_paper: 37
scopes:
- name: Violetlabs Scopes
  scope_count: 1
  slug: violetlabs-scopes
  summary_line: 1 scope · authorizationCode/clientCredentials
score:
  band: developing
  composite: 46.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.79
      facet: regulatory
      mean: 15.1
      score: 33.7
      weight: 0.15
    base: 44.1
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 46.89
  coverage:
    artifact_dirs: 27
    catalog_earned: 52.0
    catalog_earned_first_party: 12.0
    catalog_gap: 63.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 100.0
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 62.8
    discoverability: 75.0
    operational_transparency: 14.3
  previous_composite: 46.9
  provenance:
    conformance: first-party
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 33.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/violetlabs/violetlabs-2026-09-02T165941.png
security:
- kind: authentication
  name: Violetlabs Authentication
  slug: violetlabs-authentication
  summary_line: apiKey/oauth2 · 2 schemes
- kind: domain-security
  name: Violetlabs Domain Security
  slug: violetlabs-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: trust-center
  name: Violetlabs Trust Center
  slug: violetlabs-trust-center
  summary_line: SOC 2, HIPAA, FIPS 140
slug: violetlabs
tags:
- Company
- Hardware
- Engineering
- Manufacturing
- PLM
- ERP
- Data Integration
- Requirements Management
- Aerospace
- Defense
- MCP
- Systems Engineering
website: https://violetlabs.com
---
