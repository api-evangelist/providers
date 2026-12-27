---
access_model:
  confidence: high
  gated: none
  gated_source:
  - onboarding
  label: Paid · Open access
  onboarding: open
  pricing: paid
  public: true
  source:
  - plans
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
    auth_clarity: served
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: false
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
  score: 8.8
  scored_at: '2026-12-26'
api_count: 3
apis:
- description: Public-facing presence of Electronic Arts. Covers EA's corporate site, consumer game services, the EA app, EA Play subscription, and EA Help support surfaces. EA does not publish a developer API porta
  name: Electronic Arts
  provenance: unpublished
  slug: electronic-arts
- description: 'EA''s account authorization server at accounts.ea.com — the single identity surface behind the EA app, EA''s web properties and the approved EA SPORTS FC Community API partners. EA serves a live OpenID '
  name: EA Account OpenID Connect / OAuth 2.0
  slug: ea-account-connect
- description: 'EA''s only API programme, announced 2026-07-27. A player connects their EA Account to an approved community site through EA''s OAuth login flow and grants that site permission to make specific requests '
  name: EA SPORTS FC Community API
  slug: fc-community-api
artifact_total: 10
common:
- group: operate
  href: https://artifacts.apis.io/electronic-arts/rate-limits/electronic-arts-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/electronic-arts-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/electronic-arts/finops/electronic-arts-finops.yml
  title: ''
  type: FinOps
  url: finops/electronic-arts-finops.yml
- group: auth
  href: https://artifacts.apis.io/electronic-arts/security/electronic-arts-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/electronic-arts-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/electronic-arts/security/electronic-arts-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/electronic-arts-domain-security.yml
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/electronic-arts
- group: company
  title: Electronic Arts Website
  type: Website
  url: https://www.ea.com
- group: operate
  title: EA Help
  type: Support
  url: https://help.ea.com
- group: other
  title: EA Play
  type: Subscription
  url: https://www.ea.com/ea-play
- group: company
  title: EA Investor Relations
  type: InvestorRelations
  url: https://ir.ea.com
- group: company
  title: EA Careers
  type: Careers
  url: https://www.ea.com/careers
- group: build
  title: EA GitHub Organization
  type: GitHubOrganization
  url: https://github.com/electronicarts
- group: company
  title: ''
  type: Blog
  url: https://www.ea.com/news
- group: agent
  href: https://artifacts.apis.io/electronic-arts/well-known/electronic-arts-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/electronic-arts-well-known.yml
- group: auth
  href: https://artifacts.apis.io/electronic-arts/authentication/electronic-arts-authentication.yml
  title: ''
  type: Authentication
  url: authentication/electronic-arts-authentication.yml
- group: auth
  href: https://artifacts.apis.io/electronic-arts/scopes/electronic-arts-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/electronic-arts-scopes.yml
- group: design
  href: https://artifacts.apis.io/electronic-arts/conformance/electronic-arts-conformance.yml
  title: ''
  type: Conformance
  url: conformance/electronic-arts-conformance.yml
- group: design
  href: https://artifacts.apis.io/electronic-arts/conventions/electronic-arts-conventions.yml
  title: ''
  type: Conventions
  url: conventions/electronic-arts-conventions.yml
- group: design
  href: https://artifacts.apis.io/electronic-arts/lifecycle/electronic-arts-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/electronic-arts-lifecycle.yml
- group: build
  href: https://artifacts.apis.io/electronic-arts/packages/electronic-arts-packages.yml
  title: ''
  type: Packages
  url: packages/electronic-arts-packages.yml
- group: commercial
  href: https://artifacts.apis.io/electronic-arts/plans/electronic-arts-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/electronic-arts-plans-pricing.yml
- group: agent
  href: https://artifacts.apis.io/electronic-arts/llms/electronic-arts-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/electronic-arts-llms.txt
- group: operate
  title: EA server status
  type: StatusPage
  url: https://help.ea.com/en/server-status/
- group: operate
  title: EA Online Service Updates (service retirement policy)
  type: Deprecation
  url: https://www.ea.com/service-updates
- group: auth
  title: EA vulnerability disclosure policy
  type: Security
  url: https://www.ea.com/security/disclosure
- group: commercial
  title: EA User Agreement
  type: TermsOfService
  url: https://www.ea.com/legal/user-agreement
- group: commercial
  title: EA Privacy and Cookie Policy
  type: PrivacyPolicy
  url: https://www.ea.com/legal/privacy-and-cookie-policy
- group: commercial
  title: EA Play membership pricing (consumer; no API pricing published)
  type: Pricing
  url: https://www.ea.com/ea-play
- group: commercial
  href: https://artifacts.apis.io/electronic-arts/terms/electronic-arts-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/electronic-arts-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/electronic-arts/privacy/electronic-arts-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/electronic-arts-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/electronic-arts/eligibility/electronic-arts-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/electronic-arts-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/electronic-arts/data-license/electronic-arts-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/electronic-arts-data-license.yml
created: '2026-03-21'
description: Electronic Arts (EA) is a global leader in digital interactive entertainment, developing and delivering games, content, and online services for internet-connected consoles, mobile devices, and personal computers. EA's portfolio includes franchises such as EA SPORTS FC, Madden NFL, Battlefield, The Sims, Apex Legends, and Need for Speed, supported by online services like the EA app, EA Play, and EA Help. EA runs no public developer portal and publishes no OpenAPI, GraphQL, AsyncAPI or gRPC contract. Its one API programme is the EA SPORTS FC Community API, announced 2026-07-27, which lets a player grant an approved community site (FUT.GG, FUTBIN, FUTWIZ) delegated read access to Ultimate Team data through EA's OAuth flow; EA states it is not accepting further partner requests. The only machine-readable documents EA serves anywhere are the OpenID Connect Discovery and RFC 8414 authorization-server metadata on accounts.ea.com, plus the JWKS they reference.
finops:
- has_sources: true
  method: generated
  name: Electronic Arts Finops
  primary_unit: ''
  service_category: Entertainment
  slug: electronic-arts-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/electronic-arts.png
layout: provider
modified: '2026-09-06'
name: Electronic Arts
nav: Providers
network: true
overview: 'Electronic Arts is listed with 2 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Gaming, Video Games, Entertainment, Consumer, and Player Services.


  Electronic Arts'' developer surface includes support, engineering blog, authentication, pricing, and 27 more developer resources.'
plans:
- name: Electronic Arts Plans Pricing
  plan_count: 2
  slug: electronic-arts-plans-pricing
press:
- date: ''
  title: Sent Via email October 28, 2025 Scott Bessent Secretary of ...
  url: https://cwa-union.org/sites/default/files/2025-10/20251028_cwa_letter_to_secretary_bessent.pdf
- date: ''
  title: Stability AI Partners with Electronic Arts on Customizable AI
  url: https://www.linkedin.com/posts/prem-akkaraju-7b10a265_inside-video-game-giant-electronic-arts-activity-7424598337934442497-I3Ck
- date: ''
  title: Mr. Andrew Wilson Chief Executive Officer Electronic Arts, Inc.
  url: https://www.hsgac.senate.gov/wp-content/uploads/2025-10-14-Letter-from-Blumenthal-and-Warren-to-Electronic-Arts-CEO-Andrew-Wilson.pdf
- date: ''
  title: Inside the AI divide roiling video game giant Electronic Arts
  url: https://www.businessinsider.com/inside-ai-divide-roiling-video-game-giant-electronic-arts-2025-10
- date: ''
  title: EA and Stability AI partner to empower artists, designers, ...
  url: https://www.ea.com/news/ea-partners-with-stability-ai
random_paper: 31
rate_limits:
- limit_count: 0
  name: Electronic Arts Rate Limits
  slug: electronic-arts-rate-limits
scopes:
- name: Electronic Arts Scopes
  scope_count: 4
  slug: electronic-arts-scopes
  summary_line: 4 scopes
score:
  band: thin
  composite: 32.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 3.77
      facet: regulatory
      mean: 15.1
      score: 40.2
      weight: 0.15
    base: 29.03
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 32.79
  coverage:
    artifact_dirs: 24
    catalog_earned: 43.0
    catalog_earned_first_party: 8.0
    catalog_gap: 72.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 55.3
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 20.9
    discoverability: 69.6
    operational_transparency: 35.7
  previous_composite: 32.8
  provenance:
    conformance: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 40.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/electronic-arts/electronic-arts-2026-06-20T180553.png
security:
- kind: authentication
  name: Electronic Arts Authentication
  slug: electronic-arts-authentication
  summary_line: 0 schemes
- kind: domain-security
  name: Electronic Arts Domain Security
  slug: electronic-arts-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Electronic Arts Vulnerability Disclosure
  slug: electronic-arts-vulnerability-disclosure
  summary_line: Hackerone
slug: electronic-arts
tags:
- Gaming
- Video Games
- Entertainment
- Consumer
- Player Services
- Fortune 1000
website: https://www.ea.com
---
