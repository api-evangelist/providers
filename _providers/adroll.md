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
    mcp_server: documented
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: documented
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
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 28.6
  scored_at: '2026-12-26'
api_count: 4
apis:
- description: REST API for managing AdRoll advertisers, campaigns, ads, audience segments, and reporting on the NextRoll platform. Supports OAuth 2.0 flows and Personal Access Tokens with the client API key sent as
  name: NextRoll API for AdRoll
  slug: nextroll-api
- description: GraphQL API for retrieving all AdRoll and AdRoll ABM reporting data in a single request — organization, advertisable, campaign, adgroup, ad, audience, email and automation metrics, plus conversions, r
  name: NextRoll GraphQL Reporting API
  slug: nextroll-graphql-reporting
- description: Remote Model Context Protocol server that exposes AdRoll and AdRoll ABM data and supported workflows to MCP-compatible AI clients including Claude, ChatGPT, Cursor, n8n and Microsoft Copilot Studio. L
  name: AdRoll MCP Server
  slug: nextroll-mcp
- description: Server-side event ingestion API for sending user events and conversions to AdRoll directly from your own servers, complementing the AdRoll pixel and mobile measurement partner integrations. Accepts ba
  name: NextRoll Server-to-Server (S2S) Event API
  slug: nextroll-s2s
artifact_total: 18
common:
- group: auth
  href: https://artifacts.apis.io/adroll/security/adroll-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/adroll-domain-security.yml
- group: company
  title: ''
  type: Blog
  url: https://www.nextroll.com/blog
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/adroll
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/adroll
- group: company
  title: ''
  type: Website
  url: https://www.adroll.com
- group: docs
  title: ''
  type: Documentation
  url: https://apidocs.nextroll.com
- group: commercial
  title: ''
  type: Pricing
  url: https://www.adroll.com/pricing
- group: start
  title: ''
  type: SignUp
  url: https://app.adroll.com/signup
- group: start
  title: ''
  type: Login
  url: https://app.adroll.com/login
- group: start
  title: ''
  type: DeveloperPortal
  url: https://developers.nextroll.com/
- group: docs
  title: ''
  type: APIReference
  url: https://apidocs.nextroll.com/crud-api/reference.html
- group: start
  title: ''
  type: GettingStarted
  url: https://apidocs.nextroll.com/guides/get-started.html
- group: operate
  title: ''
  type: Support
  url: https://apidocs.nextroll.com/support.html
- group: operate
  title: ''
  type: HelpCenter
  url: https://help.adroll.com/hc/en-us
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.nextroll.com/terms
- group: commercial
  title: ''
  type: TermsOfUse
  url: https://www.nextroll.com/terms/api
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.nextroll.com/privacy
- group: auth
  href: https://artifacts.apis.io/adroll/authentication/adroll-authentication.yml
  title: ''
  type: Authentication
  url: authentication/adroll-authentication.yml
- group: auth
  href: https://artifacts.apis.io/adroll/scopes/adroll-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/adroll-scopes.yml
- group: design
  href: https://artifacts.apis.io/adroll/conventions/adroll-conventions.yml
  title: ''
  type: Conventions
  url: conventions/adroll-conventions.yml
- group: design
  href: https://artifacts.apis.io/adroll/errors/adroll-error-codes.yml
  title: ''
  type: ErrorCatalog
  url: errors/adroll-error-codes.yml
- group: design
  href: https://artifacts.apis.io/adroll/data-model/adroll-data-model.yml
  title: ''
  type: DataModel
  url: data-model/adroll-data-model.yml
- group: design
  href: https://artifacts.apis.io/adroll/lifecycle/adroll-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/adroll-lifecycle.yml
- group: operate
  title: ''
  type: StatusPage
  url: https://status.nextroll.com
- group: operate
  href: https://artifacts.apis.io/adroll/lifecycle/adroll-lifecycle.yml
  title: ''
  type: Deprecation
  url: lifecycle/adroll-lifecycle.yml
- group: operate
  href: https://artifacts.apis.io/adroll/rate-limits/adroll-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/adroll-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/adroll/plans/adroll-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/adroll-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/adroll/conformance/adroll-conformance.yml
  title: ''
  type: Conformance
  url: conformance/adroll-conformance.yml
- group: auth
  title: ''
  type: Compliance
  url: https://security.nextroll.com/
- group: auth
  href: https://artifacts.apis.io/adroll/security/adroll-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/adroll-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/adroll/security/adroll-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/adroll-vulnerability-disclosure.yml
- group: auth
  title: ''
  type: Security
  url: https://security.nextroll.com/
- group: agent
  href: https://artifacts.apis.io/adroll/well-known/adroll-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/adroll-well-known.yml
- group: agent
  href: https://artifacts.apis.io/adroll/mcp/adroll-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/adroll-mcp.yml
- group: build
  href: https://artifacts.apis.io/adroll/mcp/adroll-tool-crosswalk.yml
  title: ''
  type: ToolCrosswalk
  url: mcp/adroll-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/adroll/llms/adroll-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/adroll-llms.txt
- group: agent
  href: https://artifacts.apis.io/adroll/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: start
  href: https://artifacts.apis.io/adroll/sandbox/adroll-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/adroll-sandbox.yml
- group: design
  href: https://artifacts.apis.io/adroll/components/adroll-components.yml
  title: ''
  type: Components
  url: components/adroll-components.yml
- group: build
  href: https://artifacts.apis.io/adroll/packages/adroll-packages.yml
  title: ''
  type: Packages
  url: packages/adroll-packages.yml
- group: commercial
  href: https://artifacts.apis.io/adroll/terms/adroll-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/adroll-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/adroll/privacy/adroll-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/adroll-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/adroll/compliance/adroll-compliance.yml
  title: ''
  type: Attestations
  url: compliance/adroll-compliance.yml
- group: other
  href: https://artifacts.apis.io/adroll/eligibility/adroll-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/adroll-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/adroll/ai-preferences/adroll-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/adroll-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/adroll/data-license/adroll-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/adroll-data-license.yml
created: '2026-05-11'
description: AdRoll is a display advertising and retargeting platform from NextRoll that helps direct-to-consumer brands run cross-channel display, social, and email campaigns from a single dashboard powered by the BidIQ machine learning bidder. The platform manages audience segmentation, creative serving, and attribution across the open web and major social networks. The NextRoll API for AdRoll exposes campaign, ad, audience, and reporting endpoints using OAuth 2.0 or Personal Access Token authentication.
finops:
- has_sources: true
  method: derived
  name: AdRoll Finops
  primary_unit: ''
  service_category: ''
  slug: adroll-finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/adroll.png
layout: provider
mcp_servers:
- description: Remote MCP server at services.adroll.com over HTTP requiring OAuth.
  name: AdRoll MCP Server
  slug: adroll
modified: '2026-08-13'
name: AdRoll
nav: Providers
network: true
overview: 'AdRoll is listed with 4 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Advertising, Display Advertising, Retargeting, Marketing, and AdTech.


  AdRoll''s developer surface includes engineering blog, documentation, pricing, signup flow, API reference, getting-started guide, support, and 39 more developer resources.'
plans:
- name: AdRoll Plans Pricing
  plan_count: 5
  slug: adroll-plans-pricing
random_paper: 38
rate_limits:
- limit_count: 3
  name: AdRoll Rate Limits
  slug: adroll-rate-limits
scopes:
- name: AdRoll Scopes
  scope_count: 2
  slug: adroll-scopes
  summary_line: 2 scopes · authorizationCode/implicit/password
score:
  band: developing
  composite: 51.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 4.45
      facet: regulatory
      mean: 15.1
      score: 44.8
      weight: 0.15
    base: 46.75
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 51.21
  coverage:
    artifact_dirs: 32
    catalog_earned: 64.0
    catalog_earned_first_party: 24.0
    catalog_gap: 51.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 83.0
    contract_governance: 18.2
    contract_quality: 7.8
    developer_ergonomics: 48.3
    discoverability: 80.0
    operational_transparency: 64.3
  previous_composite: 51.2
  provenance:
    conformance: first-party
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 44.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/adroll/adroll-2026-06-20T165128.png
security:
- kind: authentication
  name: AdRoll Authentication
  slug: adroll-authentication
  summary_line: oauth2/apiKey/http · 5 schemes
- kind: domain-security
  name: AdRoll Domain Security
  slug: adroll-domain-security
  summary_line: TLSv1.2 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: AdRoll Vulnerability Disclosure
  slug: adroll-vulnerability-disclosure
  summary_line: Hackerone · contact published
- kind: trust-center
  name: AdRoll Trust Center
  slug: adroll-trust-center
  summary_line: SOC 2, SOC 3, ISO 27001, PCI DSS, GDPR, CCPA
skill_count: 5
skills:
- name: adroll-get-oriented
  slug: adroll-get-oriented
  url: https://artifacts.apis.io/adroll/skills/adroll-get-oriented.md
- name: adroll-launch-retargeting-campaign
  slug: adroll-launch-retargeting-campaign
  url: https://artifacts.apis.io/adroll/skills/adroll-launch-retargeting-campaign.md
- name: adroll-manage-audiences
  slug: adroll-manage-audiences
  url: https://artifacts.apis.io/adroll/skills/adroll-manage-audiences.md
- name: adroll-report-campaign-performance
  slug: adroll-report-campaign-performance
  url: https://artifacts.apis.io/adroll/skills/adroll-report-campaign-performance.md
- name: adroll-send-server-side-conversions
  slug: adroll-send-server-side-conversions
  url: https://artifacts.apis.io/adroll/skills/adroll-send-server-side-conversions.md
slug: adroll
tags:
- Advertising
- Display Advertising
- Retargeting
- Marketing
- AdTech
- Programmatic
website: https://www.adroll.com
---
