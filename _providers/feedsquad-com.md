---
access_model:
  confidence: low
  label: Freemium
  onboarding: unknown
  pricing: freemium
  public: false
  source:
  - plans
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-ready
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: false
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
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
    protected_resource_metadata: verified
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 33.8
  scored_at: '2026-12-26'
api_count: 2
apis:
- description: FeedSquad API provides AI marketing automation endpoints as documented.
  name: FeedSquad API
  slug: feedsquad-api
- description: 'FeedSquad API as documented publicly: 1 operations. Contract generated from the documentation by API Evangelist (2026-11-07); not the provider''s own document.'
  name: FeedSquad API
  slug: feedsquad-com-api
artifact_total: 7
common:
- group: commercial
  href: https://artifacts.apis.io/feedsquad-com/plans/feedsquad-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/feedsquad-com-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/feedsquad-com/rules/feedsquad-com-rules.yml
  title: ''
  type: Spectral
  url: rules/feedsquad-com-rules.yml
- group: design
  href: https://artifacts.apis.io/feedsquad-com/vocabulary/feedsquad-com-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/feedsquad-com-vocabulary.yml
- group: operate
  href: https://artifacts.apis.io/feedsquad-com/changelog/feedsquad-com-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/feedsquad-com-changelog.yml
- group: auth
  title: ''
  type: Compliance
  url: https://feedsquad.com/security
- group: design
  href: https://artifacts.apis.io/feedsquad-com/conformance/feedsquad-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/feedsquad-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/feedsquad-com/llms/feedsquad-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/feedsquad-com-llms.txt
- group: auth
  href: https://artifacts.apis.io/feedsquad-com/well-known/feedsquad-com-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/feedsquad-com-security.txt
- group: agent
  href: https://artifacts.apis.io/feedsquad-com/well-known/feedsquad-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/feedsquad-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/feedsquad-com/hosts/feedsquad-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/feedsquad-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/feedsquad-com/vendors/feedsquad-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/feedsquad-com-vendors.yml
- group: operate
  title: ''
  type: StatusPage
  url: https://feedsquad.com/status
- group: auth
  title: ''
  type: Security
  url: https://feedsquad.com/security
- group: company
  title: ''
  type: Newsroom
  url: https://feedsquad.com/press
- group: start
  title: ''
  type: Login
  url: https://feedsquad.com/login
- group: operate
  title: ''
  type: ChangeLog
  url: https://feedsquad.com/changelog
- group: company
  title: ''
  type: Blog
  url: https://feedsquad.com/blog
- group: start
  title: ''
  type: GettingStarted
  url: https://feedsquad.com/docs/quick-start
- group: auth
  href: https://artifacts.apis.io/feedsquad-com/security/feedsquad-com-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/feedsquad-com-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/feedsquad-com/security/feedsquad-com-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/feedsquad-com-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/feedsquad-com/security/feedsquad-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/feedsquad-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://feedsquad.com/
- group: docs
  title: ''
  type: Documentation
  url: https://feedsquad.com/docs
- group: commercial
  title: ''
  type: Pricing
  url: https://feedsquad.com/pricing
- group: commercial
  title: ''
  type: TermsOfService
  url: https://feedsquad.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://feedsquad.com/privacy
- group: operate
  title: ''
  type: Support
  url: https://feedsquad.com/support
coverage:
  checked: '2026-11-07'
  detail: Documentation pages are rendered via JavaScript and no machine‑readable OpenAPI spec was found.
  evidence:
  - status: 200
    url: https://feedsquad.com/docs
  reason: js-rendered-docs
  state: unreadable
created: '2026-11-07'
description: FeedSquad provides an AI-powered marketing team that remembers your business, creating strategic content, posts, and articles in your voice. Founded in 2024 by Ville Ylläsjärvi under Herman Foundry Oy in Lapland, Finland, the service offers a free tier and paid plans starting at €39/month. It integrates with Claude and ChatGPT, offering agents for various marketing tasks, and emphasizes privacy and human approval before publishing.
image: https://feedsquad.com/og?title=FeedSquad%20%C2%B7%20The%20AI%20marketing%20team%20that%20remembers%20your%20business&path=%2F
layout: provider
modified: '2026-11-07'
name: FeedSquad
nav: Providers
network: true
overview: 'FeedSquad is listed with 2 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Artificial Intelligence, Marketing, Content Creation, Finland, and Software-as-a-Service.


  The FeedSquad catalog on APIs.io includes 1 Spectral governance ruleset.


  FeedSquad''s developer surface includes changelog, engineering blog, getting-started guide, documentation, pricing, support, and 21 more developer resources.'
plans:
- name: FeedSquad Plans Pricing
  plan_count: 13
  slug: feedsquad-com-plans-pricing
random_paper: 30
rules:
- authorship: generated
  effective_rule_count: 68
  extends:
  - spectral:oas
  name: FeedSquad API Rules
  rule_count: 27
  severity_counts:
    error: 25
    hint: 0
    info: 1
    warn: 1
  slug: feedsquad-com-rules
score:
  band: developing
  composite: 41.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.7
      facet: regulatory
      mean: 15.1
      score: 33.1
      weight: 0.15
    base: 38.43
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 41.13
  coverage:
    artifact_dirs: 15
    catalog_earned: 49.8
    catalog_earned_first_party: 12.0
    catalog_gap: 65.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 74.5
    contract_governance: 22.0
    contract_quality: 10.7
    developer_ergonomics: 27.9
    discoverability: 76.8
    operational_transparency: 38.1
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - finland
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - europe
    - nordics
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 41.1
  provenance:
    conformance: derived
    contracts:
      callable: 0.0
      derived: 1
      marker_coverage: 100.0
      total: 1
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 33.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: FeedSquad Domain Security
  slug: feedsquad-com-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: FeedSquad Vulnerability Disclosure
  slug: feedsquad-com-vulnerability-disclosure
  summary_line: security.txt · contact published
- kind: trust-center
  name: FeedSquad Trust Center
  slug: feedsquad-com-trust-center
  summary_line: trust center published
slug: feedsquad-com
tags:
- Artificial Intelligence
- Marketing
- Content Creation
- Finland
- Software-as-a-Service
website: https://feedsquad.com/
---
