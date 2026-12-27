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
  - rate-limits
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-ready
  band_gated_from: agent-native
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: served
    cli: false
    consent_identity: signal
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: verified
    event_surface_described: false
    idempotency: documented
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: verified
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: verified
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
  score: 54.7
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 21
  human_in_the_loop: 1
  name: Nstdata Agentic Access
  operation_count: 52
  slug: nstdata-io-agentic-access
  summary_line: 52 operations · 21 acting · 1 human-in-the-loop
api_count: 3
apis:
- description: Scrape a single page (synchronously or as an async task) or crawl a whole site and retrieve content as Markdown, HTML, JSON, screenshots or PDFs via POST /api/v1/crawl/scrape, GET /api/v1/crawl/scrape
  name: Nstdata Crawl API
  slug: nstdata-crawl-api
- description: Hosted Crawl MCP server reached over Streamable HTTP at https://mcp.nstdata.io/crawl so AI clients can use Crawl tools in a conversation; a local setup is also documented.
  name: Nstdata Crawl MCP Server
  slug: nstdata-crawl-mcp
- baseURL: https://api.nstdata.io
  baseurl_source: declared
  description: The Cloud Browser Developer API/Automation Access API from Nstdata, for cloud browser developer api/automation access.
  name: Nstdata Cloud Browser Developer API/Automation Access API
  slug: nstdata-io-cloud-browser-developer-api-automation-access-api
- baseURL: https://api.nstdata.io
  baseurl_source: declared
  description: The Cloud Browser Developer API/Configuration Details API from Nstdata, for cloud browser developer api/configuration details.
  name: Nstdata Cloud Browser Developer API/Configuration Details API
  slug: nstdata-io-cloud-browser-developer-api-configuration-details-api
- baseURL: https://api.nstdata.io
  baseurl_source: declared
  description: The Cloud Browser Developer API/Connection Credentials API from Nstdata, for cloud browser developer api/connection credentials.
  name: Nstdata Cloud Browser Developer API/Connection Credentials API
  slug: nstdata-io-cloud-browser-developer-api-connection-credentials-api
- baseURL: https://api.nstdata.io
  baseurl_source: declared
  description: The Cloud Browser Developer API/Session Configuration API from Nstdata, for cloud browser developer api/session configuration.
  name: Nstdata Cloud Browser Developer API/Session Configuration API
  slug: nstdata-io-cloud-browser-developer-api-session-configuration-api
- baseURL: https://api.nstdata.io
  baseurl_source: declared
  description: The Cloud Browser Developer API/Session Management API from Nstdata, for cloud browser developer api/session management.
  name: Nstdata Cloud Browser Developer API/Session Management API
  slug: nstdata-io-cloud-browser-developer-api-session-management-api
- baseURL: https://api.nstdata.io
  baseurl_source: declared
  description: The Cloud Browser Developer API/Usage and Costs API from Nstdata, for cloud browser developer api/usage and costs.
  name: Nstdata Cloud Browser Developer API/Usage and Costs API
  slug: nstdata-io-cloud-browser-developer-api-usage-and-costs-api
- baseURL: https://api.nstdata.io
  baseurl_source: declared
  description: The Nstdata Developer API/Account API from Nstdata, for nstdata developer api/account.
  name: Nstdata Nstdata Developer API/Account API
  slug: nstdata-io-nstdata-developer-api-account-api
- baseURL: https://api.nstdata.io
  baseurl_source: declared
  description: The Nstdata Developer API/Channels API from Nstdata, for nstdata developer api/channels.
  name: Nstdata Nstdata Developer API/Channels API
  slug: nstdata-io-nstdata-developer-api-channels-api
- baseURL: https://api.nstdata.io
  baseurl_source: declared
  description: The Nstdata Developer API/ISP and DC API from Nstdata, for nstdata developer api/isp and dc.
  name: Nstdata Nstdata Developer API/ISP and DC API
  slug: nstdata-io-nstdata-developer-api-isp-and-dc-api
- baseURL: https://api.nstdata.io
  baseurl_source: declared
  description: The Nstdata Developer API/Proxies API from Nstdata, for nstdata developer api/proxies.
  name: Nstdata Nstdata Developer API/Proxies API
  slug: nstdata-io-nstdata-developer-api-proxies-api
- baseURL: https://api.nstdata.io
  baseurl_source: declared
  description: The Nstdata Developer API/Regions API from Nstdata, for nstdata developer api/regions.
  name: Nstdata Nstdata Developer API/Regions API
  slug: nstdata-io-nstdata-developer-api-regions-api
- baseURL: https://api.nstdata.io
  baseurl_source: declared
  description: The Nstdata Resell API/Channels API from Nstdata, for nstdata resell api/channels.
  name: Nstdata Nstdata Resell API/Channels API
  slug: nstdata-io-nstdata-resell-api-channels-api
- baseURL: https://api.nstdata.io
  baseurl_source: declared
  description: The Nstdata Resell API/IP Orders API from Nstdata, for nstdata resell api/ip orders.
  name: Nstdata Nstdata Resell API/IP Orders API
  slug: nstdata-io-nstdata-resell-api-ip-orders-api
- baseURL: https://api.nstdata.io
  baseurl_source: declared
  description: The Nstdata Resell API/IP Products API from Nstdata, for nstdata resell api/ip products.
  name: Nstdata Nstdata Resell API/IP Products API
  slug: nstdata-io-nstdata-resell-api-ip-products-api
- baseURL: https://api.nstdata.io
  baseurl_source: declared
  description: The Nstdata Resell API/Proxies API from Nstdata, for nstdata resell api/proxies.
  name: Nstdata Nstdata Resell API/Proxies API
  slug: nstdata-io-nstdata-resell-api-proxies-api
- baseURL: https://api.nstdata.io
  baseurl_source: declared
  description: The Nstdata Resell API/Regions API from Nstdata, for nstdata resell api/regions.
  name: Nstdata Nstdata Resell API/Regions API
  slug: nstdata-io-nstdata-resell-api-regions-api
- baseURL: https://api.nstdata.io
  baseurl_source: declared
  description: The Nstdata Resell API/Zones API from Nstdata, for nstdata resell api/zones.
  name: Nstdata Nstdata Resell API/Zones API
  slug: nstdata-io-nstdata-resell-api-zones-api
artifact_total: 49
common:
- group: agent
  href: https://artifacts.apis.io/nstdata-io/agentic-access/nstdata-io-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/nstdata-io-agentic-access.yml
- group: operate
  href: https://artifacts.apis.io/nstdata-io/rate-limits/nstdata-io-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/nstdata-io-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/nstdata-io/plans/nstdata-io-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/nstdata-io-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/nstdata-io/rules/nstdata-io-rules.yml
  title: ''
  type: Spectral
  url: rules/nstdata-io-rules.yml
- group: design
  href: https://artifacts.apis.io/nstdata-io/json-ld/nstdata-io-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/nstdata-io-context.jsonld
- group: design
  href: https://artifacts.apis.io/nstdata-io/vocabulary/nstdata-io-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/nstdata-io-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/nstdata-io/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/nstdata-io/data-model/nstdata-io-data-model.yml
  title: ''
  type: DataModel
  url: data-model/nstdata-io-data-model.yml
- group: operate
  href: https://artifacts.apis.io/nstdata-io/changelog/nstdata-io-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/nstdata-io-changelog.yml
- group: design
  href: https://artifacts.apis.io/nstdata-io/conventions/nstdata-io-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/nstdata-io-conventions.yml
- group: design
  href: https://artifacts.apis.io/nstdata-io/conventions/nstdata-io-conventions.yml
  title: ''
  type: Conventions
  url: conventions/nstdata-io-conventions.yml
- group: operate
  href: https://artifacts.apis.io/nstdata-io/lifecycle/nstdata-io-lifecycle.yml
  title: ''
  type: Deprecation
  url: lifecycle/nstdata-io-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/nstdata-io/lifecycle/nstdata-io-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/nstdata-io-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/nstdata-io/errors/nstdata-io-error-codes.yml
  title: ''
  type: ErrorCatalog
  url: errors/nstdata-io-error-codes.yml
- group: design
  href: https://artifacts.apis.io/nstdata-io/errors/nstdata-io-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/nstdata-io-problem-types.yml
- group: design
  href: https://artifacts.apis.io/nstdata-io/conformance/nstdata-io-conformance.yml
  title: ''
  type: Conformance
  url: conformance/nstdata-io-conformance.yml
- group: other
  href: https://artifacts.apis.io/nstdata-io/overlays/nstdata-io-cloud-browser-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/nstdata-io-cloud-browser-overlay.yaml
- group: agent
  href: https://artifacts.apis.io/nstdata-io/llms/nstdata-io-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/nstdata-io-llms.txt
- group: agent
  href: https://artifacts.apis.io/nstdata-io/llms/nstdata-io-apidocs-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/nstdata-io-apidocs-llms.txt
- group: build
  href: https://artifacts.apis.io/nstdata-io/mcp/nstdata-io-tool-crosswalk.yml
  title: ''
  type: X-ToolCrosswalk
  url: mcp/nstdata-io-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/nstdata-io/mcp/nstdata-io-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/nstdata-io-mcp.yml
- group: agent
  href: https://artifacts.apis.io/nstdata-io/well-known/nstdata-io-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/nstdata-io-well-known.yml
- group: other
  href: https://artifacts.apis.io/nstdata-io/hosts/nstdata-io-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/nstdata-io-hosts.yml
- group: build
  href: https://artifacts.apis.io/nstdata-io/integrations/nstdata-io-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/nstdata-io-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/nstdata-io/vendors/nstdata-io-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/nstdata-io-vendors.yml
- group: build
  href: https://artifacts.apis.io/nstdata-io/packages/nstdata-io-packages.yml
  title: ''
  type: SDKs
  url: packages/nstdata-io-packages.yml
- group: build
  href: https://artifacts.apis.io/nstdata-io/packages/nstdata-io-packages.yml
  title: ''
  type: Packages
  url: packages/nstdata-io-packages.yml
- group: auth
  href: https://artifacts.apis.io/nstdata-io/authentication/nstdata-io-authentication.yml
  title: ''
  type: Authentication
  url: authentication/nstdata-io-authentication.yml
- group: auth
  href: https://artifacts.apis.io/nstdata-io/security/nstdata-io-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/nstdata-io-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://nstdata.io/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.nstdata.io/
- group: docs
  title: ''
  type: APIReference
  url: https://apidocs.nstdata.io/
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.nstdata.io/docs/quick-start/overview
- group: commercial
  title: ''
  type: Pricing
  url: https://nstdata.io/pricing/crawl
- group: company
  title: ''
  type: Blog
  url: https://nstdata.io/blog
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/nstdata-ai
- group: start
  title: ''
  type: SignUp
  url: https://app.nstdata.io/auth/register
- group: operate
  title: ''
  type: Support
  url: https://discord.com/invite/eyeHyZSq6q
- group: commercial
  title: ''
  type: TermsOfService
  url: https://nstdata.io/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://nstdata.io/privacy
created: '2026-12-25'
description: Nstdata (formerly Nstproxy, operated by NST LABS TECH LTD) is a web data infrastructure platform combining a Global Proxy network (residential, ISP, datacenter, mobile and IPv6 proxies), Nstdata Crawl, an AI web crawler API that scrapes and crawls websites into structured Markdown, HTML, JSON and metadata with JavaScript rendering for AI agents and LLM-ready datasets, a Cloud Browser, and a Proxy Manager for traffic control. It serves scraping, automation, price monitoring, SEO, ad verification and AI data collection workflows.
image: https://www.nstdata.io/img/nstdata-social-share.png
json_schemas:
- name: APIIpOrderCreateDto
  property_count: 3
  slug: nstdata-io-apiip-order-create-dto
- name: BrowserConfigurationResponseDto
  property_count: 4
  slug: nstdata-io-browser-configuration-response-dto
- name: BrowserCostsBatchDto
  property_count: 1
  slug: nstdata-io-browser-costs-batch-dto
- name: BrowserCostsBatchResponseDto
  property_count: 4
  slug: nstdata-io-browser-costs-batch-response-dto
- name: BrowserEstimateDto
  property_count: 2
  slug: nstdata-io-browser-estimate-dto
- name: BrowserHistoryStatisticsResponseDto
  property_count: 4
  slug: nstdata-io-browser-history-statistics-response-dto
- name: Channel
  property_count: 22
  slug: nstdata-io-channel
- name: ChannelStatistics
  property_count: 5
  slug: nstdata-io-channel-statistics
- name: CreateBrowserDto
  property_count: 14
  slug: nstdata-io-create-browser-dto
- name: CreateIpOrderResponse
  property_count: 10
  slug: nstdata-io-create-ip-order-response
- name: CreateUserChannelDto
  property_count: 10
  slug: nstdata-io-create-user-channel-dto
- name: IpOrder
  property_count: 12
  slug: nstdata-io-ip-order
- name: IpOrderUpdateDto
  property_count: 1
  slug: nstdata-io-ip-order-update-dto
- name: IpProduct
  property_count: 14
  slug: nstdata-io-ip-product
- name: JsonValue
  property_count: 0
  slug: nstdata-io-json-value
- name: SuccessEnvelopeDto
  property_count: 3
  slug: nstdata-io-success-envelope-dto
- name: UpdateUserChannelDto
  property_count: 8
  slug: nstdata-io-update-user-channel-dto
- name: Zone
  property_count: 10
  slug: nstdata-io-zone
jsonld:
- class_count: 91
  name: Nstdata Io Context
  property_count: 219
  slug: nstdata-io-context
layout: provider
mcp_servers:
- description: Remote MCP server at mcp.nstdata.io over streamable HTTP requiring OAuth; 8 tools listed.
  name: Nstdata MCP Server
  slug: nstdata-hosted
modified: '2026-12-25'
name: Nstdata
nav: Providers
network: true
overview: 'Nstdata publishes 3 API contracts, indexed on the [APIs.io](https://apis.io/) network as 19 APIs, including Cloud Browser Developer API/Automation Access API, Cloud Browser Developer API/Configuration Details API, Cloud Browser Developer API/Connection Credentials API, and 16 more. Tagged areas include Company, Web Scraping, Web Crawling, Proxies, and Ai Data.


  The Nstdata catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Nstdata''s developer surface includes changelog, authentication, documentation, API reference, getting-started guide, pricing, engineering blog, and 33 more developer resources.'
plans:
- name: Nstdata Plans Pricing
  plan_count: 5
  slug: nstdata-io-plans-pricing
random_paper: 12
rate_limits:
- limit_count: 4
  name: Nstdata Rate Limits
  slug: nstdata-io-rate-limits
rules:
- authorship: generated
  effective_rule_count: 94
  extends:
  - spectral:oas
  name: Nstdata API Rules
  rule_count: 53
  severity_counts:
    error: 45
    hint: 0
    info: 3
    warn: 5
  slug: nstdata-io-rules
score:
  band: strong
  composite: 58.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.49
      facet: regulatory
      mean: 15.1
      score: 18.4
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 58.89
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 58.68
  coverage:
    artifact_dirs: 30
    catalog_earned: 89.8
    catalog_earned_first_party: 24.0
    catalog_gap: 25.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 61.7
    contract_governance: 22.0
    contract_quality: 71.0
    developer_ergonomics: 55.2
    discoverability: 80.0
    operational_transparency: 54.8
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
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
    score: 18.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: true
    score: 0.0
security:
- kind: authentication
  name: Nstdata Authentication
  slug: nstdata-io-authentication
  summary_line: apikey/bearer/jwt · 3 schemes
- kind: domain-security
  name: Nstdata Domain Security
  slug: nstdata-io-domain-security
  summary_line: TLSv1.3 · HSTS
skill_count: 4
skills:
- name: nstdata-io-check-account-and-plans
  slug: nstdata-io-check-account-and-plans
  url: https://artifacts.apis.io/nstdata-io/skills/nstdata-io-check-account-and-plans.md
- name: nstdata-io-generate-proxy-urls
  slug: nstdata-io-generate-proxy-urls
  url: https://artifacts.apis.io/nstdata-io/skills/nstdata-io-generate-proxy-urls.md
- name: nstdata-io-manage-ip-orders
  slug: nstdata-io-manage-ip-orders
  url: https://artifacts.apis.io/nstdata-io/skills/nstdata-io-manage-ip-orders.md
- name: nstdata-io-run-cloud-browser-session
  slug: nstdata-io-run-cloud-browser-session
  url: https://artifacts.apis.io/nstdata-io/skills/nstdata-io-run-cloud-browser-session.md
slug: nstdata-io
tags:
- Company
- Web Scraping
- Web Crawling
- Proxies
- Ai Data
- LLM
- Data Extraction
- MCP
website: https://nstdata.io/
---
