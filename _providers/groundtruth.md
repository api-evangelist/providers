---
access_model:
  confidence: high
  label: Credentials issued on request
  onboarding: approval
  pricing: enterprise
  public: false
  source:
  - https://api-docs.groundtruth.com/welcome-824669m0
  - https://help.groundtruth.com/hc/en-us/articles/4402393255315-Can-I-set-up-external-reporting-API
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
    cli: na
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: verified
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: documented
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: partial
    operation_distinctiveness: mostly
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: partial
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 48.8
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 60
  human_in_the_loop: 0
  name: GroundTruth Agentic Access
  operation_count: 386
  slug: groundtruth-agentic-access
  summary_line: 386 operations · 60 acting
api_count: 3
apis:
- description: Model Context Protocol endpoint served on the GroundTruth developer documentation host. It answers MCP JSON-RPC on /mcp but returns error -32001 "Authorization required" to anonymous initialize and to
  name: GroundTruth Documentation MCP Server
  slug: groundtruth-documentation-mcp-server
- baseURL: https://api-public.groundtruth.com
  baseurl_source: declared
  description: The Accounts API from GroundTruth — 6 operation(s) for accounts.
  name: GroundTruth Accounts API
  slug: groundtruth-accounts-api
- baseURL: https://api-public.groundtruth.com
  baseurl_source: declared
  description: The Ad Groups API from GroundTruth — 6 operation(s) for ad groups.
  name: GroundTruth Ad Groups API
  slug: groundtruth-ad-groups-api
- baseURL: https://api-public.groundtruth.com
  baseurl_source: declared
  description: The Audiences API from GroundTruth — 2 operation(s) for audiences.
  name: GroundTruth Audiences API
  slug: groundtruth-audiences-api
- baseURL: https://api-public.groundtruth.com
  baseurl_source: declared
  description: The Campaigns API from GroundTruth — 6 operation(s) for campaigns.
  name: GroundTruth Campaigns API
  slug: groundtruth-campaigns-api
- baseURL: https://api-public.groundtruth.com
  baseurl_source: declared
  description: The Creative Assets API from GroundTruth — 2 operation(s) for creative assets.
  name: GroundTruth Creative Assets API
  slug: groundtruth-creative-assets-api
- baseURL: https://api-public.groundtruth.com
  baseurl_source: declared
  description: The Creatives API from GroundTruth — 5 operation(s) for creatives.
  name: GroundTruth Creatives API
  slug: groundtruth-creatives-api
- baseURL: https://api-public.groundtruth.com
  baseurl_source: declared
  description: Demand API documentation
  name: GroundTruth Demand API
  slug: groundtruth-demand-api
- baseURL: https://api-public.groundtruth.com
  baseurl_source: declared
  description: The Direct Mail API from GroundTruth — 1 operation(s) for direct mail.
  name: GroundTruth Direct Mail API
  slug: groundtruth-direct-mail-api
- baseURL: https://api-public.groundtruth.com
  baseurl_source: declared
  description: The Health API from GroundTruth — 1 operation(s) for health.
  name: GroundTruth Health API
  slug: groundtruth-health-api
- baseURL: https://api-public.groundtruth.com
  baseurl_source: declared
  description: The Jobs API from GroundTruth — 9 operation(s) for jobs.
  name: GroundTruth Jobs API
  slug: groundtruth-jobs-api
- baseURL: https://api-public.groundtruth.com
  baseurl_source: declared
  description: The Miscellaneous API from GroundTruth — 1 operation(s) for miscellaneous.
  name: GroundTruth Miscellaneous API
  slug: groundtruth-miscellaneous-api
- baseURL: https://api-public.groundtruth.com
  baseurl_source: declared
  description: The Organizations API from GroundTruth — 2 operation(s) for organizations.
  name: GroundTruth Organizations API
  slug: groundtruth-organizations-api
- baseURL: https://api-public.groundtruth.com
  baseurl_source: declared
  description: The Reporting API from GroundTruth — 160 operation(s) for reporting.
  name: GroundTruth Reporting API
  slug: groundtruth-reporting-api
- baseURL: https://api-public.groundtruth.com
  baseurl_source: declared
  description: The Search API from GroundTruth — 18 operation(s) for search.
  name: GroundTruth Search API
  slug: groundtruth-search-api
- baseURL: https://api-public.groundtruth.com
  baseurl_source: declared
  description: The Static API from GroundTruth — 12 operation(s) for static.
  name: GroundTruth Static API
  slug: groundtruth-static-api
- baseURL: https://api-public.groundtruth.com
  baseurl_source: declared
  description: The Tenants API from GroundTruth — 1 operation(s) for tenants.
  name: GroundTruth Tenants API
  slug: groundtruth-tenants-api
- baseURL: https://api-public.groundtruth.com
  baseurl_source: declared
  description: The Upload API from GroundTruth — 1 operation(s) for upload.
  name: GroundTruth Upload API
  slug: groundtruth-upload-api
- baseURL: https://api-public.groundtruth.com
  baseurl_source: declared
  description: The Users API from GroundTruth — 4 operation(s) for users.
  name: GroundTruth Users API
  slug: groundtruth-users-api
- baseURL: https://docs.groundtruth.com/mcp
  baseurl_source: declared
  description: The Location Groups API from GroundTruth — 20 operation(s) for location groups.
  name: GroundTruth Location Groups API
  slug: groundtruth-location-groups-api
- baseURL: https://docs.groundtruth.com/mcp
  baseurl_source: declared
  description: The POIs API from GroundTruth — 1 operation(s) for pois.
  name: GroundTruth POIs API
  slug: groundtruth-pois-api
artifact_total: 35
collections:
- collection_type: open
  name: Ads Manager API
  slug: open-groundtruth-ads-manager
- collection_type: open
  name: Groundtruth Reporting API
  slug: open-groundtruth-reporting
common:
- group: company
  title: ''
  type: BlogRSS
  url: https://www.groundtruth.com/feed/
- group: other
  href: https://artifacts.apis.io/groundtruth/capabilities/groundtruth-capability-edges.yml
  title: GroundTruth Business Capability Map
  type: CapabilityMap
  url: capabilities/groundtruth-capability-edges.yml
- group: auth
  href: https://artifacts.apis.io/groundtruth/security/groundtruth-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/groundtruth-domain-security.yml
- group: agent
  href: https://artifacts.apis.io/groundtruth/well-known/groundtruth-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/groundtruth-well-known.yml
- group: company
  title: ''
  type: Website
  url: https://www.groundtruth.com
- group: start
  title: ''
  type: DeveloperPortal
  url: https://docs.groundtruth.com/
- group: docs
  title: ''
  type: Documentation
  url: https://api-docs.groundtruth.com/
- group: docs
  title: ''
  type: APIReference
  url: https://api-docs.groundtruth.com/
- group: start
  title: ''
  type: SignUp
  url: https://ads.groundtruth.com/login?sign_up=1
- group: start
  title: ''
  type: Login
  url: https://ads.groundtruth.com/login
- group: company
  title: ''
  type: Blog
  url: https://www.groundtruth.com/insight/category/blog/
- group: operate
  title: ''
  type: Support
  url: https://help.groundtruth.com/hc/en-us
- group: operate
  title: ''
  type: HelpCenter
  url: https://help.groundtruth.com/hc/en-us
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.groundtruth.com/terms-of-use/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.groundtruth.com/privacy-policy/
- group: start
  title: ''
  type: GettingStarted
  url: https://www.groundtruth.com/get-started/
- group: auth
  href: https://artifacts.apis.io/groundtruth/authentication/groundtruth-authentication.yml
  title: ''
  type: Authentication
  url: authentication/groundtruth-authentication.yml
- group: design
  href: https://artifacts.apis.io/groundtruth/conventions/groundtruth-conventions.yml
  title: ''
  type: Conventions
  url: conventions/groundtruth-conventions.yml
- group: design
  href: https://artifacts.apis.io/groundtruth/errors/groundtruth-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/groundtruth-problem-types.yml
- group: design
  href: https://artifacts.apis.io/groundtruth/data-model/groundtruth-data-model.yml
  title: ''
  type: DataModel
  url: data-model/groundtruth-data-model.yml
- group: design
  href: https://artifacts.apis.io/groundtruth/lifecycle/groundtruth-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/groundtruth-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/groundtruth/conformance/groundtruth-conformance.yml
  title: ''
  type: Conformance
  url: conformance/groundtruth-conformance.yml
- group: operate
  href: https://artifacts.apis.io/groundtruth/rate-limits/groundtruth-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/groundtruth-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/groundtruth/plans/groundtruth-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/groundtruth-plans-pricing.yml
- group: build
  href: https://artifacts.apis.io/groundtruth/packages/groundtruth-packages.yml
  title: ''
  type: Packages
  url: packages/groundtruth-packages.yml
- group: agent
  href: https://artifacts.apis.io/groundtruth/llms/groundtruth-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/groundtruth-llms.txt
- group: agent
  href: https://artifacts.apis.io/groundtruth/mcp/groundtruth-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/groundtruth-mcp.yml
- group: agent
  href: https://artifacts.apis.io/groundtruth/agentic-access/groundtruth-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/groundtruth-agentic-access.yml
- group: agent
  href: https://artifacts.apis.io/groundtruth/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: other
  href: https://artifacts.apis.io/groundtruth/overlays/groundtruth-ads-manager-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/groundtruth-ads-manager-overlay.yaml
- group: other
  href: https://artifacts.apis.io/groundtruth/overlays/groundtruth-reporting-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/groundtruth-reporting-overlay.yaml
- group: commercial
  href: https://artifacts.apis.io/groundtruth/terms/groundtruth-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/groundtruth-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/groundtruth/privacy/groundtruth-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/groundtruth-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/groundtruth/eligibility/groundtruth-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/groundtruth-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/groundtruth/data-license/groundtruth-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/groundtruth-data-license.yml
created: '2026-07-17'
description: 'GroundTruth is a location-intelligence performance advertising platform (formerly xAd) that helps brands and agencies plan, launch, and measure omnichannel ad campaigns tied to real-world behavior. Its Ads Manager, proprietary Blueprints location-mapping technology, and Dynamic Intent Prediction AI turn visitation, behavioral, and demographic signals into targeting and store-visit and sales attribution across verticals including QSR/restaurants, CPG, auto, retail, healthcare, education, travel, and political. GroundTruth is backed by Emergence Capital and IVP and became part of ZeroToOne.AI in 2026. GroundTruth publishes two public REST API surfaces: the Ads Manager Public API at api-public.groundtruth.com (259 operations across accounts, organizations, tenants, campaigns, ad groups, creatives, audiences, jobs, uploads, search and reporting, with a live OpenAPI 3.1 document and Swagger UI at /docs), and the Groundtruth Reporting API at reporting.groundtruth.com (59 read-only
  demand-reporting operations described by an OpenAPI 3.0.1 document). Both authenticate with the paired X-GT-USER-ID and X-GT-API-KEY headers; credentials are issued on request rather than self-serve.'
finops:
- has_sources: true
  method: derived
  name: GroundTruth Finops
  primary_unit: ''
  service_category: ''
  slug: groundtruth-finops
  template: true
image: https://www.groundtruth.com/wp-content/uploads/2026/06/GroundTruth-Featured-Image.webp
layout: provider
mcp_servers:
- description: Remote MCP server at docs.groundtruth.com over HTTP.
  name: GroundTruth MCP Server
  slug: groundtruth-docs
modified: '2026-10-06'
name: GroundTruth
nav: Providers
network: true
overview: 'GroundTruth publishes 3 API contracts, indexed on the [APIs.io](https://apis.io/) network as 21 APIs, including Accounts API, Ad Groups API, Audiences API, and 18 more. Tagged areas include Company, MarTech, Advertising, Location Intelligence, and Marketing.


  The GroundTruth catalog on APIs.io includes 1 Spectral governance ruleset.


  GroundTruth''s developer surface includes documentation, API reference, signup flow, engineering blog, support, getting-started guide, authentication, and 28 more developer resources.'
plans:
- name: GroundTruth Plans Pricing
  plan_count: 0
  slug: groundtruth-plans-pricing
random_paper: 22
rate_limits:
- limit_count: 0
  name: GroundTruth Rate Limits
  slug: groundtruth-rate-limits
rules:
- authorship: generated
  effective_rule_count: 99
  extends:
  - spectral:oas
  name: GroundTruth API Rules
  rule_count: 58
  severity_counts:
    error: 37
    hint: 0
    info: 6
    warn: 15
  slug: groundtruth-rules
score:
  band: developing
  composite: 44.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.71
      facet: regulatory
      mean: 15.1
      score: 19.8
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 44.76
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 44.76
  coverage:
    artifact_dirs: 36
    catalog_earned: 44.5
    catalog_earned_first_party: 0.0
    catalog_gap: 70.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 40.4
    contract_governance: 18.2
    contract_quality: 55.7
    developer_ergonomics: 64.5
    discoverability: 76.7
    operational_transparency: 0.0
  previous_composite: 44.8
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 0.0
      derived: 1
      marker_coverage: 95.0
      total: 20
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 19.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/groundtruth/groundtruth-2026-07-25T220343.png
security:
- kind: authentication
  name: GroundTruth Authentication
  slug: groundtruth-authentication
  summary_line: apiKey · 2 schemes
- kind: domain-security
  name: GroundTruth Domain Security
  slug: groundtruth-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 4
skills:
- name: groundtruth-bulk-jobs-and-uploads
  slug: groundtruth-bulk-jobs-and-uploads
  url: https://artifacts.apis.io/groundtruth/skills/groundtruth-bulk-jobs-and-uploads.md
- name: groundtruth-launch-campaign
  slug: groundtruth-launch-campaign
  url: https://artifacts.apis.io/groundtruth/skills/groundtruth-launch-campaign.md
- name: groundtruth-pull-campaign-performance
  slug: groundtruth-pull-campaign-performance
  url: https://artifacts.apis.io/groundtruth/skills/groundtruth-pull-campaign-performance.md
- name: groundtruth-search-locations-and-audiences
  slug: groundtruth-search-locations-and-audiences
  url: https://artifacts.apis.io/groundtruth/skills/groundtruth-search-locations-and-audiences.md
slug: groundtruth
tags:
- Company
- MarTech
- Advertising
- Location Intelligence
- Marketing
- AdTech
- Location-Based Marketing
- Advertising API
- Campaign Management
- Ad Reporting
- Attribution
- Geofencing
- Digital Out Of Home
- CTV
website: https://www.groundtruth.com
---
