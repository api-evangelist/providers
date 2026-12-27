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
    event_surface_described: verified
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: documented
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
  score: 25.9
  scored_at: '2026-12-26'
api_count: 5
apis:
- description: Anonymous, unauthenticated feeds publishing live Second Life grid statistics (grid status, total registered accounts, avatars currently inworld) and LindeX currency-market data (limit and market buy/s
  name: Second Life Live Data Feeds
  slug: second-life-live-data-feeds
- description: Resolves a Second Life username, with an optional last name defaulting to "Resident", to the avatar's agent UUID. A JSON POST authenticated with an api-key header issued from the account console. Rate
  name: Second Life Name to Agent ID API
  slug: second-life-name-to-agent-id-api
- description: 'Registers new Second Life residents from a third-party web page. Capability based — credentials are POSTed to a capability-minting endpoint which returns per-operation unguessable capability URLs for '
  name: Second Life Registration API
  slug: second-life-registration-api
- description: Embeds an interactive map of the Second Life world into a web page. A Leaflet-based JavaScript component (SLMap, gotoSLURL, setView) backed by two JSONP capability endpoints on cap.secondlife.com that
  name: Second Life Map API
  slug: second-life-map-api
- description: 'An outbound webhook that forwards information about every sale made on the Second Life Marketplace to a merchant-configured external URL. Delivers Purchase and Redelivery transaction records carrying '
  name: Second Life Marketplace Automatic Notification System
  slug: second-life-marketplace-automatic-notification-system
artifact_total: 15
asyncapis:
- description: ''
  name: Linden Lab Ans Webhooks
  slug: linden-lab-ans-webhooks
common:
- group: auth
  href: https://artifacts.apis.io/linden-lab/security/linden-lab-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/linden-lab-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://lindenlab.com/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://wiki.secondlife.com/wiki/APIs_and_Web_Services_Portal
- group: docs
  title: ''
  type: Documentation
  url: https://create.secondlife.com/script/lsl-reference/
- group: docs
  title: ''
  type: APIReference
  url: https://wiki.secondlife.com/wiki/Category:APIs
- group: start
  title: ''
  type: GettingStarted
  url: https://create.secondlife.com/script/
- group: operate
  title: ''
  type: Support
  url: https://lindenlab.freshdesk.com/support/home
- group: company
  title: ''
  type: Blog
  url: https://community.secondlife.com/blogs/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/secondlife
- group: commercial
  title: ''
  type: Pricing
  url: https://secondlife.com/premium
- group: start
  title: ''
  type: SignUp
  url: https://join.secondlife.com/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://lindenlab.com/tos
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://lindenlab.com/privacy
- group: operate
  title: ''
  type: StatusPage
  url: https://status.secondlifegrid.net/
- group: operate
  href: https://artifacts.apis.io/linden-lab/changelog/linden-lab-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/linden-lab-changelog.yml
- group: build
  href: https://artifacts.apis.io/linden-lab/packages/linden-lab-packages.yml
  title: ''
  type: Packages
  url: packages/linden-lab-packages.yml
- group: build
  href: https://artifacts.apis.io/linden-lab/packages/linden-lab-packages.yml
  title: ''
  type: SDKs
  url: packages/linden-lab-packages.yml
- group: auth
  href: https://artifacts.apis.io/linden-lab/authentication/linden-lab-authentication.yml
  title: ''
  type: Authentication
  url: authentication/linden-lab-authentication.yml
- group: operate
  href: https://artifacts.apis.io/linden-lab/rate-limits/linden-lab-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/linden-lab-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/linden-lab/plans/linden-lab-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/linden-lab-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/linden-lab/errors/linden-lab-error-codes.yml
  title: ''
  type: ErrorCatalog
  url: errors/linden-lab-error-codes.yml
- group: design
  href: https://artifacts.apis.io/linden-lab/lifecycle/linden-lab-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/linden-lab-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/linden-lab/conventions/linden-lab-conventions.yml
  title: ''
  type: Conventions
  url: conventions/linden-lab-conventions.yml
- group: design
  href: https://artifacts.apis.io/linden-lab/conformance/linden-lab-conformance.yml
  title: ''
  type: Conformance
  url: conformance/linden-lab-conformance.yml
- group: start
  href: https://artifacts.apis.io/linden-lab/sandbox/linden-lab-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/linden-lab-sandbox.yml
- group: design
  href: https://artifacts.apis.io/linden-lab/components/linden-lab-components.yml
  title: ''
  type: Components
  url: components/linden-lab-components.yml
- group: design
  href: https://artifacts.apis.io/linden-lab/data-model/linden-lab-data-model.yml
  title: ''
  type: DataModel
  url: data-model/linden-lab-data-model.yml
- group: build
  href: https://artifacts.apis.io/linden-lab/examples/linden-lab-examples.yml
  title: ''
  type: Examples
  url: examples/linden-lab-examples.yml
- group: design
  href: https://artifacts.apis.io/linden-lab/asyncapi/linden-lab-ans-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/linden-lab-ans-webhooks.yml
- group: agent
  href: https://artifacts.apis.io/linden-lab/llms/linden-lab-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/linden-lab-llms.txt
- group: auth
  href: https://artifacts.apis.io/linden-lab/security/linden-lab-vulnerability-disclosure.yml
  title: ''
  type: Security
  url: security/linden-lab-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/linden-lab/security/linden-lab-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/linden-lab-vulnerability-disclosure.yml
- group: commercial
  href: https://artifacts.apis.io/linden-lab/terms/linden-lab-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/linden-lab-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/linden-lab/privacy/linden-lab-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/linden-lab-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/linden-lab/eligibility/linden-lab-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/linden-lab-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/linden-lab/data-license/linden-lab-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/linden-lab-data-license.yml
created: '2026-08-25'
description: 'Linden Lab is the San Francisco company that created and has continuously operated Second Life since 2003 — the largest and longest-running user-built 3D virtual world, with its own economy, land market and L$ currency. Its public API surface is small and old, documented in prose on the Second Life wiki rather than in any machine-readable contract: anonymous Live Data Feeds publishing grid statistics and LindeX currency-market data, an api-key-authenticated username to agent-UUID lookup, a capability-based Registration API for creating accounts from a third-party site, an embeddable Leaflet-based Map API, and an outbound Marketplace webhook. Linden Lab also publishes the Second Life viewer, the LSL and SLua scripting documentation, and the LLSD serialization libraries on GitHub. It no longer owns Tilia, its former payments subsidiary, which was sold to Thunes in 2024.'
examples:
- key_count: 2
  name: Linden Lab Status
  slug: linden-lab-status
finops:
- has_sources: true
  method: derived
  name: Linden Lab Finops
  primary_unit: ''
  service_category: ''
  slug: linden-lab-finops
  template: true
image: https://cdn.prod.website-files.com/6285718b944b3be2fa795ac1/62d0ba8168ea16a1021fd9e9_ll-webclip.png
layout: provider
modified: '2026-08-25'
name: Linden Lab
nav: Providers
network: true
overview: 'Linden Lab is listed with 5 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Virtual Worlds, Metaverse, Gaming, 3D, and Social.


  The Linden Lab catalog on APIs.io includes 1 event-driven AsyncAPI specification.


  Linden Lab''s developer surface includes documentation, API reference, getting-started guide, support, engineering blog, pricing, signup flow, and 29 more developer resources.'
plans:
- name: Linden Lab Plans Pricing
  plan_count: 4
  slug: linden-lab-plans-pricing
- name: Linden Lab Price Estimates
  plan_count: 0
  slug: linden-lab-price-estimates
random_paper: 22
rate_limits:
- limit_count: 1
  name: Linden Lab Rate Limits
  slug: linden-lab-rate-limits
score:
  band: strong
  composite: 59.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.21
      facet: regulatory
      mean: 15.1
      score: 29.8
      weight: 0.15
    base: 56.84
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 59.04
  coverage:
    artifact_dirs: 30
    catalog_earned: 60.0
    catalog_earned_first_party: 20.0
    catalog_gap: 55.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 74.5
    contract_governance: 4.5
    contract_quality: 45.3
    developer_ergonomics: 69.8
    discoverability: 71.4
    operational_transparency: 69.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-states
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
  previous_composite: 59.0
  provenance:
    conformance: derived
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 29.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/linden-lab/linden-lab-2026-09-02T150256.png
security:
- kind: authentication
  name: Linden Lab Authentication
  slug: linden-lab-authentication
  summary_line: 4 schemes
- kind: domain-security
  name: Linden Lab Domain Security
  slug: linden-lab-domain-security
  summary_line: TLSv1.3 · DMARC
- kind: vulnerability-disclosure
  name: Linden Lab Vulnerability Disclosure
  slug: linden-lab-vulnerability-disclosure
  summary_line: Hackerone
- kind: trust-center
  name: Linden Lab Trust Center
  slug: linden-lab-trust-center
  summary_line: trust center published
slug: linden-lab
tags:
- Virtual Worlds
- Metaverse
- Gaming
- 3D
- Social
- Virtual Economy
- Digital Currency
- Marketplace
- Scripting
- User Generated Content
website: https://lindenlab.com/
---
