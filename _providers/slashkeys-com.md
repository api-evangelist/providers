---
access_model:
  confidence: low
  label: Paid
  onboarding: unknown
  pricing: paid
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
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: false
    cli: na
    consent_identity: signal
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: na
    dynamic_client_registration: false
    error_semantics: derived
    event_surface_described: false
    idempotency: na
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: na
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: paginated
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: na
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 28.7
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 0
  human_in_the_loop: 0
  name: SlashKeys Agentic Access
  operation_count: 5
  slug: slashkeys-com-agentic-access
  summary_line: 5 operations
api_count: 1
apis:
- baseURL: https://slashkeys.com/api/v1
  baseurl_source: declared
  description: The All Time Lows API from SlashKeys, for all time lows.
  name: SlashKeys All Time Lows API
  slug: slashkeys-com-all-time-lows-api
- baseURL: https://slashkeys.com/api/v1
  baseurl_source: declared
  description: The Deals API from SlashKeys, for deals.
  name: SlashKeys Deals API
  slug: slashkeys-com-deals-api
- baseURL: https://slashkeys.com/api/v1
  baseurl_source: declared
  description: The Free Games API from SlashKeys, for free games.
  name: SlashKeys Free Games API
  slug: slashkeys-com-free-games-api
- baseURL: https://slashkeys.com/api/v1
  baseurl_source: declared
  description: The Games API from SlashKeys, for games.
  name: SlashKeys Games API
  slug: slashkeys-com-games-api
- baseURL: https://slashkeys.com/api/v1
  baseurl_source: declared
  description: The Search API from SlashKeys, for search.
  name: SlashKeys Search API
  slug: slashkeys-com-search-api
artifact_total: 9
common:
- group: agent
  href: https://artifacts.apis.io/slashkeys-com/agentic-access/slashkeys-com-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/slashkeys-com-agentic-access.yml
- group: commercial
  href: https://artifacts.apis.io/slashkeys-com/plans/slashkeys-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/slashkeys-com-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/slashkeys-com/rules/slashkeys-com-rules.yml
  title: ''
  type: Spectral
  url: rules/slashkeys-com-rules.yml
- group: agent
  href: https://artifacts.apis.io/slashkeys-com/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/slashkeys-com/errors/slashkeys-com-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/slashkeys-com-problem-types.yml
- group: design
  href: https://artifacts.apis.io/slashkeys-com/conformance/slashkeys-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/slashkeys-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/slashkeys-com/llms/slashkeys-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/slashkeys-com-llms.txt
- group: other
  href: https://artifacts.apis.io/slashkeys-com/hosts/slashkeys-com-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/slashkeys-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/slashkeys-com/vendors/slashkeys-com-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/slashkeys-com-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://slashkeys.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://slashkeys.com/privacy
- group: company
  title: ''
  type: Newsroom
  url: https://slashkeys.com/news
- group: company
  title: ''
  type: Blog
  url: https://slashkeys.com/blog
- group: start
  title: ''
  type: GettingStarted
  url: https://slashkeys.com/guides/baldurs-gate-3/beginner-tips
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/slashkeys
- group: auth
  href: https://artifacts.apis.io/slashkeys-com/security/slashkeys-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/slashkeys-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://slashkeys.com/
- group: docs
  title: ''
  type: Documentation
  url: https://slashkeys.com/developers
- group: docs
  title: ''
  type: APIReference
  url: https://slashkeys.com/developers
created: '2026-12-20'
description: SlashKeys is a free price comparison site for PC and console game keys. It tracks live prices for digital game keys, software licenses, gift cards and subscriptions across 52 stores, offering instant digital delivery without signup. The service covers over 18,600 titles and provides the cheapest buyable offers first, updating continuously to reflect market changes.
image: https://slashkeys.com/og-default.jpg
layout: provider
modified: '2026-12-20'
name: SlashKeys
nav: Providers
network: true
overview: 'SlashKeys publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 5 APIs, including All Time Lows API, Deals API, Free Games API, and 2 more. Tagged areas include Company, Gaming, Price Comparison, and Digital Keys.


  The SlashKeys catalog on APIs.io includes 1 Spectral governance ruleset.


  SlashKeys'' developer surface includes engineering blog, getting-started guide, documentation, API reference, and 15 more developer resources.'
plans:
- name: SlashKeys Plans Pricing
  plan_count: 4
  slug: slashkeys-com-plans-pricing
random_paper: 27
rules:
- authorship: generated
  effective_rule_count: 79
  extends:
  - spectral:oas
  name: SlashKeys API Rules
  rule_count: 38
  severity_counts:
    error: 36
    hint: 0
    info: 1
    warn: 1
  slug: slashkeys-com-rules
score:
  band: thin
  composite: 37.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.05
      facet: regulatory
      mean: 15.1
      score: 15.4
      weight: 0.15
    base: 37.41
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 37.46
  coverage:
    artifact_dirs: 17
    catalog_earned: 48.5
    catalog_earned_first_party: 12.0
    catalog_gap: 66.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 42.6
    contract_governance: 18.2
    contract_quality: 48.7
    developer_ergonomics: 36.5
    discoverability: 66.1
    operational_transparency: 4.8
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 5
    mcp: derived
    skills: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 15.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: this provider''s published contracts declare no write operations, and a read-only API cannot create-or-update. Excluded from the denominator, not zeroed.'
    reason: read_only
security:
- kind: domain-security
  name: SlashKeys Domain Security
  slug: slashkeys-com-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: slashkeys-com
tags:
- Company
- Gaming
- Price Comparison
- Digital Keys
website: https://slashkeys.com/
---
