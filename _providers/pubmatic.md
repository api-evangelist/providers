---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - authentication
  - rate-limits
  - security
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
    error_semantics: derived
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
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 31.3
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: 'PubMatic''s Model Context Protocol (MCP) server — the company''s public agent-facing API surface for programmatic advertising. It exposes four published tools over JSON-RPC 2.0: deal_management (create '
  name: PubMatic MCP Server
  slug: pubmatic-mcp-server
artifact_total: 8
common:
- group: auth
  href: https://artifacts.apis.io/pubmatic/security/pubmatic-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/pubmatic-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://pubmatic.com
- group: other
  title: ''
  type: Publisher
  url: https://pubmatic.com/products/publisher/
- group: other
  title: ''
  type: Buyer
  url: https://pubmatic.com/products/buyer/
- group: other
  title: ''
  type: CommerceMedia
  url: https://pubmatic.com/products/commerce-media/
- group: other
  title: ''
  type: OpenWrap
  url: https://pubmatic.com/products/openwrap/
- group: other
  title: ''
  type: Connect
  url: https://pubmatic.com/products/connect/
- group: other
  title: ''
  type: Activate
  url: https://pubmatic.com/products/activate/
- group: other
  title: ''
  type: Convert
  url: https://pubmatic.com/products/convert/
- group: other
  title: ''
  type: IdentityHub
  url: https://pubmatic.com/products/identity-hub/
- group: agent
  title: ''
  type: AgenticOS
  url: https://pubmatic.com/products/agentic-os/
- group: build
  title: ''
  type: AuctionPackages
  url: https://pubmatic.com/products/auction-packages/
- group: operate
  title: ''
  type: HelpCenter
  url: https://help.pubmatic.com
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/PubMatic
- group: other
  title: ''
  type: OpenWrapRepo
  url: https://github.com/PubMatic/OpenWrap
- group: build
  title: ''
  type: OpenWrapSDKSwift
  url: https://github.com/PubMatic/OpenWrapSDK-Swift-Package
- group: build
  title: ''
  type: OpenWrapSDKFlutter
  url: https://github.com/PubMatic/flutter-openwrap-sdk
- group: build
  title: ''
  type: OpenWrapSamplesIOS
  url: https://github.com/PubMatic/ios-openwrap-sdk-samples
- group: build
  title: ''
  type: OpenWrapSamplesAndroid
  url: https://github.com/PubMatic/android-openwrap-sdk-samples
- group: build
  title: ''
  type: OpenWrapSamplesUnity
  url: https://github.com/PubMatic/unity-openwrap-sdk-samples
- group: agent
  href: https://artifacts.apis.io/pubmatic/mcp/pubmatic-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/pubmatic-mcp.yml
- group: build
  title: ''
  type: SourceCode
  url: https://github.com/PubMatic/pubmatic-mcp-server
- group: other
  title: ''
  type: SKAdNetworkApp
  url: https://github.com/PubMatic/PubMatic-SKAdNetwork-App
- group: other
  title: ''
  type: SupplyChain
  url: https://pubmatic.com/sellers.json
- group: company
  title: ''
  type: Investors
  url: https://investors.pubmatic.com
- group: company
  title: ''
  type: Newsroom
  url: https://pubmatic.com/news/
- group: company
  title: ''
  type: Blog
  url: https://pubmatic.com/resources/?type=blog
- group: company
  title: ''
  type: BlogRSS
  url: https://pubmatic.com/blog/feed/
- group: company
  title: ''
  type: Careers
  url: https://pubmatic.com/careers/
- group: operate
  title: ''
  type: Contact
  url: https://pubmatic.com/contact-us/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://pubmatic.com/legal/privacy/
- group: company
  title: ''
  type: Twitter
  url: https://twitter.com/pubmatic
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/pubmatic
- group: learn
  title: ''
  type: YouTube
  url: https://www.youtube.com/@PubMatic
- group: docs
  title: ''
  type: Documentation
  url: https://help.pubmatic.com/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://pubmatic.com/legal/website-terms-of-service/
- group: commercial
  title: ''
  type: DeveloperTerms
  url: https://pubmatic.com/legal/developer-terms-use/
- group: start
  title: ''
  type: Login
  url: https://apps.pubmatic.com/login/community
- group: agent
  href: https://artifacts.apis.io/pubmatic/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: agent
  href: https://artifacts.apis.io/pubmatic/llms/pubmatic-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/pubmatic-llms.txt
- group: build
  href: https://artifacts.apis.io/pubmatic/packages/pubmatic-packages.yml
  title: ''
  type: Packages
  url: packages/pubmatic-packages.yml
- group: build
  href: https://artifacts.apis.io/pubmatic/packages/pubmatic-packages.yml
  title: ''
  type: SDKs
  url: packages/pubmatic-packages.yml
- group: auth
  href: https://artifacts.apis.io/pubmatic/authentication/pubmatic-authentication.yml
  title: ''
  type: Authentication
  url: authentication/pubmatic-authentication.yml
- group: design
  href: https://artifacts.apis.io/pubmatic/conventions/pubmatic-conventions.yml
  title: ''
  type: Conventions
  url: conventions/pubmatic-conventions.yml
- group: design
  href: https://artifacts.apis.io/pubmatic/errors/pubmatic-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/pubmatic-problem-types.yml
- group: design
  href: https://artifacts.apis.io/pubmatic/conformance/pubmatic-conformance.yml
  title: ''
  type: Conformance
  url: conformance/pubmatic-conformance.yml
- group: design
  href: https://artifacts.apis.io/pubmatic/lifecycle/pubmatic-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/pubmatic-lifecycle.yml
- group: operate
  href: https://artifacts.apis.io/pubmatic/changelog/pubmatic-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/pubmatic-changelog.yml
- group: commercial
  href: https://artifacts.apis.io/pubmatic/plans/pubmatic-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/pubmatic-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/pubmatic/rate-limits/pubmatic-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/pubmatic-rate-limits.yml
- group: design
  href: https://artifacts.apis.io/pubmatic/data-model/pubmatic-data-model.yml
  title: ''
  type: DataModel
  url: data-model/pubmatic-data-model.yml
- group: commercial
  href: https://artifacts.apis.io/pubmatic/terms/pubmatic-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/pubmatic-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/pubmatic/eligibility/pubmatic-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/pubmatic-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/pubmatic/ai-preferences/pubmatic-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/pubmatic-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/pubmatic/data-license/pubmatic-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/pubmatic-data-license.yml
created: '2026-05-25'
description: 'PubMatic is a Redwood City, California-headquartered independent technology company (NASDAQ: PUBM) operating a supply-side platform (SSP) that powers programmatic advertising for publishers, media buyers, commerce media, and AI agents across CTV, mobile app, online video, display, and audio. Its unified platform combines an SSP for monetization and demand access, the OpenWrap header-bidding wrapper (an open-source Prebid-based wrapper with web, iOS, Android, Flutter, and Unity SDKs), Connect for curation and audience activation, Activate for buyer-side supply-path optimization and direct-to-publisher deals, Convert for commerce/retail media, Identity Hub for identity orchestration, and AgenticOS for agent-driven campaign planning and execution. PubMatic processes trillions of bids per day across global infrastructure, and exposes its programmatic surface primarily via the OpenRTB protocol, prebid integrations, and embedded SDKs rather than a public REST developer portal — making
  this profile a directory of PubMatic''s products, OpenWrap repos, sample apps, and supply-chain endpoints rather than a tier-1 OpenAPI-backed catalog. Its one reachable agent-facing API is the PubMatic MCP Server at https://mcp.pubmatic.com/mcp, whose specifications, integration guides and packaged Agent Skills PubMatic publishes openly at github.com/PubMatic/pubmatic-mcp-server even though the endpoint itself is account-gated; the customer API reference at help.pubmatic.com sits behind an Okta/Auth0 login, and no OpenAPI, AsyncAPI, GraphQL or A2A agent card is served on any PubMatic host.'
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/pubmatic.png
layout: provider
mcp_servers:
- description: Remote MCP server at mcp.pubmatic.com over HTTP requiring OAuth; 4 tools listed.
  name: PubMatic MCP Server
  slug: pubmatic-mcp-server
modified: '2026-08-13'
name: PubMatic
nav: Providers
network: true
overview: 'PubMatic is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Advertising, AdTech, Programmatic Advertising, Supply Side Platform, and Header Bidding.


  PubMatic''s developer surface includes engineering blog, YouTube channel, documentation, authentication, changelog, and 50 more developer resources.'
plans:
- name: PubMatic Plans Pricing
  plan_count: 0
  slug: pubmatic-plans-pricing
random_paper: 13
rate_limits:
- limit_count: 0
  name: PubMatic Rate Limits
  slug: pubmatic-rate-limits
score:
  band: thin
  composite: 28.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.54
      facet: regulatory
      mean: 15.1
      score: 18.7
      weight: 0.15
    base: 27.42
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 27.96
  coverage:
    artifact_dirs: 24
    catalog_earned: 37.0
    catalog_earned_first_party: 0.0
    catalog_gap: 78.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 38.3
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 37.2
    discoverability: 76.7
    operational_transparency: 19.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-states
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - north-america
  previous_composite: 28.0
  provenance:
    conformance: first-party
    mcp: first-party
    skills: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 18.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/pubmatic/pubmatic-2026-06-20T192244.png
security:
- kind: authentication
  name: PubMatic Authentication
  slug: pubmatic-authentication
  summary_line: http/apiKey/oauth2 · 3 schemes
- kind: domain-security
  name: PubMatic Domain Security
  slug: pubmatic-domain-security
  summary_line: TLSv1.3 · DMARC
skill_count: 2
skills:
- name: dsp-launchpad-intake
  slug: pubmatic-dsp-launchpad-intake
  url: https://artifacts.apis.io/pubmatic/skills/pubmatic-dsp-launchpad-intake.md
- name: dsp-live-setup
  slug: pubmatic-dsp-live-setup
  url: https://artifacts.apis.io/pubmatic/skills/pubmatic-dsp-live-setup.md
slug: pubmatic
tags:
- Advertising
- AdTech
- Programmatic Advertising
- Supply Side Platform
- Header Bidding
- Open Wrap
- Prebid
- OpenRTB
- Connected TV
- CTV
- Mobile Advertising
- Commerce Media
- Retail Media
- Identity
- Curation
- Auction Packages
- AI Agents
website: https://pubmatic.com
---
