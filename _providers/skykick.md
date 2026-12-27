---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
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
  score: 7.7
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: The Partner Integration API is the SkyKick / ConnectWise Cloud Services partner-facing REST API. The provider's own Get Started page documents an OAuth 2.0 client-credentials token exchange at /auth/t
  name: SkyKick Partner Integration API
  slug: skykick-partner-integration-api
artifact_total: 8
common:
- group: company
  title: ''
  type: Blog
  url: https://www.connectwise.com/blog
- group: auth
  href: https://artifacts.apis.io/skykick/security/skykick-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/skykick-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.connectwise.com/platform/bcdr/cloud-backup
- group: start
  title: ''
  type: DeveloperPortal
  url: https://skykick.developer.azure-api.net/
- group: start
  title: ''
  type: GettingStarted
  url: https://skykick.developer.azure-api.net/getstarted
- group: start
  title: ''
  type: Login
  url: https://portal.cloudservices.connectwise.com/
- group: operate
  title: ''
  type: Support
  url: https://www.connectwise.com/support
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/SkyKick
- group: operate
  title: ''
  type: StatusPage
  url: https://status.connectwise.com/
- group: commercial
  title: ''
  type: Pricing
  url: https://www.connectwise.com/pricing
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.connectwise.com/company/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.connectwise.com/company/privacy-policy
- group: auth
  title: ''
  type: TrustCenter
  url: https://trust.connectwise.com/
- group: auth
  href: https://artifacts.apis.io/skykick/authentication/skykick-authentication.yml
  title: ''
  type: Authentication
  url: authentication/skykick-authentication.yml
- group: auth
  href: https://artifacts.apis.io/skykick/scopes/skykick-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/skykick-scopes.yml
- group: design
  href: https://artifacts.apis.io/skykick/conventions/skykick-conventions.yml
  title: ''
  type: Conventions
  url: conventions/skykick-conventions.yml
- group: design
  href: https://artifacts.apis.io/skykick/errors/skykick-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/skykick-problem-types.yml
- group: design
  href: https://artifacts.apis.io/skykick/lifecycle/skykick-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/skykick-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/skykick/conformance/skykick-conformance.yml
  title: ''
  type: Conformance
  url: conformance/skykick-conformance.yml
- group: auth
  title: ''
  type: Compliance
  url: https://www.connectwise.com/company/trust/compliance
- group: auth
  href: https://artifacts.apis.io/skykick/security/skykick-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/skykick-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/skykick/security/skykick-vulnerability-disclosure.yml
  title: ''
  type: Security
  url: security/skykick-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/skykick/security/skykick-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/skykick-trust-center.yml
- group: build
  href: https://artifacts.apis.io/skykick/packages/skykick-packages.yml
  title: ''
  type: Packages
  url: packages/skykick-packages.yml
- group: commercial
  href: https://artifacts.apis.io/skykick/plans/skykick-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/skykick-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/skykick/rate-limits/skykick-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/skykick-rate-limits.yml
- group: agent
  href: https://artifacts.apis.io/skykick/llms/skykick-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/skykick-llms.txt
created: '2026-08-28'
description: 'SkyKick is a Seattle-based cloud automation company whose Microsoft 365 migration, cloud backup, SaaS security and cloud automation products for managed service providers were acquired by ConnectWise in September 2024. The SkyKick brand''s own domain no longer serves a website — skykick.com answers HTTP 404 "Site Not Configured" and www.skykick.com no longer resolves — and the products now ship as ConnectWise Cloud Backup and ConnectWise SaaS Security. The SkyKick Partner Integration API is still live, on ConnectWise Cloud Services: an Azure API Management gateway at apis.cloudservices.connectwise.com, fronted by the ConnectWise Developer Portal running on SkyKick''s own APIM instance (skykick.developer.azure-api.net, also served as developers.cloudservices.connectwise.com). Authentication is OAuth 2.0 client credentials plus an Azure APIM subscription key. The API reference itself is gated: developer access must be provisioned by an administrator inside the Cloud Services
  partner portal, so no OpenAPI, AsyncAPI, MCP server or agent card is published anonymously.'
image: https://avatars.githubusercontent.com/u/15131071?v=4
layout: provider
modified: '2026-10-06'
name: SkyKick
nav: Providers
network: true
overview: 'SkyKick is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Backup, Migration, Microsoft 365, and Managed Service Providers.


  SkyKick''s developer surface includes engineering blog, getting-started guide, support, pricing, authentication, and 22 more developer resources.'
plans:
- name: SkyKick Plans Pricing
  plan_count: 0
  slug: skykick-plans-pricing
random_paper: 1
rate_limits:
- limit_count: 0
  name: SkyKick Rate Limits
  slug: skykick-rate-limits
scopes:
- name: SkyKick Scopes
  scope_count: 2
  slug: skykick-scopes
  summary_line: 2 scopes · clientCredentials
score:
  band: thin
  composite: 34.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 4.45
      facet: regulatory
      mean: 15.1
      score: 44.8
      weight: 0.15
    base: 29.64
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 34.1
  coverage:
    artifact_dirs: 18
    catalog_earned: 37.0
    catalog_earned_first_party: 0.0
    catalog_gap: 78.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 42.6
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 39.5
    discoverability: 73.2
    operational_transparency: 28.6
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-states
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - north-america
  previous_composite: 34.1
  provenance:
    conformance: first-party
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 44.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/skykick/skykick-2026-09-02T155808.png
security:
- kind: authentication
  name: SkyKick Authentication
  slug: skykick-authentication
  summary_line: 2 schemes
- kind: domain-security
  name: SkyKick Domain Security
  slug: skykick-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: SkyKick Vulnerability Disclosure
  slug: skykick-vulnerability-disclosure
  summary_line: Hackerone
- kind: trust-center
  name: SkyKick Trust Center
  slug: skykick-trust-center
  summary_line: ISO/IEC 27001:2013, ISO/IEC 27701:2019, Cloud Security Alliance STAR Level 2, SOC 2, SOC 3
slug: skykick
tags:
- Company
- Backup
- Migration
- Microsoft 365
- Managed Service Providers
- SaaS Security
- Cloud Automation
- Data Protection
- Azure API Management
website: https://www.connectwise.com/platform/bcdr/cloud-backup
---
