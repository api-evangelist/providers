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
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: false
    agentic_commerce: false
    auth_clarity: false
    cli: na
    consent_identity: false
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
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 5.9
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 3
common:
- group: commercial
  href: https://artifacts.apis.io/double-coding-copilot/plans/double-coding-copilot-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/double-coding-copilot-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/double-coding-copilot/changelog/double-coding-copilot-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/double-coding-copilot-changelog.yml
- group: design
  href: https://artifacts.apis.io/double-coding-copilot/lifecycle/double-coding-copilot-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/double-coding-copilot-lifecycle.yml
- group: agent
  href: https://artifacts.apis.io/double-coding-copilot/llms/double-coding-copilot-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/double-coding-copilot-llms.txt
- group: other
  href: https://artifacts.apis.io/double-coding-copilot/a2a/double-coding-copilot-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/double-coding-copilot-a2a.yml
- group: agent
  href: https://artifacts.apis.io/double-coding-copilot/well-known/double-coding-copilot-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/double-coding-copilot-well-known.yml
- group: other
  href: https://artifacts.apis.io/double-coding-copilot/hosts/double-coding-copilot-hosts.yml
  title: ''
  type: Hosts
  url: hosts/double-coding-copilot-hosts.yml
- group: other
  href: https://artifacts.apis.io/double-coding-copilot/vendors/double-coding-copilot-vendors.yml
  title: ''
  type: Vendors
  url: vendors/double-coding-copilot-vendors.yml
- group: build
  href: https://artifacts.apis.io/double-coding-copilot/packages/double-coding-copilot-packages.yml
  title: ''
  type: SDKs
  url: packages/double-coding-copilot-packages.yml
- group: build
  href: https://artifacts.apis.io/double-coding-copilot/packages/double-coding-copilot-packages.yml
  title: ''
  type: Packages
  url: packages/double-coding-copilot-packages.yml
- group: company
  title: ''
  type: Website
  url: https://double.bot
- group: docs
  title: ''
  type: Documentation
  url: https://docs.double.bot/introduction
- group: company
  title: ''
  type: Blog
  url: https://docs.double.bot/blog/posts
- group: commercial
  title: ''
  type: Pricing
  url: https://docs.double.bot/pricing
- group: operate
  title: ''
  type: ChangeLog
  url: https://docs.double.bot/about/change_log
- group: operate
  title: ''
  type: StatusPage
  url: https://status.double.bot/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/DoubleTechnologies
- group: commercial
  title: ''
  type: TermsOfService
  url: https://docs.double.bot/legal/tos
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://docs.double.bot/legal/privacy
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/double-ai/
- group: agent
  title: ''
  type: LLMsTxt
  url: https://docs.double.bot/llms.txt
- group: build
  title: ''
  type: VSCodeExtension
  url: https://marketplace.visualstudio.com/items?itemName=doublebot.doublebot
- group: auth
  href: https://artifacts.apis.io/double-coding-copilot/security/double-coding-copilot-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/double-coding-copilot-domain-security.yml
created: '2026-12-15'
description: Double (double.bot) is an AI coding assistant, backed by Y Combinator, delivered as a Visual Studio Code extension. It offers a sidebar chat with frontier models such as GPT-4o and Claude Sonnet, tab autocomplete, CodeSnap one-click generate/review/apply of code changes, inline edit, custom instructions and keyboard bindings. Double does not document a public developer API; its documentation covers the editor product, pricing and billing.
image: https://i.imgur.com/joMgFQZ.png
layout: provider
modified: '2026-12-15'
name: Double
nav: Providers
network: true
overview: 'Double is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Artificial Intelligence, Coding Assistant, Developer Tools, and Code Completion.


  Double''s developer surface includes changelog, documentation, engineering blog, pricing, and 19 more developer resources.'
plans:
- name: Double Plans Pricing
  plan_count: 2
  slug: double-coding-copilot-plans-pricing
random_paper: 35
rate_limits:
- limit_count: 0
  name: Double Rate Limits
  slug: double-coding-copilot-rate-limits
score:
  band: emerging
  composite: 21.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.84
      facet: regulatory
      mean: 15.1
      score: 9.5
      weight: 0.15
    base: 22.11
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 21.27
  coverage:
    artifact_dirs: 16
    catalog_earned: 35.0
    catalog_earned_first_party: 8.0
    catalog_gap: 80.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 2.1
  facets:
    access_clarity: 42.6
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 18.6
    discoverability: 55.4
    operational_transparency: 33.3
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 19.2
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 9.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Double Domain Security
  slug: double-coding-copilot-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: double-coding-copilot
tags:
- Company
- Artificial Intelligence
- Coding Assistant
- Developer Tools
- Code Completion
- VS Code
- LLM
- Y Combinator
website: https://double.bot
---
