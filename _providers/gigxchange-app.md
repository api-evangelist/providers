---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: verified
    agentic_access: false
    agentic_commerce: false
    auth_clarity: false
    cli: na
    consent_identity: signal
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: false
    event_surface_described: false
    idempotency: false
    markdown_negotiation: true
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
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 7.7
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: API for GigXchange platform providing booking and payment integration for live‑music marketplace.
  name: GigXchange API
  slug: gigxchange-api
artifact_total: 3
common:
- group: operate
  href: https://artifacts.apis.io/gigxchange-app/changelog/gigxchange-app-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/gigxchange-app-changelog.yml
- group: auth
  href: https://artifacts.apis.io/gigxchange-app/security/gigxchange-app-vulnerability-disclosure.yml
  title: ''
  type: Security
  url: security/gigxchange-app-vulnerability-disclosure.yml
- group: agent
  href: https://artifacts.apis.io/gigxchange-app/llms/gigxchange-app-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/gigxchange-app-llms.txt
- group: auth
  href: https://artifacts.apis.io/gigxchange-app/well-known/gigxchange-app-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/gigxchange-app-security.txt
- group: agent
  href: https://artifacts.apis.io/gigxchange-app/well-known/gigxchange-app-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/gigxchange-app-well-known.yml
- group: other
  href: https://artifacts.apis.io/gigxchange-app/hosts/gigxchange-app-hosts.yml
  title: ''
  type: Hosts
  url: hosts/gigxchange-app-hosts.yml
- group: other
  href: https://artifacts.apis.io/gigxchange-app/vendors/gigxchange-app-vendors.yml
  title: ''
  type: Vendors
  url: vendors/gigxchange-app-vendors.yml
- group: operate
  title: ''
  type: StatusPage
  url: https://gigxchange.app/status
- group: company
  title: ''
  type: Newsroom
  url: https://gigxchange.app/press
- group: start
  title: ''
  type: Login
  url: https://gigxchange.app/login
- group: docs
  title: ''
  type: Documentation
  url: https://gigxchange.app/gigs/guides
- group: operate
  title: ''
  type: ChangeLog
  url: https://gigxchange.app/release-notes
- group: auth
  href: https://artifacts.apis.io/gigxchange-app/security/gigxchange-app-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/gigxchange-app-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/gigxchange-app/security/gigxchange-app-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/gigxchange-app-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://gigxchange.app/
- group: company
  title: ''
  type: About
  url: https://gigxchange.app/about
- group: company
  title: ''
  type: Blog
  url: https://gigxchange.app/blog
- group: operate
  title: ''
  type: HelpCenter
  url: https://gigxchange.app/help
- group: commercial
  title: ''
  type: TermsOfService
  url: https://gigxchange.app/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://gigxchange.app/privacy
- group: agent
  title: Agent Skills Index
  type: AgentSkills
  url: https://gigxchange.app/.well-known/agent-skills/index.json
coverage:
  checked: '2026-11-10'
  detail: The provider's documentation pages contain human‑readable API reference but no published OpenAPI, GraphQL, AsyncAPI or other machine‑readable contract.
  evidence:
  - status: 200
    url: https://gigxchange.app/gigs/guides
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-10'
description: GigXchange is a UK‑based peer‑to‑peer live‑music marketplace that connects artists, venues, agents and promoters. Built by working musicians, it offers free profiles, a gig directory, rate indexes, free tools like contract generators and data reports. The platform aims to simplify booking, payment and collaboration across the live‑music ecosystem.
image: https://gigxchange.app/assets/og/core/home.jpg
layout: provider
modified: '2026-11-10'
name: GigXchange
nav: Providers
network: true
overview: 'GigXchange is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Live Music, Marketplace, Booking, United Kingdom, and Community.


  GigXchange''s developer surface includes changelog, documentation, engineering blog, and 18 more developer resources.'
random_paper: 11
score:
  band: emerging
  composite: 23.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.84
      facet: regulatory
      mean: 15.1
      score: 20.7
      weight: 0.15
    base: 22.69
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 23.53
  coverage:
    artifact_dirs: 12
    catalog_earned: 32.0
    catalog_earned_first_party: 0.0
    catalog_gap: 83.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 27.7
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 22.6
    discoverability: 76.8
    operational_transparency: 38.1
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-kingdom
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - europe
    - united-kingdom-ireland
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 23.5
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 20.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/gigxchange-app/gigxchange-app-2026-12-08T212400.png
security:
- kind: domain-security
  name: GigXchange Domain Security
  slug: gigxchange-app-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: GigXchange Vulnerability Disclosure
  slug: gigxchange-app-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: gigxchange-app
tags:
- Live Music
- Marketplace
- Booking
- United Kingdom
- Community
website: https://gigxchange.app/
---
