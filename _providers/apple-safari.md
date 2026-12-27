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
  - sandbox
  trial: false
  try_now: true
agent_readiness:
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: false
    agentic_commerce: false
    auth_clarity: bearer
    cli: quarter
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
  score: 12.2
  scored_at: '2026-12-26'
api_count: 9
apis:
- description: API for building Safari Web Extensions that extend and customize the browsing experience.
  name: Safari Extensions API
  slug: safari-extensions-api
- description: API for creating app extensions that add features and functionality to Safari on macOS.
  name: Safari App Extensions API
  slug: safari-app-extensions-api
- description: WebKit APIs for interacting with web content, including JavaScript evaluation and DOM manipulation.
  name: Safari Web Content API
  slug: safari-web-content-api
- description: iOS and macOS API for integrating Safari functionality into apps, including Safari View Controller.
  name: Safari Services API
  slug: safari-services-api
- description: API for sending push notifications to users through Safari on macOS, iOS, and iPadOS using the Push API, Notifications API, and Service Workers.
  name: Safari Web Push API
  slug: safari-web-push-api
- description: API for creating content blockers and declarative content blocking rules in Safari web extensions to filter and block web content.
  name: Safari Content Blocking API
  slug: safari-content-blocking-api
- description: APIs and tools for inspecting, debugging, and optimizing web content in Safari, including Web Inspector and the ability to add custom web development tools.
  name: Safari Developer Tools API
  slug: safari-developer-tools-api
- description: API for authenticating users through web services in Safari using ASWebAuthenticationSession, supporting OAuth, passkeys, and WebAuthn standards.
  name: Safari Authentication Services API
  slug: safari-authentication-services-api
- description: JavaScript APIs for implementing Apple Pay payments in Safari, supporting both the Apple Pay JS API and the Payment Request API.
  name: Apple Pay on the Web API
  slug: apple-pay-on-the-web-api
artifact_total: 21
common:
- group: commercial
  href: https://artifacts.apis.io/apple-safari/finops/apple-safari-finops.yml
  title: ''
  type: FinOps
  url: finops/apple-safari-finops.yml
- group: company
  title: ''
  type: Website
  url: https://www.apple.com/
- group: auth
  href: https://artifacts.apis.io/apple-safari/security/apple-safari-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/apple-safari-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/apple-safari/security/apple-safari-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/apple-safari-domain-security.yml
- group: start
  title: ''
  type: DeveloperPortal
  url: https://developer.apple.com/safari/
- group: operate
  title: ''
  type: ReleaseNotes
  url: https://developer.apple.com/documentation/safari-release-notes
- group: other
  title: ''
  type: Resources
  url: https://developer.apple.com/safari/resources/
- group: company
  title: ''
  type: Blog
  url: https://webkit.org/blog/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.webkit.org/
- group: learn
  title: ''
  type: YouTube
  url: https://developer.apple.com/videos/safari-web/
- group: operate
  title: ''
  type: Support
  url: https://developer.apple.com/forums/
- group: other
  title: ''
  type: Features
  url: https://www.apple.com/safari/
- group: other
  title: ''
  type: UseCases
  url: https://developer.apple.com/safari/
- group: build
  title: ''
  type: Integrations
  url: https://developer.apple.com/safari/extensions/
- group: agent
  href: https://artifacts.apis.io/apple-safari/mcp/apple-safari-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/apple-safari-mcp.yml
- group: agent
  href: https://artifacts.apis.io/apple-safari/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: agent
  href: https://artifacts.apis.io/apple-safari/well-known/apple-safari-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/apple-safari-well-known.yml
- group: auth
  href: https://artifacts.apis.io/apple-safari/well-known/apple-safari-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/apple-safari-security.txt
- group: auth
  href: https://artifacts.apis.io/apple-safari/security/apple-safari-vulnerability-disclosure.yml
  title: ''
  type: Security
  url: security/apple-safari-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/apple-safari/security/apple-safari-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/apple-safari-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/apple-safari/security/apple-safari-trust-center.yml
  title: ''
  type: Compliance
  url: security/apple-safari-trust-center.yml
- group: design
  href: https://artifacts.apis.io/apple-safari/conformance/apple-safari-conformance.yml
  title: ''
  type: Conformance
  url: conformance/apple-safari-conformance.yml
- group: build
  href: https://artifacts.apis.io/apple-safari/packages/apple-safari-packages.yml
  title: ''
  type: Packages
  url: packages/apple-safari-packages.yml
- group: build
  href: https://artifacts.apis.io/apple-safari/packages/apple-safari-packages.yml
  title: ''
  type: SDKs
  url: packages/apple-safari-packages.yml
- group: build
  href: https://artifacts.apis.io/apple-safari/cli/apple-safari-cli.yml
  title: ''
  type: CLI
  url: cli/apple-safari-cli.yml
- group: design
  href: https://artifacts.apis.io/apple-safari/components/apple-safari-components.yml
  title: ''
  type: Components
  url: components/apple-safari-components.yml
- group: auth
  href: https://artifacts.apis.io/apple-safari/authentication/apple-safari-authentication.yml
  title: ''
  type: Authentication
  url: authentication/apple-safari-authentication.yml
- group: design
  href: https://artifacts.apis.io/apple-safari/errors/apple-safari-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/apple-safari-problem-types.yml
- group: design
  href: https://artifacts.apis.io/apple-safari/conventions/apple-safari-conventions.yml
  title: ''
  type: Conventions
  url: conventions/apple-safari-conventions.yml
- group: design
  href: https://artifacts.apis.io/apple-safari/lifecycle/apple-safari-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/apple-safari-lifecycle.yml
- group: operate
  title: ''
  type: StatusPage
  url: https://developer.apple.com/system-status/
- group: operate
  href: https://artifacts.apis.io/apple-safari/changelog/apple-safari-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/apple-safari-changelog.yml
- group: start
  href: https://artifacts.apis.io/apple-safari/sandbox/apple-safari-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/apple-safari-sandbox.yml
- group: commercial
  href: https://artifacts.apis.io/apple-safari/plans/apple-safari-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/apple-safari-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/apple-safari/rate-limits/apple-safari-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/apple-safari-rate-limits.yml
- group: agent
  href: https://artifacts.apis.io/apple-safari/llms/apple-safari-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/apple-safari-llms.txt
- group: docs
  title: ''
  type: APIReference
  url: https://developer.apple.com/documentation/safariservices
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/WebKit
- group: commercial
  title: ''
  type: Pricing
  url: https://developer.apple.com/programs/
- group: start
  title: ''
  type: SignUp
  url: https://developer.apple.com/account/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://developer.apple.com/support/terms/apple-developer-agreement/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.apple.com/legal/privacy/
- group: other
  href: https://artifacts.apis.io/apple-safari/compliance/apple-safari-compliance.yml
  title: ''
  type: Attestations
  url: compliance/apple-safari-compliance.yml
created: '2024'
description: Apple's web browser available across macOS, iOS, and iPadOS, providing a fast, efficient, and private browsing experience with features like Intelligent Tracking Prevention, iCloud syncing, and web standards support.
finops:
- has_sources: true
  method: derived
  name: Apple Safari Finops
  primary_unit: membership
  service_category: ''
  slug: apple-safari-finops
  template: false
image: https://www.apple.com/v/safari/q/images/meta/safari__bo5fx1ipmoqq_og.png
layout: provider
mcp_servers:
- description: Apple's first-party Model Context Protocol server for web developers, introduced by WebKit in Safari 27 beta and Safari Technology Preview 247. It connects an MCP-compatible agent to a live Safari bro
  name: Safari MCP server
  slug: safari-mcp-server
modified: '2026-09-07'
name: Apple Safari
nav: Providers
network: true
overview: 'Apple Safari is listed with 9 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Apple, Browser, Privacy, Web Browser, and Web Kit.


  Apple Safari''s developer surface includes release notes, engineering blog, documentation, YouTube channel, support, CLI, authentication, and 36 more developer resources.'
plans:
- name: Apple Safari Plans Pricing
  plan_count: 3
  slug: apple-safari-plans-pricing
- name: Apple Safari Price Estimates
  plan_count: 0
  slug: apple-safari-price-estimates
random_paper: 5
rate_limits:
- limit_count: 6
  name: Apple Safari Rate Limits
  slug: apple-safari-rate-limits
score:
  band: strong
  composite: 56.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 3.24
      facet: regulatory
      mean: 15.1
      score: 36.7
      weight: 0.15
    base: 53.32
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 56.56
  coverage:
    artifact_dirs: 27
    catalog_earned: 67.0
    catalog_earned_first_party: 24.0
    catalog_gap: 48.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 85.1
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 80.8
    discoverability: 86.7
    operational_transparency: 71.4
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-states
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
  previous_composite: 56.6
  provenance:
    conformance: first-party
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 36.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/apple-safari/apple-safari-2026-06-20T172321.png
security:
- kind: authentication
  name: Apple Safari Authentication
  slug: apple-safari-authentication
  summary_line: 4 schemes
- kind: domain-security
  name: Apple Safari Domain Security
  slug: apple-safari-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Apple Safari Vulnerability Disclosure
  slug: apple-safari-vulnerability-disclosure
  summary_line: Hackerone · security.txt · contact published
- kind: trust-center
  name: Apple Safari Trust Center
  slug: apple-safari-trust-center
  summary_line: Common Criteria (CC), Cryptographic module validation (CMVP / FIPS), SOC 3
skill_count: 3
skills:
- name: check-responsive-and-media
  slug: apple-safari-check-responsive-and-media
  url: https://artifacts.apis.io/apple-safari/skills/apple-safari-check-responsive-and-media.md
- name: debug-page-in-safari
  slug: apple-safari-debug-page-in-safari
  url: https://artifacts.apis.io/apple-safari/skills/apple-safari-debug-page-in-safari.md
- name: send-a-web-push
  slug: apple-safari-send-a-web-push
  url: https://artifacts.apis.io/apple-safari/skills/apple-safari-send-a-web-push.md
slug: apple-safari
tags:
- Apple
- Browser
- Privacy
- Web Browser
- Web Kit
website: https://www.apple.com/
---
