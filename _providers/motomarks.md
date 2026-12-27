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
  - scopes
  - rate-limits
  - security
  trial: false
  try_now: true
agent_readiness:
  band: agent-ready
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
  score: 35.6
  scored_at: '2026-12-26'
api_count: 3
apis:
- description: Bearer-authenticated REST/JSON API for listing brands and retrieving full brand detail including color palettes, website, social links, and metadata.
  name: JSON API
  slug: json-api
- description: Token-authenticated global image CDN delivering car logos in full, badge, and wordmark variants across multiple sizes and formats.
  name: Image CDN
  slug: image-cdn
- description: Hosted streamable-HTTP MCP server exposing read-only brand tools, account tools, resources, and prompts. Auth via OAuth 2.1 or Bearer secret key. Registry name io.motomarks/mcp.
  name: MCP Server
  slug: mcp-server
artifact_total: 12
common:
- group: company
  title: ''
  type: Website
  url: https://motomarks.io
- group: auth
  href: https://artifacts.apis.io/motomarks/security/motomarks-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/motomarks-domain-security.yml
- group: agent
  href: https://artifacts.apis.io/motomarks/well-known/motomarks-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/motomarks-well-known.yml
- group: auth
  href: https://artifacts.apis.io/motomarks/authentication/motomarks-authentication.yml
  title: ''
  type: Authentication
  url: authentication/motomarks-authentication.yml
- group: auth
  href: https://artifacts.apis.io/motomarks/scopes/motomarks-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/motomarks-scopes.yml
- group: design
  href: https://artifacts.apis.io/motomarks/conformance/motomarks-conformance.yml
  title: ''
  type: Conformance
  url: conformance/motomarks-conformance.yml
- group: design
  href: https://artifacts.apis.io/motomarks/errors/motomarks-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/motomarks-problem-types.yml
- group: design
  href: https://artifacts.apis.io/motomarks/lifecycle/motomarks-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/motomarks-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/motomarks/conventions/motomarks-conventions.yml
  title: ''
  type: Conventions
  url: conventions/motomarks-conventions.yml
- group: operate
  href: https://artifacts.apis.io/motomarks/changelog/motomarks-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/motomarks-changelog.yml
- group: operate
  title: ''
  type: ChangeLog
  url: https://motomarks.io/changelog
- group: commercial
  href: https://artifacts.apis.io/motomarks/plans/motomarks-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/motomarks-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/motomarks/rate-limits/motomarks-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/motomarks-rate-limits.yml
- group: design
  href: https://artifacts.apis.io/motomarks/data-model/motomarks-data-model.yml
  title: ''
  type: DataModel
  url: data-model/motomarks-data-model.yml
- group: build
  href: https://artifacts.apis.io/motomarks/packages/motomarks-packages.yml
  title: ''
  type: Packages
  url: packages/motomarks-packages.yml
- group: auth
  href: https://artifacts.apis.io/motomarks/security/motomarks-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/motomarks-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/motomarks/security/motomarks-vulnerability-disclosure.yml
  title: ''
  type: Security
  url: security/motomarks-vulnerability-disclosure.yml
- group: docs
  title: ''
  type: APIReference
  url: https://motomarks.io/docs/api-reference
- group: start
  title: ''
  type: GettingStarted
  url: https://motomarks.io/docs
- group: commercial
  title: ''
  type: Pricing
  url: https://motomarks.io/pricing
- group: commercial
  title: ''
  type: TermsOfService
  url: https://motomarks.io/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://motomarks.io/privacy
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/motomarks
- group: commercial
  href: https://artifacts.apis.io/motomarks/terms/motomarks-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/motomarks-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/motomarks/privacy/motomarks-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/motomarks-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/motomarks/eligibility/motomarks-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/motomarks-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/motomarks/ai-preferences/motomarks-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/motomarks-ai-preferences.yml
created: '2026-09-08'
description: A car-manufacturer logo API and image CDN delivering badge, wordmark, and full-logo assets plus structured brand data for 420+ automotive brands. Offers a REST/JSON API, a token-authenticated image CDN, a hosted MCP server, an llms.txt, and published agent skills.
finops:
- has_sources: true
  method: derived
  name: Motomarks Finops
  primary_unit: subscription
  service_category: ''
  slug: motomarks-finops
  template: false
image: https://motomarks.io/favicon.png
layout: provider
mcp_servers:
- description: ''
  name: Motomarks MCP Server
  slug: mcp
modified: '2026-09-09'
name: Motomarks
nav: Providers
network: true
overview: 'Motomarks is listed with 3 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Automotive, Logo, Image CDN, Manufacturer, and Brand Assets.


  Motomarks'' developer surface includes authentication, changelog, API reference, getting-started guide, pricing, and 22 more developer resources.'
plans:
- name: Motomarks Plans Pricing
  plan_count: 4
  slug: motomarks-plans-pricing
- name: Motomarks Price Estimates
  plan_count: 0
  slug: motomarks-price-estimates
random_paper: 29
rate_limits:
- limit_count: 4
  name: Motomarks Rate Limits
  slug: motomarks-rate-limits
score:
  band: developing
  composite: 42.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 3.6
      facet: regulatory
      mean: 15.1
      score: 39.1
      weight: 0.15
    base: 38.76
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 42.36
  coverage:
    artifact_dirs: 28
    catalog_earned: 67.0
    catalog_earned_first_party: 24.0
    catalog_gap: 48.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 70.2
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 46.5
    discoverability: 80.0
    operational_transparency: 57.1
  previous_composite: 42.4
  provenance:
    conformance: first-party
    mcp: first-party
    skills: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 39.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/motomarks/motomarks-2026-10-11T111306.png
security:
- kind: authentication
  name: Motomarks Authentication
  slug: motomarks-authentication
  summary_line: 3 schemes
- kind: domain-security
  name: Motomarks Domain Security
  slug: motomarks-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Motomarks Vulnerability Disclosure
  slug: motomarks-vulnerability-disclosure
  summary_line: Hackerone
skill_count: 1
skills:
- name: find-brand-logo
  slug: motomarks-find-brand-logo
  url: https://artifacts.apis.io/motomarks/skills/motomarks-find-brand-logo.md
slug: motomarks
tags:
- Automotive
- Logo
- Image CDN
- Manufacturer
- Brand Assets
- Image
- CDN
- Developer Tools
- Agent-Native
- MCP
- Reference Data
website: https://motomarks.io
---
