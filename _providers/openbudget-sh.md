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
- description: API for OpenBudget financial data integration
  name: OpenBudget API
  slug: openbudget-api
artifact_total: 3
common:
- group: commercial
  href: https://artifacts.apis.io/openbudget-sh/plans/openbudget-sh-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/openbudget-sh-plans-pricing.yml
- group: build
  href: https://artifacts.apis.io/openbudget-sh/cli/openbudget-sh-cli.yml
  title: ''
  type: CLI
  url: cli/openbudget-sh-cli.yml
- group: agent
  href: https://artifacts.apis.io/openbudget-sh/llms/openbudget-sh-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/openbudget-sh-llms.txt
- group: agent
  href: https://artifacts.apis.io/openbudget-sh/well-known/openbudget-sh-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/openbudget-sh-well-known.yml
- group: other
  href: https://artifacts.apis.io/openbudget-sh/hosts/openbudget-sh-hosts.yml
  title: ''
  type: Hosts
  url: hosts/openbudget-sh-hosts.yml
- group: other
  href: https://artifacts.apis.io/openbudget-sh/vendors/openbudget-sh-vendors.yml
  title: ''
  type: Vendors
  url: vendors/openbudget-sh-vendors.yml
- group: auth
  title: ''
  type: Security
  url: https://www.openbudget.sh/security
- group: docs
  title: ''
  type: Documentation
  url: https://www.openbudget.sh/guides
- group: auth
  href: https://artifacts.apis.io/openbudget-sh/security/openbudget-sh-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/openbudget-sh-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.openbudget.sh/
- group: commercial
  title: ''
  type: Pricing
  url: https://www.openbudget.sh/pricing
- group: company
  title: ''
  type: Blog
  url: https://www.openbudget.sh/blog
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.openbudget.sh/privacy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.openbudget.sh/terms
- group: operate
  title: ''
  type: Support
  url: https://www.openbudget.sh/contact
coverage:
  checked: '2026-11-20'
  detail: Guides page is a JavaScript‑rendered Next.js site with no static OpenAPI spec discovered
  evidence:
  - status: 200
    url: https://www.openbudget.sh/guides
  reason: js-rendered-docs
  state: unreadable
created: '2026-11-19'
description: OpenBudget connects your bank accounts to AI assistants via Plaid, offering real‑time financial data in spreadsheets and chat. The service provides a single subscription plan, no ads, and guarantees data never leaves the bank. It supports Claude, ChatGPT, Google Sheets, Excel, and over 10,000 US banks, aiming to make personal finance answerable through AI.
image: https://www.openbudget.sh/opengraph-image-4usi79?a1bf40453159d07c
layout: provider
modified: '2026-11-19'
name: OpenBudget
nav: Providers
network: true
overview: 'OpenBudget is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Finance, Artificial Intelligence, Personal Finance, Banking, and Automation.


  OpenBudget''s developer surface includes CLI, documentation, pricing, engineering blog, support, and 10 more developer resources.'
plans:
- name: OpenBudget Plans Pricing
  plan_count: 2
  slug: openbudget-sh-plans-pricing
random_paper: 13
score:
  band: emerging
  composite: 20.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.67
      facet: regulatory
      mean: 20.4
      score: 15.9
      weight: 0.15
    base: 21.31
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 20.63
  coverage:
    artifact_dirs: 11
    catalog_earned: 40.0
    catalog_earned_first_party: 8.0
    catalog_gap: 75.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 42.6
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 25.6
    discoverability: 64.3
    operational_transparency: 9.5
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 20.6
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: tags
    regime: Banking & Open Finance
    regime_id: banking_open_finance
    score: 15.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: OpenBudget Domain Security
  slug: openbudget-sh-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: openbudget-sh
tags:
- Finance
- Artificial Intelligence
- Personal Finance
- Banking
- Automation
website: https://www.openbudget.sh/
---
