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
  - sandbox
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
    cli: na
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
    protected_resource_metadata: false
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 11.1
  scored_at: '2026-12-26'
api_count: 3
apis:
- description: JSON ad-request endpoint (mobile.mng-ads.com) that returns a single ad (banner, interstitial, native) for a given placement, device User-Agent, SDK version and consent signal. GET or POST.
  name: Madvertise Ad Request API
  slug: madvertise-ad-request-api
- description: OpenRTB 2.5 bid-request endpoint (mobile.mng-ads.com/bidrequest/{placement}) for programmatic in-app demand. POST JSON with x-openrtb-version 2.5; returns bid markup in the adm field, 204 when no bid,
  name: Madvertise OpenRTB Bid Request API
  slug: madvertise-openrtb-bid-request-api
- description: 'Token-authenticated JSON reporting API family covering seller (publisher), buyer (advertiser), DSP and mediation reporting. POST /auth-reporting mints an opaque token passed bare in the Authorization '
  name: Madvertise Reporting API
  slug: madvertise-reporting-api
artifact_total: 8
common:
- group: start
  title: ''
  type: DeveloperPortal
  url: https://developers.bluestack.app/
- group: docs
  title: ''
  type: Documentation
  url: https://developers.bluestack.app/docs/
- group: docs
  title: ''
  type: APIReference
  url: https://developers.bluestack.app/adserving/
- group: company
  title: ''
  type: Blog
  url: https://developers.bluestack.app/blog
- group: operate
  title: ''
  type: ChangeLog
  url: https://developers.bluestack.app/releases
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/azerion
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://developers.bluestack.app/privacy-policy
- group: company
  title: ''
  type: Website
  url: https://madvertise.com/en
- group: build
  href: https://artifacts.apis.io/madvertise/packages/madvertise-packages.yml
  title: ''
  type: Packages
  url: packages/madvertise-packages.yml
- group: build
  href: https://artifacts.apis.io/madvertise/packages/madvertise-packages.yml
  title: ''
  type: SDKs
  url: packages/madvertise-packages.yml
- group: design
  href: https://artifacts.apis.io/madvertise/errors/madvertise-error-codes.yml
  title: ''
  type: ErrorCatalog
  url: errors/madvertise-error-codes.yml
- group: operate
  href: https://artifacts.apis.io/madvertise/changelog/madvertise-changelog.yml
  title: Changelog artifact
  type: ChangeLog
  url: changelog/madvertise-changelog.yml
- group: design
  href: https://artifacts.apis.io/madvertise/conventions/madvertise-conventions.yml
  title: ''
  type: Conventions
  url: conventions/madvertise-conventions.yml
- group: auth
  href: https://artifacts.apis.io/madvertise/authentication/madvertise-authentication.yml
  title: ''
  type: Authentication
  url: authentication/madvertise-authentication.yml
- group: design
  href: https://artifacts.apis.io/madvertise/conformance/madvertise-conformance.yml
  title: ''
  type: Conformance
  url: conformance/madvertise-conformance.yml
- group: design
  href: https://artifacts.apis.io/madvertise/lifecycle/madvertise-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/madvertise-lifecycle.yml
- group: operate
  title: ''
  type: Deprecation
  url: https://developers.bluestack.app/releases
- group: auth
  href: https://artifacts.apis.io/madvertise/security/madvertise-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/madvertise-domain-security.yml
- group: agent
  href: https://artifacts.apis.io/madvertise/llms/madvertise-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/madvertise-llms.txt
- group: agent
  href: https://artifacts.apis.io/madvertise/llms/madvertise-bluestack-llms.txt
  title: Provider-published llms.txt (BlueStack docs, verbatim)
  type: LLMsTxt
  url: llms/madvertise-bluestack-llms.txt
- group: agent
  href: https://artifacts.apis.io/madvertise/mcp/madvertise-mcp.yml
  title: Improve Digital Publisher MCP Server (Azerion; targets the sibling 360Yield inventory API)
  type: MCPServer
  url: mcp/madvertise-mcp.yml
- group: build
  href: https://artifacts.apis.io/madvertise/mcp/madvertise-tool-crosswalk.yml
  title: ''
  type: ToolCrosswalk
  url: mcp/madvertise-tool-crosswalk.yml
- group: start
  href: https://artifacts.apis.io/madvertise/sandbox/madvertise-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/madvertise-sandbox.yml
- group: commercial
  href: https://artifacts.apis.io/madvertise/plans/madvertise-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/madvertise-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/madvertise/rate-limits/madvertise-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/madvertise-rate-limits.yml
- group: start
  title: ''
  type: GettingStarted
  url: https://developers.bluestack.app/android/
- group: start
  title: BlueStack Console
  type: Login
  url: https://console.bluestack.app
- group: operate
  title: ''
  type: Support
  url: https://www.azerion.com/azerion-contact/
- group: commercial
  title: Seller Monetization Terms and Conditions
  type: TermsOfService
  url: https://www.azerion.com/publishers-seller-monetization-terms-and-conditions/
- group: other
  href: https://artifacts.apis.io/madvertise/privacy/madvertise-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/madvertise-privacy-policy.yml
created: '2026-07-17'
description: Madvertise is a mobile advertising and monetization brand now operating within Azerion as the "BlueStack" (Improve Digital InApp) mobile SDK suite and the mng-ads.com ad-serving platform. It lets mobile publishers monetize in-app inventory with banner, interstitial, native, rewarded-video and App Open ad formats through first-party SDKs for Android, iOS, Unity, React Native, Flutter and .NET MAUI, and connects programmatic demand through an OpenRTB 2.5 bid-request API, a JSON ad-request API, VAST video, and a Prebid Server adapter. A separate token-authenticated reporting API family serves sellers, buyers, DSPs and mediation partners with revenue and delivery data. The platform advertises IAB TCF, IAB Open Measurement, GDPR and COPPA compliance. Originally a Munich-founded mobile ad network backed by Point Nine Capital, Madvertise's technology now ships under Azerion / Improve Digital, whose GitHub org also publishes a first-party MCP server for publisher inventory management.
image: https://www.azerion.com/favicon.ico
layout: provider
mcp_servers:
- description: MCP server; 6 tools listed.
  name: Improve Digital Publisher MCP Server (Azerion; targets the sibling 360Yield inventory API)
  slug: improvedigital-mcp-server
modified: '2026-08-12'
name: Madvertise
nav: Providers
network: true
overview: 'Madvertise is listed with 3 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Advertising, AdTech, Mobile, and Monetization.


  Madvertise''s developer surface includes documentation, API reference, engineering blog, changelog, authentication, sandbox, getting-started guide, and 23 more developer resources.'
plans:
- name: Madvertise Plans Pricing
  plan_count: 0
  slug: madvertise-plans-pricing
random_paper: 36
rate_limits:
- limit_count: 0
  name: Madvertise Rate Limits
  slug: madvertise-rate-limits
score:
  band: thin
  composite: 33.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.54
      facet: regulatory
      mean: 15.1
      score: 18.7
      weight: 0.15
    base: 32.76
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 33.3
  coverage:
    artifact_dirs: 20
    catalog_earned: 35.0
    catalog_earned_first_party: 0.0
    catalog_gap: 80.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 31.9
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 69.8
    discoverability: 68.3
    operational_transparency: 26.2
  previous_composite: 33.3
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
    score: 18.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/madvertise/madvertise-2026-07-25T225832.png
security:
- kind: authentication
  name: Madvertise Authentication
  slug: madvertise-authentication
  summary_line: placement-code/app-id/token/oauth2 · 4 schemes
- kind: domain-security
  name: Madvertise Domain Security
  slug: madvertise-domain-security
  summary_line: TLSv1.3
slug: madvertise
tags:
- Company
- Advertising
- AdTech
- Mobile
- Monetization
- Programmatic
- OpenRTB
- SDK
- Publishers
website: https://madvertise.com/en
---
