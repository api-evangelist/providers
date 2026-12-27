---
access_model:
  confidence: high
  label: Contact Sales
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - https://www.channel99.com/company/request-demo
  - https://support.channel99.com/hc/en-us/articles/49766041989787-Channel99-Reporting-API-Developer-Guide
  trial: false
  try_now: false
agent_readiness:
  band: agent-ready
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: false
    agentic_commerce: false
    auth_clarity: bearer
    cli: na
    consent_identity: deployed
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: verified
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: documented
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: na
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: false
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: verified
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 35.2
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: First-party remote Model Context Protocol server that exposes Channel99 marketing intelligence - visits, pixel impressions, vendor and channel scores, audiences, account identity and pipeline influenc
  name: Channel99 MCP Server
  slug: channel99-mcp-server
- baseURL: https://pulsar.channel99.com
  baseurl_source: declared
  description: Ad account dimension records — `GET /dimensions/ad-accounts`
  name: Channel99 Ad Accounts API
  slug: channel99-ad-accounts-api
- baseURL: https://pulsar.channel99.com
  baseurl_source: declared
  description: Ad campaign group dimension records — `GET /dimensions/ad-campaign-groups`
  name: Channel99 Ad Campaign Groups API
  slug: channel99-ad-campaign-groups-api
- baseURL: https://pulsar.channel99.com
  baseurl_source: declared
  description: Ad campaign dimension records — `GET /dimensions/ad-campaigns`
  name: Channel99 Ad Campaigns API
  slug: channel99-ad-campaigns-api
- baseURL: https://pulsar.channel99.com
  baseurl_source: declared
  description: Ad group dimension records — `GET /dimensions/ad-groups`
  name: Channel99 Ad Groups API
  slug: channel99-ad-groups-api
- baseURL: https://pulsar.channel99.com
  baseurl_source: declared
  description: Ad unit dimension records — `GET /dimensions/ad-units`
  name: Channel99 Ad Units API
  slug: channel99-ad-units-api
- baseURL: https://pulsar.channel99.com
  baseurl_source: declared
  description: Ad dimension records — `GET /dimensions/ads`
  name: Channel99 Ads API
  slug: channel99-ads-api
- baseURL: https://pulsar.channel99.com
  baseurl_source: declared
  description: Audience dimension records — `GET /dimensions/audiences`
  name: Channel99 Audiences API
  slug: channel99-audiences-api
- baseURL: https://pulsar.channel99.com
  baseurl_source: declared
  description: Token issuance — `POST /auth/token`
  name: Channel99 Auth API
  slug: channel99-auth-api
- baseURL: https://pulsar.channel99.com
  baseurl_source: declared
  description: Channel dimension records — `GET /dimensions/channels`
  name: Channel99 Channels API
  slug: channel99-channels-api
- baseURL: https://pulsar.channel99.com
  baseurl_source: declared
  description: Company dimension records — `GET /dimensions/companies`
  name: Channel99 Companies API
  slug: channel99-companies-api
- baseURL: https://pulsar.channel99.com
  baseurl_source: declared
  description: Service health check
  name: Channel99 Health API
  slug: channel99-health-api
- baseURL: https://pulsar.channel99.com
  baseurl_source: declared
  description: Ad impression events — `GET /events/impressions`
  name: Channel99 Impressions API
  slug: channel99-impressions-api
- baseURL: https://pulsar.channel99.com
  baseurl_source: declared
  description: Buyer intent signal events — `GET /events/intents`
  name: Channel99 Intents API
  slug: channel99-intents-api
- baseURL: https://pulsar.channel99.com
  baseurl_source: declared
  description: Company information lookup by IP address — `GET /ip/{ipAddress}`
  name: Channel99 IP Lookup API
  slug: channel99-ip-lookup-api
- baseURL: https://pulsar.channel99.com
  baseurl_source: declared
  description: Website pageview events — `GET /events/pageviews`
  name: Channel99 Pageviews API
  slug: channel99-pageviews-api
- baseURL: https://pulsar.channel99.com
  baseurl_source: declared
  description: Vendor dimension records — `GET /dimensions/vendors`
  name: Channel99 Vendors API
  slug: channel99-vendors-api
- baseURL: https://pulsar.channel99.com
  baseurl_source: declared
  description: Website visit events — `GET /events/visits`
  name: Channel99 Visits API
  slug: channel99-visits-api
artifact_total: 29
collections:
- collection_type: open
  name: Pulsar API
  slug: open-channel99-pulsar
common:
- group: other
  href: https://artifacts.apis.io/channel99/capabilities/channel99-capability-edges.yml
  title: Channel99 Business Capability Map
  type: CapabilityMap
  url: capabilities/channel99-capability-edges.yml
- group: auth
  href: https://artifacts.apis.io/channel99/authentication/channel99-authentication.yml
  title: ''
  type: Authentication
  url: authentication/channel99-authentication.yml
- group: company
  title: ''
  type: Website
  url: https://channel99.com
- group: docs
  title: ''
  type: Documentation
  url: https://support.channel99.com/hc/en-us
- group: docs
  title: ''
  type: APIReference
  url: https://pulsar.channel99.com/docs/#/
- group: operate
  title: ''
  type: Support
  url: https://support.channel99.com/hc/en-us
- group: start
  title: ''
  type: GettingStarted
  url: https://www.channel99.com/articles/getting-started
- group: company
  title: ''
  type: Blog
  url: https://www.channel99.com/resources
- group: start
  title: ''
  type: SignUp
  url: https://app.channel99.com/sign-up
- group: start
  title: ''
  type: Login
  url: https://app.channel99.com/sign-in
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.channel99.com/terms-of-service
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.channel99.com/company/privacy
- group: agent
  href: https://artifacts.apis.io/channel99/llms/channel99-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/channel99-llms.txt
- group: auth
  href: https://artifacts.apis.io/channel99/security/channel99-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/channel99-domain-security.yml
- group: docs
  href: https://artifacts.apis.io/channel99/openapi/_original/channel99-pulsar-openapi.json
  title: ''
  type: OpenAPI
  url: openapi/_original/channel99-pulsar-openapi.json
- group: other
  href: https://artifacts.apis.io/channel99/overlays/channel99-pulsar-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/channel99-pulsar-overlay.yaml
- group: design
  href: https://artifacts.apis.io/channel99/conventions/channel99-conventions.yml
  title: ''
  type: Conventions
  url: conventions/channel99-conventions.yml
- group: design
  href: https://artifacts.apis.io/channel99/data-model/channel99-data-model.yml
  title: ''
  type: DataModel
  url: data-model/channel99-data-model.yml
- group: design
  href: https://artifacts.apis.io/channel99/errors/channel99-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/channel99-problem-types.yml
- group: operate
  href: https://artifacts.apis.io/channel99/rate-limits/channel99-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/channel99-rate-limits.yml
- group: auth
  href: https://artifacts.apis.io/channel99/scopes/channel99-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/channel99-scopes.yml
- group: design
  href: https://artifacts.apis.io/channel99/conformance/channel99-conformance.yml
  title: ''
  type: Conformance
  url: conformance/channel99-conformance.yml
- group: design
  href: https://artifacts.apis.io/channel99/lifecycle/channel99-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/channel99-lifecycle.yml
- group: operate
  title: ''
  type: StatusPage
  url: https://channel99.freshstatus.io/
- group: operate
  href: https://artifacts.apis.io/channel99/changelog/channel99-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/channel99-changelog.yml
- group: commercial
  href: https://artifacts.apis.io/channel99/plans/channel99-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/channel99-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/channel99/components/channel99-components.yml
  title: ''
  type: Components
  url: components/channel99-components.yml
- group: agent
  href: https://artifacts.apis.io/channel99/well-known/channel99-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/channel99-well-known.yml
- group: agent
  href: https://artifacts.apis.io/channel99/mcp/channel99-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/channel99-mcp.yml
- group: build
  href: https://artifacts.apis.io/channel99/mcp/channel99-tool-crosswalk.yml
  title: ''
  type: ToolCrosswalk
  url: mcp/channel99-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/channel99/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: other
  href: https://artifacts.apis.io/channel99/privacy/channel99-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/channel99-privacy-policy.yml
- group: commercial
  href: https://artifacts.apis.io/channel99/terms/channel99-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/channel99-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/channel99/eligibility/channel99-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/channel99-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/channel99/ai-preferences/channel99-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/channel99-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/channel99/data-license/channel99-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/channel99-data-license.yml
created: '2026-07-17'
description: Channel99 is a B2B marketing performance and attribution platform founded by Demandbase creator Chris Golec. It uses AI and first-party account identification to unify cross-channel marketing results, verify B2B ad delivery, reveal the "dark funnel" and view-through traffic, and benchmark vendor and channel performance against the industry, then recommend budget and campaign changes that grow pipeline while reducing wasted spend. Marketing and RevOps teams export unified performance data into data warehouses (Snowflake), CDPs, and BI tools, and activate intent-based audiences. Developers reach the same data through the Pulsar Reporting API, a documented OAuth-issued M2M REST surface of visit, pageview, impression and intent facts with cursor pagination, and through a first-party read-only MCP server that connects Channel99 marketing intelligence to ChatGPT and Claude. Backed by Norwest Venture Partners, Jackson Square Ventures, Industry Ventures, Ridge Ventures, Geek Ventures,
  and Marin-Sonoma Impact Ventures.
finops:
- has_sources: true
  method: derived
  name: Channel99 Finops
  primary_unit: ''
  service_category: ''
  slug: channel99-finops
  template: true
image: https://framerusercontent.com/images/dSAqQ1GEpOzYDyupOzsHlZaB9g.png
layout: provider
mcp_servers:
- description: Channel99 operates a first-party, remote Model Context Protocol server that exposes its B2B marketing performance data - website visits, pixel impressions, vendor and channel scores, audiences, accoun
  name: Channel99 MCP Server
  slug: channel99-mcp-server
modified: '2026-09-16'
name: Channel99
nav: Providers
network: true
overview: 'Channel99 publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 18 APIs, including Ad Accounts API, Ad Campaign Groups API, Ad Campaigns API, and 15 more. Tagged areas include Company, Marketing, Analytics, Attribution, and B2B.


  The Channel99 catalog on APIs.io includes 1 Spectral governance ruleset.


  Channel99''s developer surface includes authentication, documentation, API reference, support, getting-started guide, engineering blog, signup flow, and 29 more developer resources.'
plans:
- name: Channel99 Plans Pricing
  plan_count: 0
  slug: channel99-plans-pricing
random_paper: 3
rate_limits:
- limit_count: 4
  name: Channel99 Rate Limits
  slug: channel99-rate-limits
rules:
- authorship: generated
  effective_rule_count: 98
  extends:
  - spectral:oas
  name: Channel99 API Rules
  rule_count: 57
  severity_counts:
    error: 48
    hint: 0
    info: 3
    warn: 6
  slug: channel99-rules
score:
  band: developing
  composite: 45.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.8
      facet: regulatory
      mean: 15.1
      score: 27.1
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 44.72
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 45.81
  coverage:
    artifact_dirs: 38
    catalog_earned: 53.5
    catalog_earned_first_party: 12.0
    catalog_gap: 61.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 31.9
    contract_governance: 18.2
    contract_quality: 47.6
    developer_ergonomics: 48.3
    discoverability: 71.7
    operational_transparency: 57.1
  previous_composite: 45.8
  provenance:
    conformance: derived
    contracts:
      callable: 0.0
      derived: 0
      marker_coverage: 0.0
      total: 17
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 27.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/channel99/channel99-2026-07-25T205041.png
security:
- kind: authentication
  name: Channel99 Authentication
  slug: channel99-authentication
  summary_line: apiKey/http/oauth2/openIdConnect · 4 schemes
- kind: domain-security
  name: Channel99 Domain Security
  slug: channel99-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 3
skills:
- name: channel99-export-visit-events
  slug: channel99-export-visit-events
  url: https://artifacts.apis.io/channel99/skills/channel99-export-visit-events.md
- name: channel99-resolve-company-by-ip
  slug: channel99-resolve-company-by-ip
  url: https://artifacts.apis.io/channel99/skills/channel99-resolve-company-by-ip.md
- name: channel99-vendor-impression-analysis
  slug: channel99-vendor-impression-analysis
  url: https://artifacts.apis.io/channel99/skills/channel99-vendor-impression-analysis.md
slug: channel99
tags:
- Company
- Marketing
- Analytics
- Attribution
- B2B
- Advertising
- Marketing Technology
- Artificial Intelligence
- Account Based Marketing
- Reporting
- MCP
- Intent Data
- Account Identification
- Data Export
website: https://channel99.com
---
