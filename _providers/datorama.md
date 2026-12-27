---
access_model:
  confidence: high
  label: Paid, sales-assisted, API access separately entitled
  onboarding: unknown
  pricing: paid
  public: false
  source:
  - https://www.salesforce.com/marketing/analytics/pricing/
  - https://developers.datorama.com/docs/manage/introduction/
  - '{''url'': ''https://datorama.com'', ''status'': 301, ''note'': ''declared website redirects to https://www.salesforce.com/marketing/analytics/?redirect=datorama.com&bc=DB — a different registrable domain (datorama.com -> salesforce.com), possible rename or acquisition (probed 2026-09-03, roadmap#169)''}'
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
    cli: half
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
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
    operation_distinctiveness: na
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 10.0
  scored_at: '2026-12-26'
api_count: 2
apis:
- description: REST API to set up, manage and administer a Marketing Cloud Intelligence (Datorama) account — accounts, workspaces, users, permission sets, data streams, connectors, data source authentications, bucke
  name: Intelligence Platform API
  slug: intelligence-platform-api
- description: Synchronous JSON query API for reading harmonized Marketing Cloud Intelligence (Datorama) data out into any other platform, including all classifications and calculations. POST /v1/query and POST /v1/
  name: Intelligence Query API
  slug: intelligence-query-api
artifact_total: 10
common:
- group: company
  title: ''
  type: Website
  url: https://datorama.com
- group: other
  title: ''
  type: Product
  url: https://www.salesforce.com/marketing/analytics/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://developers.datorama.com/
- group: docs
  title: ''
  type: Documentation
  url: https://developers.datorama.com/docs/
- group: docs
  title: ''
  type: APIReference
  url: https://developers.datorama.com/docs/manage/reference/
- group: start
  title: ''
  type: GettingStarted
  url: https://developers.datorama.com/docs/build/apps/quick-start/
- group: operate
  title: ''
  type: Support
  url: https://help.salesforce.com/s/
- group: commercial
  title: ''
  type: Pricing
  url: https://www.salesforce.com/marketing/analytics/pricing/
- group: start
  title: ''
  type: Login
  url: https://platform.datorama.com/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.salesforce.com/company/legal/sfdc-website-terms-of-service/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.salesforce.com/company/legal/privacy/
- group: operate
  title: ''
  type: StatusPage
  url: https://status.salesforce.com/products/Datorama
- group: auth
  title: ''
  type: Security
  url: https://security.salesforce.com/responsible-disclosure-policy/
- group: auth
  title: ''
  type: Compliance
  url: https://compliance.salesforce.com/en/services/marketing-cloud-intelligence
- group: auth
  href: https://artifacts.apis.io/datorama/security/datorama-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/datorama-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/datorama/security/datorama-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/datorama-trust-center.yml
- group: commercial
  href: https://artifacts.apis.io/datorama/plans/datorama-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/datorama-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/datorama/rate-limits/datorama-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/datorama-rate-limits.yml
- group: auth
  href: https://artifacts.apis.io/datorama/authentication/datorama-authentication.yml
  title: ''
  type: Authentication
  url: authentication/datorama-authentication.yml
- group: design
  href: https://artifacts.apis.io/datorama/conventions/datorama-conventions.yml
  title: ''
  type: Conventions
  url: conventions/datorama-conventions.yml
- group: design
  href: https://artifacts.apis.io/datorama/errors/datorama-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/datorama-problem-types.yml
- group: design
  href: https://artifacts.apis.io/datorama/lifecycle/datorama-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/datorama-lifecycle.yml
- group: operate
  href: https://artifacts.apis.io/datorama/changelog/datorama-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/datorama-changelog.yml
- group: start
  href: https://artifacts.apis.io/datorama/sandbox/datorama-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/datorama-sandbox.yml
- group: design
  href: https://artifacts.apis.io/datorama/data-model/datorama-data-model.yml
  title: ''
  type: DataModel
  url: data-model/datorama-data-model.yml
- group: design
  href: https://artifacts.apis.io/datorama/conformance/datorama-conformance.yml
  title: ''
  type: Conformance
  url: conformance/datorama-conformance.yml
- group: build
  href: https://artifacts.apis.io/datorama/packages/datorama-packages.yml
  title: ''
  type: Packages
  url: packages/datorama-packages.yml
- group: build
  href: https://artifacts.apis.io/datorama/packages/datorama-packages.yml
  title: ''
  type: SDKs
  url: packages/datorama-packages.yml
- group: build
  href: https://artifacts.apis.io/datorama/cli/datorama-cli.yml
  title: ''
  type: CLI
  url: cli/datorama-cli.yml
- group: design
  href: https://artifacts.apis.io/datorama/components/datorama-components.yml
  title: ''
  type: Components
  url: components/datorama-components.yml
- group: agent
  href: https://artifacts.apis.io/datorama/mcp/datorama-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/datorama-mcp.yml
- group: agent
  href: https://artifacts.apis.io/datorama/llms/datorama-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/datorama-llms.txt
- group: auth
  href: https://artifacts.apis.io/datorama/security/datorama-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/datorama-domain-security.yml
- group: other
  href: https://artifacts.apis.io/datorama/privacy/datorama-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/datorama-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/datorama/compliance/datorama-compliance.yml
  title: ''
  type: Attestations
  url: compliance/datorama-compliance.yml
created: '2026-07-17'
description: 'Datorama was a cloud-based marketing intelligence and analytics platform founded in 2012 in Tel Aviv and New York. It unified marketing, advertising, and sales data from thousands of disparate sources into a single AI-powered reporting and dashboarding layer, using its "Genius" machine learning engine to automate data harmonization across ad, social, web, and CRM APIs. Salesforce acquired Datorama in August 2018 for a reported ~$800 million and rebranded it as Salesforce Marketing Cloud Intelligence. The marketing, pricing, legal, trust and support surfaces have moved to salesforce.com, but the developer surface is still live on the original domain: a Gatsby developer portal at developers.datorama.com documents an Intelligence Platform API and a synchronous Query API on https://api.datorama.com/v1, both authenticated with a per-user personal access token in an Authorization header, both rate limited per user (60 platform req/min, 200 query req/min, 20,000 calls/day UTC) with
  X-PlatformRateLimit-*, X-QueryRateLimit-* and X-DailyQuota-* response headers, plus an asynchronous Reporting API for large exports, a header-switched sandbox mode, an Apps JavaScript SDK and a `dato` CLI on npm, a custom-connector framework, and — new in July 2026 — a first-party MCP server (@datorama/mci-mcp-sdk) that proxies MCP JSON-RPC to a tenant /api/mcp endpoint using an OAuth2 service-account key. No OpenAPI, AsyncAPI, GraphQL SDL, llms.txt, /.well-known/ document or A2A agent card is published anywhere on the surface. This profile entered the API Evangelist network as a lightspeed-venture-partners portfolio lead.'
finops:
- has_sources: true
  method: derived
  name: Datorama Finops
  primary_unit: org
  service_category: ''
  slug: datorama-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/datorama.png
layout: provider
mcp_servers:
- description: Local (stdio) MCP server.
  name: Datorama MCP Server
  slug: mci-mcp
modified: '2026-08-12'
name: Datorama
nav: Providers
network: true
overview: 'Datorama is listed with 2 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Analytics, Marketing, Marketing Intelligence, and Advertising.


  Datorama''s developer surface includes documentation, API reference, getting-started guide, support, pricing, authentication, changelog, and 28 more developer resources.'
plans:
- name: Datorama Plans Pricing
  plan_count: 2
  slug: datorama-plans-pricing
random_paper: 1
rate_limits:
- limit_count: 3
  name: Datorama Rate Limits
  slug: datorama-rate-limits
score:
  band: developing
  composite: 51.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 3.08
      facet: regulatory
      mean: 15.1
      score: 35.6
      weight: 0.15
    base: 48.05
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 51.12
  coverage:
    artifact_dirs: 25
    catalog_earned: 60.0
    catalog_earned_first_party: 20.0
    catalog_gap: 55.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 80.9
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 76.7
    discoverability: 66.1
    operational_transparency: 59.5
  previous_composite: 51.1
  provenance:
    conformance: first-party
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 35.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/datorama/datorama-2026-07-25T211413.png
security:
- kind: authentication
  name: Datorama Authentication
  slug: datorama-authentication
  summary_line: apiKey/oauth2 · 3 schemes
- kind: domain-security
  name: Datorama Domain Security
  slug: datorama-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Datorama Vulnerability Disclosure
  slug: datorama-vulnerability-disclosure
  summary_line: Hackerone · security.txt · contact published
- kind: trust-center
  name: Datorama Trust Center
  slug: datorama-trust-center
  summary_line: SOC 2, SOC 3, C5 (ISAE 3000), UK Cyber Essentials, UK Cyber Essentials Plus, Spain ENS High, EU Processor Binding Corporate Rules
slug: datorama
tags:
- Company
- Analytics
- Marketing
- Marketing Intelligence
- Advertising
- Data
- Business Intelligence
- Reporting
- Salesforce
- Marketing Analytics
- Data Harmonization
- Dashboards
- MCP
website: https://datorama.com
---
