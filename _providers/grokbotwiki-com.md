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
  band: human-only
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: false
    agentic_commerce: false
    auth_clarity: false
    cli: quarter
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
  score: 1.3
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Agent API for submitting and checking Grok Bots, with optional paid upgrade via Stripe. No authentication required.
  name: Grok Bot Wiki API
  slug: grok-bot-wiki-api
artifact_total: 3
common:
- group: commercial
  href: https://artifacts.apis.io/grokbotwiki-com/plans/grokbotwiki-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/grokbotwiki-com-plans-pricing.yml
- group: build
  href: https://artifacts.apis.io/grokbotwiki-com/cli/grokbotwiki-com-cli.yml
  title: ''
  type: CLI
  url: cli/grokbotwiki-com-cli.yml
- group: design
  href: https://artifacts.apis.io/grokbotwiki-com/conformance/grokbotwiki-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/grokbotwiki-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/grokbotwiki-com/llms/grokbotwiki-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/grokbotwiki-com-llms.txt
- group: other
  href: https://artifacts.apis.io/grokbotwiki-com/hosts/grokbotwiki-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/grokbotwiki-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/grokbotwiki-com/vendors/grokbotwiki-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/grokbotwiki-com-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.grokbotwiki.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.grokbotwiki.com/privacy
- group: company
  title: ''
  type: Newsroom
  url: https://www.grokbotwiki.com/bots/for/news
- group: docs
  title: ''
  type: Documentation
  url: https://www.grokbotwiki.com/guides
- group: start
  title: ''
  type: DeveloperPortal
  url: https://www.grokbotwiki.com/bots/for/developer
- group: start
  title: ''
  type: GettingStarted
  url: https://www.grokbotwiki.com/guides/getting-started
- group: docs
  title: ''
  type: APIReference
  url: https://www.grokbotwiki.com/llms.txt
- group: auth
  href: https://artifacts.apis.io/grokbotwiki-com/security/grokbotwiki-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/grokbotwiki-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://grokbotwiki.com/
created: '2026-11-10'
description: Grok Bot Wiki is an independent directory and field guide for Grok Bots, offering thousands of community‑submitted bot templates, daily updates on plans, status, fixes, and workflow recipes with answer keys. It helps users discover, compare, and implement the right Grok Bot for their needs.
image: https://www.grokbotwiki.com/share/home?v=2a8cfdbc2f49
layout: provider
modified: '2026-11-10'
name: Grok Bot Wiki
nav: Providers
network: true
overview: 'Grok Bot Wiki is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Bot, Directory, Community, Templates, and Guides.


  Grok Bot Wiki''s developer surface includes CLI, documentation, getting-started guide, API reference, and 11 more developer resources.'
plans:
- name: Grok Bot Wiki Plans Pricing
  plan_count: 4
  slug: grokbotwiki-com-plans-pricing
random_paper: 0
score:
  band: thin
  composite: 27.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.12
      facet: regulatory
      mean: 15.1
      score: 14.3
      weight: 0.15
    base: 27.5
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 27.38
  coverage:
    artifact_dirs: 13
    catalog_earned: 49.0
    catalog_earned_first_party: 12.0
    catalog_gap: 66.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 42.6
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 46.5
    discoverability: 75.0
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 27.4
  provenance:
    conformance: first-party
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 14.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/grokbotwiki-com/grokbotwiki-com-2026-12-08T213346.png
security:
- kind: domain-security
  name: Grok Bot Wiki Domain Security
  slug: grokbotwiki-com-domain-security
  summary_line: TLSv1.3 · HSTS
slug: grokbotwiki-com
tags:
- Bot
- Directory
- Community
- Templates
- Guides
- Company
website: https://grokbotwiki.com/
---
