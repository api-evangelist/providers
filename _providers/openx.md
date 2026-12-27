---
access_model:
  confidence: high
  label: Sales-gated
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - https://www.openx.com/pricing/
  - https://docs.openx.com/marketers/openxbuild/oxb-rtb-api-get-started/
  - https://docs.openx.com/publishers/reporting-api/
  trial: false
  try_now: false
agent_readiness:
  band: agent-ready
  band_gated_from: agent-native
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
    error_semantics: documented
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: documented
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
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 42.8
  scored_at: '2026-12-26'
api_count: 5
apis:
- description: JSON REST API (v4) for the OpenX ad server. Sixteen CRUD objects (account, ad, adunit, adunitgroup, comment, creative, deal, floorrule, lineitem, optimization, order, package, paymenthistory, site, si
  name: OpenX Platform API
  slug: openx-platform-api
- description: Asynchronous reporting API for authorized OpenX publishers. POST generateReport with dimensions, metrics, filters, reportType (HOURLY|DAILY) and an ISO-8601 date range returns a report id; POST pullRe
  name: OpenX Reporting API
  slug: openx-reporting-api
- description: GraphQL API (BETA) for the OpenXSelect curation platform — query providers, segments, audiences, deals and packages, and mutate audiences (create/update/archive/activate), deals, routed retargeting se
  name: OpenXSelect API
  slug: openxselect-api
- description: 'Live remote Model Context Protocol server at https://api.openx.com/mcp. Discovered by probe, not by documentation — OpenX does not mention MCP anywhere in its published docs, but the endpoint answers '
  name: OpenX MCP Server
  slug: openx-mcp-server
- description: An inverted API — OpenX is the caller. A partner implements an enrichment service that OpenX hosts as a container inside its own Kubernetes namespace and calls in the auction path, either as HTTP POST
  name: OpenXBuild Real-Time Bidstream API
  slug: openxbuild-real-time-bidstream-api
artifact_total: 12
common:
- group: company
  title: ''
  type: Website
  url: https://www.openx.com
- group: start
  title: ''
  type: DeveloperPortal
  url: https://docs.openx.com/developers/about-topics-api/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.openx.com
- group: docs
  title: ''
  type: APIReference
  url: https://docs.openx.com/developers/api-ref/
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.openx.com/developers/api-get-started-auth/
- group: operate
  title: ''
  type: Support
  url: https://docs.openx.com/resources/support/
- group: operate
  title: ''
  type: HelpCenter
  url: https://community.openx.com
- group: operate
  title: ''
  type: ChangeLog
  url: https://docs.openx.com/resources/release-notes/
- group: operate
  href: https://artifacts.apis.io/openx/changelog/openx-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/openx-changelog.yml
- group: auth
  href: https://artifacts.apis.io/openx/authentication/openx-authentication.yml
  title: ''
  type: Authentication
  url: authentication/openx-authentication.yml
- group: auth
  href: https://artifacts.apis.io/openx/scopes/openx-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/openx-scopes.yml
- group: design
  href: https://artifacts.apis.io/openx/conventions/openx-conventions.yml
  title: ''
  type: Conventions
  url: conventions/openx-conventions.yml
- group: design
  href: https://artifacts.apis.io/openx/errors/openx-error-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/openx-error-types.yml
- group: design
  href: https://artifacts.apis.io/openx/data-model/openx-data-model.yml
  title: ''
  type: DataModel
  url: data-model/openx-data-model.yml
- group: design
  href: https://artifacts.apis.io/openx/lifecycle/openx-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/openx-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/openx/conformance/openx-conformance.yml
  title: ''
  type: Conformance
  url: conformance/openx-conformance.yml
- group: operate
  href: https://artifacts.apis.io/openx/rate-limits/openx-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/openx-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/openx/plans/openx-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/openx-plans-pricing.yml
- group: build
  href: https://artifacts.apis.io/openx/packages/openx-packages.yml
  title: ''
  type: Packages
  url: packages/openx-packages.yml
- group: build
  href: https://artifacts.apis.io/openx/packages/openx-packages.yml
  title: ''
  type: SDKs
  url: packages/openx-packages.yml
- group: design
  href: https://artifacts.apis.io/openx/components/openx-components.yml
  title: ''
  type: Components
  url: components/openx-components.yml
- group: start
  href: https://artifacts.apis.io/openx/sandbox/openx-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/openx-sandbox.yml
- group: agent
  href: https://artifacts.apis.io/openx/mcp/openx-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/openx-mcp.yml
- group: agent
  href: https://artifacts.apis.io/openx/well-known/openx-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/openx-well-known.yml
- group: agent
  href: https://artifacts.apis.io/openx/llms/openx-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/openx-llms.txt
- group: docs
  href: https://artifacts.apis.io/openx/graphql/openx-graphql.md
  title: ''
  type: GraphQL
  url: graphql/openx-graphql.md
- group: other
  href: https://artifacts.apis.io/openx/grpc/_index.yml
  title: ''
  type: Protobuf
  url: grpc/_index.yml
- group: auth
  href: https://artifacts.apis.io/openx/security/openx-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/openx-domain-security.yml
- group: other
  title: ''
  type: OpenXExchange
  url: https://www.openx.com/openxexchange/
- group: other
  title: ''
  type: OpenXSelect
  url: https://www.openx.com/openxselect/
- group: other
  title: ''
  type: OpenXBuild
  url: https://www.openx.com/openxbuild/
- group: other
  title: ''
  type: OpenXControl
  url: https://www.openx.com/openxcontrol/
- group: other
  title: ''
  type: Publishers
  url: https://www.openx.com/publishers/
- group: other
  title: ''
  type: Advertisers
  url: https://www.openx.com/advertisers/
- group: company
  title: ''
  type: Partners
  url: https://www.openx.com/partners/
- group: other
  title: ''
  type: KnowledgeHub
  url: https://www.openx.com/knowledge-hub/
- group: other
  title: ''
  type: Leadership
  url: https://www.openx.com/leadership/
- group: company
  title: ''
  type: Newsroom
  url: https://www.openx.com/news-press/
- group: company
  title: ''
  type: Blog
  url: https://blog.openx.com/
- group: company
  title: ''
  type: Careers
  url: https://www.openx.com/careers/
- group: operate
  title: ''
  type: Contact
  url: https://www.openx.com/contact/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.openx.com/legal/privacy-policy/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.openx.com/legal/terms-and-conditions/
- group: commercial
  title: ''
  type: Legal
  url: https://www.openx.com/legal/
- group: other
  title: ''
  type: Regulations
  url: https://docs.openx.com/resources/regulations/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/openx
- group: build
  title: ''
  type: SDK — Python (OX3)
  url: https://github.com/openx/OX3-Python-API-Client
- group: build
  title: ''
  type: SDK — PHP (OX3)
  url: https://github.com/openx/OX3-PHP-API-Client
- group: build
  title: ''
  type: SDK — Java (OX3)
  url: https://github.com/openx/OX3-Java-API-Client
- group: build
  title: ''
  type: SDK — Perl (OX3)
  url: https://github.com/openx/OX3-Perl-API-Client
- group: build
  title: ''
  type: SDK — Ruby (OX3)
  url: https://github.com/openx/OX3-Ruby-API-Client
- group: build
  title: ''
  type: Tool — Reporting API Client (Python)
  url: https://github.com/openx/reporting-api-client
- group: build
  title: ''
  type: Tool — Enrichment Service Template
  url: https://github.com/openx/openx-enrichment-service-template
- group: docs
  title: ''
  type: Tool — OpenRTB 2.x Specification
  url: https://github.com/openx/openrtb2.x
- group: build
  title: ''
  type: Tool — Prebid.js
  url: https://github.com/openx/Prebid.js
- group: build
  title: ''
  type: Tool — Prebid Server
  url: https://github.com/openx/prebid-server
- group: build
  title: ''
  type: Tool — SSRTBPriceCrypter
  url: https://github.com/openx/SSRTBPriceCrypter
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/openx
- group: company
  title: ''
  type: Twitter
  url: https://twitter.com/OpenX
- group: learn
  title: ''
  type: YouTube
  url: https://www.youtube.com/@OpenX
- group: commercial
  href: https://artifacts.apis.io/openx/terms/openx-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/openx-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/openx/privacy/openx-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/openx-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/openx/eligibility/openx-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/openx-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/openx/data-license/openx-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/openx-data-license.yml
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/openx/openx-agent-toolkit
created: '2026-05-25'
description: 'OpenX is an independent supply-side platform (SSP) and programmatic ad exchange headquartered in Pasadena, California, founded in 2008. OpenX connects publishers and app developers to advertiser demand through a real-time marketplace that runs OpenRTB-based auctions across display, video, CTV, native, and mobile inventory. Its product suite is organized around the OpenX Exchange (the core marketplace), OpenXSelect (curation, deal creation, and supply-path targeting), OpenXBuild (real-time bidstream enrichment, auction insights, and identity resolution), and OpenXControl (publisher yield management and demand routing). OpenX runs five developer surfaces on api.openx.com: a REST Platform API (v4) for accounts, inventory, orders, deals, and targeting; a Reporting API for asynchronous CSV report generation across 41 dimensions and 9 metrics; an OpenXSelect GraphQL API for audiences, segments, deals, and bidder objects; an OpenXBuild Real-Time Bidstream API that a partner implements
  as a containerized enrichment service (HTTP POST /openrtb25 plus an IAB Agentic RTB Framework gRPC RTBExtensionPoint); and an undocumented but live remote MCP server. Authentication is OAuth 2.0 authorization-code with PKCE fronted by Google Cloud Identity Platform, published through real OIDC and RFC 9728 discovery documents, with a separate 90-day x-apikey credential for the GraphQL API. OpenX publishes no OpenAPI, no Postman collection, no status page, no pricing, and no security.txt, and its documentation site currently renders as a broken single-page-app shell whose underlying content survives only as a JSON search index. The company is a major contributor to the Prebid.org header-bidding ecosystem and maintains a large GitHub organization, though its first-party API client libraries were last released to a package registry in 2021 and still target a legacy OAuth 1.0 login host that now returns HTTP 502. The business model is transaction-fee based, and API access requires an active
  OpenX account and BD/account-management onboarding rather than self-service signup.'
graphqls:
- description: 'generated: ''2026-08-13'''
  name: OpenXSelect API (GraphQL)
  slug: openx-graphql
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/openx.png
layout: provider
mcp_servers:
- description: Remote MCP server at api.openx.com over HTTP requiring OAuth.
  name: OpenX MCP Server
  slug: openx
modified: '2026-08-13'
name: OpenX
nav: Providers
network: true
overview: 'OpenX is listed with 5 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Advertising, Programmatic Advertising, Ad Exchange, Supply Side Platform, and Real-Time Bidding.


  OpenX''s developer surface includes documentation, API reference, getting-started guide, support, changelog, authentication, sandbox, and 58 more developer resources.'
plans:
- name: OpenX Plans Pricing
  plan_count: 0
  slug: openx-plans-pricing
random_paper: 34
rate_limits:
- limit_count: 0
  name: OpenX Rate Limits
  slug: openx-rate-limits
scopes:
- name: OpenX Scopes
  scope_count: 5
  slug: openx-scopes
  summary_line: 5 scopes · authorizationCode/refreshToken
score:
  band: developing
  composite: 42.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.1
      facet: regulatory
      mean: 15.1
      score: 29.1
      weight: 0.15
    base: 40.0
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 42.1
  coverage:
    artifact_dirs: 28
    catalog_earned: 35.0
    catalog_earned_first_party: 0.0
    catalog_gap: 80.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 29.8
    contract_governance: 18.2
    contract_quality: 28.6
    developer_ergonomics: 73.7
    discoverability: 75.0
    operational_transparency: 19.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-states
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - north-america
  previous_composite: 42.1
  provenance:
    conformance: first-party
    mcp: first-party
  regulatory:
    applies: true
    jurisdictions:
    - jurisdiction: EU
      standard: gdpr
    - jurisdiction: US
      standard: coppa
    jurisdictions_satisfied: 2
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 29.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/openx/openx-2026-06-20T191054.png
security:
- kind: authentication
  name: OpenX Authentication
  slug: openx-authentication
  summary_line: oauth2/openIdConnect/apiKey/http · 4 schemes
- kind: domain-security
  name: OpenX Domain Security
  slug: openx-domain-security
  summary_line: TLSv1.3 · DMARC
slug: openx
tags:
- Advertising
- Programmatic Advertising
- Ad Exchange
- Supply Side Platform
- Real-Time Bidding
- OpenRTB
- Header Bidding
- Prebid
- AdTech
- CTV
- Video Advertising
- Display Advertising
- Curation
- Identity
- GraphQL
- gRPC
- MCP
- Reporting
- Audience Targeting
website: https://www.openx.com
---
