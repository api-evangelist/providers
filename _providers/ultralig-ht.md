---
access_model:
  confidence: high
  gated: none
  gated_source:
  - onboarding
  label: Freemium · Self-serve signup
  onboarding: self-serve
  pricing: freemium
  public: false
  source:
  - plans
  - authentication
  - rate-limits
  - security
  trial: false
  try_now: true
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
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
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
  score: 26.2
  scored_at: '2026-12-26'
api_count: 1
apis:
- baseURL: https://ultralig.ht
  baseurl_source: declared
  description: HTTP API for listing published Ultralight SDK packages (version, channel, platform, edition, build, filename, SHA-256) and downloading a package via a short-lived signed link. Anonymous requests serve
  name: Ultralight SDK Download API
  slug: ultralight-sdk-download-api
artifact_total: 7
common:
- group: agent
  href: https://artifacts.apis.io/ultralig-ht/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: operate
  href: https://artifacts.apis.io/ultralig-ht/rate-limits/ultralig-ht-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/ultralig-ht-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/ultralig-ht/plans/ultralig-ht-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/ultralig-ht-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/ultralig-ht/rules/ultralig-ht-rules.yml
  title: ''
  type: Spectral
  url: rules/ultralig-ht-rules.yml
- group: design
  href: https://artifacts.apis.io/ultralig-ht/vocabulary/ultralig-ht-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/ultralig-ht-vocabulary.yml
- group: operate
  href: https://artifacts.apis.io/ultralig-ht/changelog/ultralig-ht-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/ultralig-ht-changelog.yml
- group: design
  href: https://artifacts.apis.io/ultralig-ht/conventions/ultralig-ht-conventions.yml
  title: ''
  type: Conventions
  url: conventions/ultralig-ht-conventions.yml
- group: auth
  href: https://artifacts.apis.io/ultralig-ht/authentication/ultralig-ht-authentication.yml
  title: ''
  type: Authentication
  url: authentication/ultralig-ht-authentication.yml
- group: design
  href: https://artifacts.apis.io/ultralig-ht/lifecycle/ultralig-ht-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/ultralig-ht-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/ultralig-ht/errors/ultralig-ht-error-codes.yml
  title: ''
  type: ErrorCatalog
  url: errors/ultralig-ht-error-codes.yml
- group: design
  href: https://artifacts.apis.io/ultralig-ht/conformance/ultralig-ht-conformance.yml
  title: ''
  type: Conformance
  url: conformance/ultralig-ht-conformance.yml
- group: other
  href: https://artifacts.apis.io/ultralig-ht/overlays/ultralig-ht-sdk-download-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/ultralig-ht-sdk-download-overlay.yaml
- group: agent
  href: https://artifacts.apis.io/ultralig-ht/llms/ultralig-ht-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/ultralig-ht-llms.txt
- group: agent
  href: https://artifacts.apis.io/ultralig-ht/well-known/ultralig-ht-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/ultralig-ht-well-known.yml
- group: other
  href: https://artifacts.apis.io/ultralig-ht/hosts/ultralig-ht-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/ultralig-ht-hosts.yml
- group: other
  href: https://artifacts.apis.io/ultralig-ht/vendors/ultralig-ht-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/ultralig-ht-vendors.yml
- group: build
  href: https://artifacts.apis.io/ultralig-ht/packages/ultralig-ht-packages.yml
  title: ''
  type: SDKs
  url: packages/ultralig-ht-packages.yml
- group: build
  href: https://artifacts.apis.io/ultralig-ht/packages/ultralig-ht-packages.yml
  title: ''
  type: Packages
  url: packages/ultralig-ht-packages.yml
- group: auth
  href: https://artifacts.apis.io/ultralig-ht/security/ultralig-ht-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/ultralig-ht-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://ultralig.ht
- group: docs
  title: ''
  type: Documentation
  url: https://ultralig.ht/docs/2.0/
- group: docs
  title: ''
  type: APIReference
  url: https://ultralig.ht/api/cpp/2_0_0/
- group: docs
  title: ''
  type: APIReference
  url: https://ultralig.ht/api/c/2_0_0/index.html
- group: start
  title: ''
  type: GettingStarted
  url: https://ultralig.ht/docs/2.0/get-started
- group: operate
  title: ''
  type: ChangeLog
  url: https://ultralig.ht/docs/2.0/changelog
- group: company
  title: ''
  type: Blog
  url: https://ultralig.ht/blog
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/ultralight-ux
- group: start
  title: ''
  type: Login
  url: https://ultralig.ht/login
- group: commercial
  title: ''
  type: Pricing
  url: https://ultralig.ht/pricing
- group: operate
  title: ''
  type: Support
  url: https://ultralig.ht/support
- group: commercial
  title: ''
  type: TermsOfService
  url: https://ultralig.ht/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://ultralig.ht/privacy
- group: operate
  title: ''
  type: Discord
  url: https://chat.ultralig.ht/
- group: operate
  title: ''
  type: HelpCenter
  url: https://help.ultralig.ht/hc/en-us
- group: company
  title: ''
  type: Twitter
  url: https://x.com/ultralight_ux
- group: build
  title: ''
  type: SourceCode
  url: https://github.com/ultralight-ux/Ultralight
- group: docs
  title: ''
  type: Documentation
  url: https://docs.ultralig.ht/docs/get-started
- group: other
  title: ''
  type: DataSubjectRequest
  url: https://ultralig.ht/privacy
- group: operate
  title: ''
  type: SupportLifetime
  url: https://ultralig.ht/pricing
created: '2026-12-24'
description: Ultralight is a GPU-accelerated, WebKit-based HTML renderer for embedding HTML/CSS user interfaces in games and native desktop apps, shipped as a C and C++ SDK for Windows, macOS and Linux (consoles under Enterprise). Its native API exposes the Renderer, Views, DOM and JavaScript bindings, data bindings and pluggable GPU drivers. Alongside the SDK, Ultralight runs a small public HTTP API at ultralig.ht for listing SDK releases and downloading SDK packages from CI, anonymously for the Free edition or with a bearer API key for paid editions. Backed by Y Combinator.
image: https://ultralig.ht/favicon.svg
layout: provider
modified: '2026-12-24'
name: Ultralight
nav: Providers
network: true
overview: 'Ultralight is listed with 1 API on the [APIs.io](https://apis.io/) network: SDK Download API. Tagged areas include Company, HTML Rendering, Game Development, SDK, and C++.


  The Ultralight catalog on APIs.io includes 1 Spectral governance ruleset.


  Ultralight''s developer surface includes changelog, authentication, documentation, API reference, getting-started guide, engineering blog, pricing, and 32 more developer resources.'
plans:
- name: Ultralight Plans Pricing
  plan_count: 4
  slug: ultralig-ht-plans-pricing
random_paper: 13
rate_limits:
- limit_count: 4
  name: Ultralight Rate Limits
  slug: ultralig-ht-rate-limits
rules:
- authorship: generated
  effective_rule_count: 74
  extends:
  - spectral:oas
  name: Ultralight API Rules
  rule_count: 33
  severity_counts:
    error: 31
    hint: 0
    info: 1
    warn: 1
  slug: ultralig-ht-rules
score:
  band: developing
  composite: 44.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.82
      facet: regulatory
      mean: 15.1
      score: 27.2
      weight: 0.15
    base: 42.9
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 44.72
  coverage:
    artifact_dirs: 23
    catalog_earned: 66.8
    catalog_earned_first_party: 24.0
    catalog_gap: 48.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 61.7
    contract_governance: 22.0
    contract_quality: 13.5
    developer_ergonomics: 55.2
    discoverability: 73.2
    operational_transparency: 47.6
  provenance:
    conformance: derived
    contracts:
      callable: 100.0
      derived: 1
      marker_coverage: 100.0
      total: 1
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 27.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: Ultralight Authentication
  slug: ultralig-ht-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: Ultralight Domain Security
  slug: ultralig-ht-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 1
skills:
- name: download-ultralight-sdk-in-ci
  slug: ultralig-ht-download-sdk-in-ci
  url: https://artifacts.apis.io/ultralig-ht/skills/ultralig-ht-download-sdk-in-ci.md
slug: ultralig-ht
tags:
- Company
- HTML Rendering
- Game Development
- SDK
- C++
- Web Kit
- User Interface
- Desktop Apps
website: https://ultralig.ht
---
