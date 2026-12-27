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
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: false
    agentic_commerce: false
    auth_clarity: served
    cli: quarter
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
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 18.7
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: API reference for Unyly MCP marketplace
  name: Unyly API
  slug: unyly-api
artifact_total: 4
common:
- group: commercial
  href: https://artifacts.apis.io/unyly-org/plans/unyly-org-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/unyly-org-plans-pricing.yml
- group: build
  href: https://artifacts.apis.io/unyly-org/cli/unyly-org-cli.yml
  title: ''
  type: CLI
  url: cli/unyly-org-cli.yml
- group: operate
  href: https://artifacts.apis.io/unyly-org/changelog/unyly-org-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/unyly-org-changelog.yml
- group: agent
  href: https://artifacts.apis.io/unyly-org/llms/unyly-org-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/unyly-org-llms.txt
- group: auth
  href: https://artifacts.apis.io/unyly-org/well-known/unyly-org-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/unyly-org-security.txt
- group: auth
  href: https://artifacts.apis.io/unyly-org/well-known/unyly-org-deploy-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/unyly-org-deploy-security.txt
- group: auth
  href: https://artifacts.apis.io/unyly-org/well-known/unyly-org-app-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/unyly-org-app-security.txt
- group: auth
  href: https://artifacts.apis.io/unyly-org/well-known/unyly-org-api-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/unyly-org-api-security.txt
- group: agent
  href: https://artifacts.apis.io/unyly-org/well-known/unyly-org-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/unyly-org-well-known.yml
- group: other
  href: https://artifacts.apis.io/unyly-org/hosts/unyly-org-hosts.yml
  title: ''
  type: Hosts
  url: hosts/unyly-org-hosts.yml
- group: other
  href: https://artifacts.apis.io/unyly-org/vendors/unyly-org-vendors.yml
  title: ''
  type: Vendors
  url: vendors/unyly-org-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://unyly.org/terms
- group: operate
  title: ''
  type: StatusPage
  url: https://unyly.org/status
- group: auth
  title: ''
  type: Security
  url: https://unyly.org/security
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://unyly.org/privacy
- group: commercial
  title: ''
  type: Pricing
  url: https://unyly.org/pricing
- group: company
  title: ''
  type: Newsroom
  url: https://unyly.org/category/media
- group: start
  title: ''
  type: Login
  url: https://unyly.org/login
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/FasadSalatov
- group: docs
  title: ''
  type: Documentation
  url: https://unyly.org/docs
- group: start
  title: ''
  type: DeveloperPortal
  url: https://unyly.org/for/developers
- group: operate
  title: ''
  type: ChangeLog
  url: https://unyly.org/changelog
- group: company
  title: ''
  type: Blog
  url: https://unyly.org/blog
- group: auth
  href: https://artifacts.apis.io/unyly-org/security/unyly-org-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/unyly-org-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/unyly-org/security/unyly-org-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/unyly-org-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://unyly.org/
coverage:
  detail: the company serves an API surface but requires credentials before any description of it can be read
  evidence:
  - status: 401
    url: https://deploy.unyly.org/mcp
  - status: 200
    url: https://unyly.org/
  reason: partner-login
  state: gated
created: '2026-11-27'
description: Unyly is an MCP marketplace built for builders, offering a catalog of Model Context Protocol servers for Claude. It provides one‑click installation of MCPs without JSON editing, supports monetization via InstaPay, and hosts public API gateways. The platform includes documentation, pricing, a blog, and community resources, aiming to simplify deployment of AI‑driven services.
image: https://unyly.org/en/opengraph-image?a1895a5162d8ae18
layout: provider
modified: '2026-11-27'
name: Unyly
nav: Providers
network: true
overview: 'Unyly is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Catalog, Marketplace, AI Tools, MCP, and Gateways.


  Unyly''s developer surface includes CLI, changelog, pricing, documentation, engineering blog, and 21 more developer resources.'
plans:
- name: Unyly Plans Pricing
  plan_count: 4
  slug: unyly-org-plans-pricing
random_paper: 30
score:
  band: thin
  composite: 33.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.84
      facet: regulatory
      mean: 15.1
      score: 27.4
      weight: 0.15
    base: 31.64
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 33.48
  coverage:
    artifact_dirs: 14
    catalog_earned: 44.0
    catalog_earned_first_party: 12.0
    catalog_gap: 71.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 61.7
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 30.2
    discoverability: 76.8
    operational_transparency: 42.9
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 33.5
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 27.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Unyly Domain Security
  slug: unyly-org-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Unyly Vulnerability Disclosure
  slug: unyly-org-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: unyly-org
tags:
- Catalog
- Marketplace
- AI Tools
- MCP
- Gateways
- Deploy
website: https://unyly.org/
---
