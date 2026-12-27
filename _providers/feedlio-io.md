---
access_model:
  confidence: medium
  label: Freemium · Self-serve signup
  onboarding: self-serve
  pricing: freemium
  public: false
  source:
  - plans
  - authentication
  - security
  trial: false
  try_now: true
agent_readiness:
  band: human-only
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
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 2.5
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 3
common:
- group: commercial
  href: https://artifacts.apis.io/feedlio-io/plans/feedlio-io-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/feedlio-io-plans-pricing.yml
- group: auth
  href: https://artifacts.apis.io/feedlio-io/authentication/feedlio-io-authentication.yml
  title: ''
  type: Authentication
  url: authentication/feedlio-io-authentication.yml
- group: design
  href: https://artifacts.apis.io/feedlio-io/conformance/feedlio-io-conformance.yml
  title: ''
  type: Conformance
  url: conformance/feedlio-io-conformance.yml
- group: agent
  href: https://artifacts.apis.io/feedlio-io/llms/feedlio-io-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/feedlio-io-llms.txt
- group: other
  href: https://artifacts.apis.io/feedlio-io/hosts/feedlio-io-hosts.yml
  title: ''
  type: Hosts
  url: hosts/feedlio-io-hosts.yml
- group: other
  href: https://artifacts.apis.io/feedlio-io/vendors/feedlio-io-vendors.yml
  title: ''
  type: Vendors
  url: vendors/feedlio-io-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://feedlio.io/en/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://feedlio.io/en/privacy-policy
- group: commercial
  title: ''
  type: Pricing
  url: https://feedlio.io/en/pricing
- group: start
  title: ''
  type: Login
  url: https://feedlio.io/en/signin
- group: docs
  title: ''
  type: Documentation
  url: https://learn.feedlio.io/guides/compose
- group: start
  title: ''
  type: DeveloperPortal
  url: https://feedlio.io/en/developers
- group: operate
  title: ''
  type: ChangeLog
  url: https://feedlio.io/en/developers/changelog
- group: company
  title: ''
  type: Blog
  url: https://feedlio.io/en/blog
- group: start
  title: ''
  type: GettingStarted
  url: https://feedlio.io/en/developers/quickstart
- group: auth
  href: https://artifacts.apis.io/feedlio-io/security/feedlio-io-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/feedlio-io-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://feedlio.io/
coverage:
  checked: '2026-11-07'
  detail: Developer docs are served as a JavaScript‑rendered SPA, preventing machine‑readable spec discovery.
  evidence:
  - status: 200
    url: https://feedlio.io/en/developers
  reason: js-rendered-docs
  state: unreadable
created: '2026-11-07'
description: Feedlio is a social media management platform for small businesses, creators, and agencies. It lets users plan, schedule, and publish posts across 13 social platforms, manage a shared inbox, track analytics, and leverage AI writing assistance. The service offers a unified dashboard, AI‑generated captions, and white‑label options, aiming to simplify multi‑channel publishing and engagement.
layout: provider
modified: '2026-11-07'
name: Feedlio
nav: Providers
network: true
overview: 'Feedlio is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Social Media, Software-as-a-Service, Marketing, and Artificial Intelligence.


  Feedlio''s developer surface includes authentication, pricing, documentation, changelog, engineering blog, getting-started guide, and 11 more developer resources.'
plans:
- name: Feedlio Plans Pricing
  plan_count: 5
  slug: feedlio-io-plans-pricing
random_paper: 29
score:
  band: thin
  composite: 30.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.34
      facet: regulatory
      mean: 15.1
      score: 17.4
      weight: 0.15
    base: 30.4
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 30.75
  coverage:
    artifact_dirs: 13
    catalog_earned: 37.0
    catalog_earned_first_party: 12.0
    catalog_gap: 78.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 61.7
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 44.2
    discoverability: 51.8
    operational_transparency: 14.3
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 30.7
  provenance:
    conformance: first-party
    mcp: unknown
  regulatory:
    applies: true
    jurisdictions:
    - jurisdiction: EU
      standard: gdpr
    jurisdictions_satisfied: 1
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 17.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: Feedlio Authentication
  slug: feedlio-io-authentication
  summary_line: 2 schemes
- kind: domain-security
  name: Feedlio Domain Security
  slug: feedlio-io-domain-security
  summary_line: TLSv1.3 · DMARC
slug: feedlio-io
tags:
- Company
- Social Media
- Software-as-a-Service
- Marketing
- Artificial Intelligence
website: https://feedlio.io/
---
