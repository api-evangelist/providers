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
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: false
    agentic_commerce: false
    auth_clarity: bearer
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: derived
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: paginated
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 27.7
  scored_at: '2026-12-26'
api_count: 3
apis:
- baseURL: https://api.spindl.xyz/v1
  baseurl_source: declared
  description: Server-side custom event ingestion for attribution.
  name: Spindl Events API
  slug: spindl-events-api
- baseURL: https://api.spindl.xyz/v1
  baseurl_source: declared
  description: Redirect links mapping a Spindl link to a destination URL.
  name: Spindl Short Links API
  slug: spindl-short-links-api
- baseURL: https://e.spindlembed.com/v1
  baseurl_source: declared
  description: Publisher-facing onchain advertising API. Fetch targeted ad recommendations for a wallet address at a named placement, render the returned unit, and post impressions and clicks back to Spindl. Also se
  name: Spindl Ads API
  slug: spindl-ads-api
artifact_total: 13
collections:
- collection_type: open
  name: Spindl Server-to-Server Events API
  slug: open-spindl-events-api
- collection_type: open
  name: Spindl Server-to-Server Events Short Links API
  slug: open-spindl-short-links-api
common:
- group: other
  href: https://artifacts.apis.io/spindl/overlays/spindl-openapi-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/spindl-openapi-overlay.yaml
- group: auth
  href: https://artifacts.apis.io/spindl/security/spindl-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/spindl-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/spindl/authentication/spindl-authentication.yml
  title: ''
  type: Authentication
  url: authentication/spindl-authentication.yml
- group: build
  href: https://artifacts.apis.io/spindl/packages/spindl-packages.yml
  title: ''
  type: Packages
  url: packages/spindl-packages.yml
- group: build
  href: https://artifacts.apis.io/spindl/packages/spindl-packages.yml
  title: ''
  type: SDKs
  url: packages/spindl-packages.yml
- group: agent
  href: https://artifacts.apis.io/spindl/mcp/spindl-mcp.yml
  title: ''
  type: X-MCPServerCandidate
  url: mcp/spindl-mcp.yml
- group: agent
  href: https://artifacts.apis.io/spindl/llms/spindl-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/spindl-llms.txt
- group: design
  href: https://artifacts.apis.io/spindl/conventions/spindl-conventions.yml
  title: ''
  type: Conventions
  url: conventions/spindl-conventions.yml
- group: design
  href: https://artifacts.apis.io/spindl/errors/spindl-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/spindl-problem-types.yml
- group: design
  href: https://artifacts.apis.io/spindl/lifecycle/spindl-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/spindl-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/spindl/conformance/spindl-conformance.yml
  title: ''
  type: Conformance
  url: conformance/spindl-conformance.yml
- group: design
  href: https://artifacts.apis.io/spindl/data-model/spindl-data-model.yml
  title: ''
  type: DataModel
  url: data-model/spindl-data-model.yml
- group: agent
  href: https://artifacts.apis.io/spindl/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/spindl/components/spindl-components.yml
  title: ''
  type: Components
  url: components/spindl-components.yml
- group: commercial
  href: https://artifacts.apis.io/spindl/plans/spindl-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/spindl-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/spindl/rate-limits/spindl-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/spindl-rate-limits.yml
- group: company
  title: ''
  type: Website
  url: https://spindl.xyz
- group: start
  title: ''
  type: DeveloperPortal
  url: https://docs.spindl.xyz
- group: docs
  title: ''
  type: Documentation
  url: https://docs.spindl.xyz
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.spindl.xyz/technical/start-here
- group: company
  title: ''
  type: Blog
  url: https://blog.spindl.xyz
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/spindl-xyz
- group: start
  title: ''
  type: SignUp
  url: https://app.spindl.xyz
- group: operate
  title: ''
  type: Support
  url: https://docs.spindl.xyz/contact-spindl
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://spindl.xyz/privacy-policy
- group: other
  href: https://artifacts.apis.io/spindl/privacy/spindl-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/spindl-privacy-policy.yml
created: '2026-07-17'
description: Spindl is a Web3 growth platform providing onchain attribution, web3-native analytics, audiences, short links, referrals, and ads in one place, helping developers understand where their users come from and how they behave across onchain apps. It offers a JavaScript/HTML SDK, Android and iOS SDKs, and a Server-to-Server REST API for campaign and attribution management, short (redirect) links, server-side custom event ingestion, and daily data exports. Positioned as Web3's answer to Mixpanel and Amplitude, Spindl is used by teams including Uniswap, Base, Safe, and Morpho. A separate publisher-facing Ads API on e.spindlembed.com serves targeted onchain ad recommendations and records impressions and clicks, with a React BannerEmbed component and a hosted iframe as no-code alternatives. Spindl announced in January 2025 that it was joining Coinbase and now operates as a product team inside Base. Originally added to the API Evangelist network as a portfolio-lead stub, now enriched
  from its published developer documentation and live host probes.
image: https://spindl.xyz/favicon.png
layout: provider
modified: '2026-08-13'
name: Spindl
nav: Providers
network: true
overview: 'Spindl is listed with 3 APIs on the [APIs.io](https://apis.io/) network: Events API, Short Links API, and Ads API. Tagged areas include Company, Web3, Attribution, Analytics, and Marketing.


  The Spindl catalog on APIs.io includes 1 Spectral governance ruleset.


  Spindl''s developer surface includes authentication, documentation, getting-started guide, engineering blog, signup flow, support, and 20 more developer resources.'
plans:
- name: Spindl Plans Pricing
  plan_count: 0
  slug: spindl-plans-pricing
random_paper: 10
rate_limits:
- limit_count: 0
  name: Spindl Rate Limits
  slug: spindl-rate-limits
rules:
- authorship: generated
  effective_rule_count: 105
  extends:
  - spectral:oas
  name: Spindl API Rules
  rule_count: 64
  severity_counts:
    error: 59
    hint: 0
    info: 3
    warn: 2
  slug: spindl-rules
score:
  band: thin
  composite: 30.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.31
      facet: regulatory
      mean: 15.1
      score: 17.2
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 30.38
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 29.99
  coverage:
    artifact_dirs: 27
    catalog_earned: 44.5
    catalog_earned_first_party: 0.0
    catalog_gap: 70.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 12.8
    contract_governance: 18.2
    contract_quality: 17.0
    developer_ergonomics: 64.5
    discoverability: 78.6
    operational_transparency: 4.8
  previous_composite: 30.0
  provenance:
    conformance: derived
    contracts:
      callable: 25.0
      derived: 4
      marker_coverage: 100.0
      total: 4
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 17.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/spindl/spindl-2026-08-17T082027.png
security:
- kind: authentication
  name: Spindl Authentication
  slug: spindl-authentication
  summary_line: apiKey · 2 schemes
- kind: domain-security
  name: Spindl Domain Security
  slug: spindl-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 3
skills:
- name: Create and list Spindl tracking links
  slug: spindl-create-tracking-link
  url: https://artifacts.apis.io/spindl/skills/spindl-create-tracking-link.md
- name: Send server-side custom events to Spindl
  slug: spindl-send-custom-events
  url: https://artifacts.apis.io/spindl/skills/spindl-send-custom-events.md
- name: Serve a Spindl ad unit and record the impression
  slug: spindl-serve-and-track-ads
  url: https://artifacts.apis.io/spindl/skills/spindl-serve-and-track-ads.md
slug: spindl
tags:
- Company
- Web3
- Attribution
- Analytics
- Marketing
- Growth
- SDK
website: https://spindl.xyz
---
