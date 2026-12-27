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
    event_surface_described: verified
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
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 26.0
  scored_at: '2026-12-26'
api_count: 2
apis:
- description: A write-only HTTP collector that ingests customer behavioral events in real time so Movable Ink Studio can use them for targeting and content generation. Callers POST Segment-shaped JSON events (type,
  name: Movable Ink Customer Data API
  slug: customer-data-api
- description: The OpenID Connect provider that fronts the Movable Ink Studio and Da Vinci web application at app.movableink.com. It publishes a full OIDC discovery document and an RFC 8414 authorization-server meta
  name: Movable Ink Platform Identity (OpenID Connect)
  slug: identity
artifact_total: 11
asyncapis:
- description: ''
  name: Movable Ink Webhooks
  slug: movable-ink-webhooks
common:
- group: company
  title: ''
  type: BlogRSS
  url: https://movableink.com/blog/rss.xml
- group: auth
  href: https://artifacts.apis.io/movable-ink/security/movable-ink-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/movable-ink-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/movable-ink/security/movable-ink-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/movable-ink-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://movableink.com/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://sdk-mobile.movableink.com/
- group: docs
  title: ''
  type: Documentation
  url: https://sdk-mobile.movableink.com/
- group: start
  title: ''
  type: GettingStarted
  url: https://sdk-mobile.movableink.com/
- group: operate
  title: ''
  type: Support
  url: https://support.movableink.com/
- group: operate
  title: ''
  type: HelpCenter
  url: https://learning.movableink.com/
- group: company
  title: ''
  type: Blog
  url: https://movableink.com/resources/blog
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/movableink
- group: start
  title: ''
  type: SignUp
  url: https://app.movableink.com/
- group: start
  title: ''
  type: Login
  url: https://app.movableink.com/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://movableink.com/terms-and-conditions
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://movableink.com/privacy-policy
- group: auth
  title: ''
  type: Compliance
  url: https://movableink.com/privacy-security-and-compliance
- group: auth
  href: https://artifacts.apis.io/movable-ink/security/movable-ink-vulnerability-disclosure.yml
  title: ''
  type: Security
  url: security/movable-ink-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/movable-ink/security/movable-ink-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/movable-ink-vulnerability-disclosure.yml
- group: operate
  title: ''
  type: StatusPage
  url: https://status.movableink.com
- group: operate
  href: https://artifacts.apis.io/movable-ink/changelog/movable-ink-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/movable-ink-changelog.yml
- group: design
  href: https://artifacts.apis.io/movable-ink/lifecycle/movable-ink-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/movable-ink-lifecycle.yml
- group: build
  href: https://artifacts.apis.io/movable-ink/packages/movable-ink-packages.yml
  title: ''
  type: Packages
  url: packages/movable-ink-packages.yml
- group: build
  href: https://artifacts.apis.io/movable-ink/packages/movable-ink-packages.yml
  title: ''
  type: SDKs
  url: packages/movable-ink-packages.yml
- group: build
  href: https://artifacts.apis.io/movable-ink/cli/movable-ink-cli.yml
  title: ''
  type: CLI
  url: cli/movable-ink-cli.yml
- group: agent
  href: https://artifacts.apis.io/movable-ink/well-known/movable-ink-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/movable-ink-well-known.yml
- group: agent
  href: https://artifacts.apis.io/movable-ink/llms/movable-ink-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/movable-ink-llms.txt
- group: design
  href: https://artifacts.apis.io/movable-ink/conformance/movable-ink-conformance.yml
  title: ''
  type: Conformance
  url: conformance/movable-ink-conformance.yml
- group: design
  href: https://artifacts.apis.io/movable-ink/conventions/movable-ink-conventions.yml
  title: ''
  type: Conventions
  url: conventions/movable-ink-conventions.yml
- group: auth
  href: https://artifacts.apis.io/movable-ink/authentication/movable-ink-authentication.yml
  title: ''
  type: Authentication
  url: authentication/movable-ink-authentication.yml
- group: auth
  href: https://artifacts.apis.io/movable-ink/scopes/movable-ink-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/movable-ink-scopes.yml
- group: design
  href: https://artifacts.apis.io/movable-ink/errors/movable-ink-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/movable-ink-problem-types.yml
- group: commercial
  href: https://artifacts.apis.io/movable-ink/plans/movable-ink-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/movable-ink-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/movable-ink/rate-limits/movable-ink-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/movable-ink-rate-limits.yml
- group: design
  href: https://artifacts.apis.io/movable-ink/asyncapi/movable-ink-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/movable-ink-webhooks.yml
- group: design
  href: https://artifacts.apis.io/movable-ink/components/movable-ink-components.yml
  title: ''
  type: Components
  url: components/movable-ink-components.yml
- group: commercial
  href: https://artifacts.apis.io/movable-ink/terms/movable-ink-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/movable-ink-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/movable-ink/privacy/movable-ink-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/movable-ink-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/movable-ink/compliance/movable-ink-compliance.yml
  title: ''
  type: Attestations
  url: compliance/movable-ink-compliance.yml
- group: other
  href: https://artifacts.apis.io/movable-ink/eligibility/movable-ink-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/movable-ink-eligibility.yml
created: '2026-08-04'
description: Movable Ink is a New York-headquartered marketing technology company that turns customer data into personalized content across email, mobile and web. Its two products are Studio, which generates composite images and interactive content at the moment a message is opened, and Da Vinci, an AI decisioning layer that chooses what content each customer sees. The integration surface is a write-only Customer Data API that streams behavioral events into Studio, a family of native and wrapper mobile SDKs (iOS, Android, React Native, Cordova, Flutter, Expo), a Studio app toolchain built around the `movable` CLI and the cropduster library, and dozens of ESP/CDP connectors. API reference material is customer-gated; no OpenAPI is published.
finops:
- has_sources: true
  method: derived
  name: Movable Ink Finops
  primary_unit: ''
  service_category: ''
  slug: movable-ink-finops
  template: true
image: https://cdn.prod.website-files.com/6601ecc67f6256b863e8143f/6655e1590788a6b11d9441a3_MovableInk-Share.jpeg
layout: provider
modified: '2026-10-06'
name: Movable Ink
nav: Providers
network: true
overview: 'Movable Ink is listed with 2 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Marketing, Personalization, Email, and Customer Data.


  The Movable Ink catalog on APIs.io includes 1 event-driven AsyncAPI specification.


  Movable Ink''s developer surface includes documentation, getting-started guide, support, engineering blog, signup flow, changelog, CLI, and 32 more developer resources.'
plans:
- name: Movable Ink Plans Pricing
  plan_count: 0
  slug: movable-ink-plans-pricing
random_paper: 29
rate_limits:
- limit_count: 0
  name: Movable Ink Rate Limits
  slug: movable-ink-rate-limits
scopes:
- name: Movable Ink Scopes
  scope_count: 14
  slug: movable-ink-scopes
  summary_line: 14 scopes
score:
  band: developing
  composite: 52.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 4.15
      facet: regulatory
      mean: 15.1
      score: 42.8
      weight: 0.15
    base: 48.77
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 52.93
  coverage:
    artifact_dirs: 29
    catalog_earned: 37.0
    catalog_earned_first_party: 0.0
    catalog_gap: 78.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 50.0
    contract_governance: 18.2
    contract_quality: 39.0
    developer_ergonomics: 65.1
    discoverability: 73.2
    operational_transparency: 50.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-states
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - north-america
  previous_composite: 52.9
  provenance:
    conformance: first-party
  regulatory:
    applies: true
    jurisdictions:
    - jurisdiction: EU
      standard: gdpr
    - jurisdiction: US
      standard: ccpa
    jurisdictions_satisfied: 2
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 42.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/movable-ink/movable-ink-2026-08-07T184344.png
security:
- kind: authentication
  name: Movable Ink Authentication
  slug: movable-ink-authentication
  summary_line: 2 schemes
- kind: domain-security
  name: Movable Ink Domain Security
  slug: movable-ink-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Movable Ink Vulnerability Disclosure
  slug: movable-ink-vulnerability-disclosure
  summary_line: no policy recorded
- kind: trust-center
  name: Movable Ink Trust Center
  slug: movable-ink-trust-center
  summary_line: ISO/IEC 27001, ISO/IEC 27701, ISO/IEC 42001 (AI Management System), SOC 2 Type II, GDPR, CCPA, EU-U.S. Data Privacy Framework (incl. UK Extension and Swiss-U.S. DPF)
slug: movable-ink
tags:
- Company
- Marketing
- Personalization
- Email
- Customer Data
- Mobile SDK
- Artificial Intelligence
- AdTech
- Content
- Event
website: https://movableink.com/
---
