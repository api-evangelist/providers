---
access_model:
  confidence: medium
  gated: none
  gated_source:
  - onboarding
  label: Self-serve signup
  onboarding: self-serve
  pricing: unknown
  public: false
  source:
  - authentication
  - scopes
  - rate-limits
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-aware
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
    mcp_server: platform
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
  score: 26.1
  scored_at: '2026-12-26'
api_count: 2
apis:
- description: Real-time bidding API implementing OpenRTB 2.x and Native Ads 1.2 specifications for demand partners to participate in native, banner, and video ad auctions. Supports bid request and response objects,
  name: TripleLift Exchange (TLX) API
  slug: triplelift-exchange-tlx-api
- description: GraphQL API for publishers and supply partners covering standard and connected TV (CTV) network reporting. A single unversioned endpoint exposes publisherNetworkReport and ctvPublisherNetworkReport pl
  name: TripleLift Reporting API
  slug: triplelift-reporting-api
artifact_total: 15
common:
- group: auth
  href: https://artifacts.apis.io/triplelift/security/triplelift-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/triplelift-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://triplelift.com
- group: docs
  title: ''
  type: Documentation
  url: https://docs.triplelift.com
- group: build
  title: ''
  type: GitHubOrg
  url: https://github.com/triplelift
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/triplelift/
- group: company
  title: ''
  type: Blog
  url: https://triplelift.com/blog/
- group: commercial
  title: ''
  type: Pricing
  url: https://triplelift.com/contact-us/
- group: other
  title: ''
  type: X
  url: https://twitter.com/TripleLiftHQ
- group: commercial
  href: https://artifacts.apis.io/triplelift/plans/triplelift-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/triplelift-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/triplelift/rate-limits/triplelift-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/triplelift-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/triplelift/finops/triplelift-finops.yml
  title: ''
  type: FinOps
  url: finops/triplelift-finops.yml
- group: start
  title: ''
  type: DeveloperPortal
  url: https://docs.triplelift.com
- group: docs
  title: ''
  type: APIReference
  url: https://supply-docs.triplelift.com/reference/introduction
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://triplelift.com/privacy/
- group: start
  title: ''
  type: Login
  url: https://console.triplelift.com
- group: operate
  title: ''
  type: Support
  url: https://triplelift.com/contact-us/
- group: operate
  title: ''
  type: StatusPage
  url: https://status.triplelift.com/
- group: agent
  href: https://artifacts.apis.io/triplelift/well-known/triplelift-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/triplelift-well-known.yml
- group: agent
  href: https://artifacts.apis.io/triplelift/mcp/triplelift-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/triplelift-mcp.yml
- group: docs
  href: https://artifacts.apis.io/triplelift/graphql/triplelift-graphql.yml
  title: ''
  type: GraphQL
  url: graphql/triplelift-graphql.yml
- group: auth
  href: https://artifacts.apis.io/triplelift/authentication/triplelift-authentication.yml
  title: ''
  type: Authentication
  url: authentication/triplelift-authentication.yml
- group: auth
  href: https://artifacts.apis.io/triplelift/scopes/triplelift-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/triplelift-scopes.yml
- group: design
  href: https://artifacts.apis.io/triplelift/conventions/triplelift-conventions.yml
  title: ''
  type: Conventions
  url: conventions/triplelift-conventions.yml
- group: design
  href: https://artifacts.apis.io/triplelift/errors/triplelift-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/triplelift-problem-types.yml
- group: design
  href: https://artifacts.apis.io/triplelift/lifecycle/triplelift-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/triplelift-lifecycle.yml
- group: operate
  href: https://artifacts.apis.io/triplelift/changelog/triplelift-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/triplelift-changelog.yml
- group: design
  href: https://artifacts.apis.io/triplelift/conformance/triplelift-conformance.yml
  title: ''
  type: Conformance
  url: conformance/triplelift-conformance.yml
- group: build
  href: https://artifacts.apis.io/triplelift/packages/triplelift-packages.yml
  title: ''
  type: Packages
  url: packages/triplelift-packages.yml
- group: build
  href: https://artifacts.apis.io/triplelift/packages/triplelift-packages.yml
  title: ''
  type: SDKs
  url: packages/triplelift-packages.yml
- group: auth
  href: https://artifacts.apis.io/triplelift/security/triplelift-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/triplelift-trust-center.yml
- group: agent
  href: https://artifacts.apis.io/triplelift/llms/triplelift-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/triplelift-llms.txt
- group: agent
  href: https://artifacts.apis.io/triplelift/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: other
  href: https://artifacts.apis.io/triplelift/compliance/triplelift-compliance.yml
  title: ''
  type: Attestations
  url: compliance/triplelift-compliance.yml
created: '2026-06-13'
description: TripleLift is a programmatic advertising exchange and supply-side platform built around native inventory, with a public developer surface in two parts. The TripleLift Exchange (TLX) is an IAB OpenRTB 2.x server-to-server auction endpoint for native, banner, video and connected TV, geo-load balanced across four AWS regions, with user-sync endpoints carrying GDPR TCF, us_privacy and GPP consent signals and SKAdNetwork support for iOS attribution. The TripleLift Reporting API is a GraphQL API for publishers and supply partners covering standard and CTV network reporting, with synchronous cursor-paginated queries and asynchronous CSV export by pre-signed download or email. TripleLift also publishes sellers.json, a component-level status page, a dated Reporting API changelog, and Prebid.js and Prebid Server bid adapters.
finops:
- has_sources: true
  method: derived
  name: TripleLift Finops
  primary_unit: ''
  service_category: ''
  slug: triplelift-finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/triplelift.png
jsonld:
- class_count: 62
  name: Triplelift Context
  property_count: 0
  slug: triplelift-context
layout: provider
mcp_servers:
- description: Three live Model Context Protocol endpoints were found on TripleLift-controlled hosts. Two are documentation servers provisioned by ReadMe on TripleLift's own docs domains; one is a WordPress MCP serv
  name: TripleLift MCP Servers
  slug: triplelift-mcp-servers
modified: '2026-08-12'
name: TripleLift
nav: Providers
network: true
overview: 'TripleLift is listed with 2 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Programmatic Advertising, Native Advertising, Ad Exchange, OpenRTB, and Header Bidding.


  The TripleLift catalog on APIs.io includes 1 JSON-LD context.


  TripleLift''s developer surface includes documentation, engineering blog, pricing, API reference, support, authentication, changelog, and 26 more developer resources.'
plans:
- name: TripleLift Plans Pricing
  plan_count: 0
  slug: triplelift-plans-pricing
random_paper: 7
rate_limits:
- limit_count: 2
  name: TripleLift Rate Limits
  slug: triplelift-rate-limits
scopes:
- name: TripleLift Scopes
  scope_count: 51
  slug: triplelift-scopes
  summary_line: 51 scopes
score:
  band: thin
  composite: 33.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.24
      facet: regulatory
      mean: 15.1
      score: 30.0
      weight: 0.15
    base: 31.09
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 33.33
  coverage:
    artifact_dirs: 24
    catalog_earned: 53.0
    catalog_earned_first_party: 8.0
    catalog_gap: 62.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 29.8
    contract_governance: 18.2
    contract_quality: 12.7
    developer_ergonomics: 27.3
    discoverability: 75.0
    operational_transparency: 52.4
  previous_composite: 33.3
  provenance:
    conformance: first-party
    mcp: site-plugin
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 30.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/triplelift/triplelift-2026-06-20T195728.png
security:
- kind: authentication
  name: TripleLift Authentication
  slug: triplelift-authentication
  summary_line: 5 schemes
- kind: domain-security
  name: TripleLift Domain Security
  slug: triplelift-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: TripleLift Vulnerability Disclosure
  slug: triplelift-vulnerability-disclosure
  summary_line: Hackerone
- kind: trust-center
  name: TripleLift Trust Center
  slug: triplelift-trust-center
  summary_line: trust center published
skill_count: 3
skills:
- name: triplelift-async-report-export
  slug: triplelift-async-report-export
  url: https://artifacts.apis.io/triplelift/skills/triplelift-async-report-export.md
- name: triplelift-publisher-reporting
  slug: triplelift-publisher-reporting
  url: https://artifacts.apis.io/triplelift/skills/triplelift-publisher-reporting.md
- name: triplelift-tlx-supply-integration
  slug: triplelift-tlx-supply-integration
  url: https://artifacts.apis.io/triplelift/skills/triplelift-tlx-supply-integration.md
slug: triplelift
tags:
- Programmatic Advertising
- Native Advertising
- Ad Exchange
- OpenRTB
- Header Bidding
- Connected TV
- Supply Side Platform
- DSP
- GraphQL
- AdTech
- Publisher Reporting
- Real-Time Bidding
website: https://triplelift.com
---
