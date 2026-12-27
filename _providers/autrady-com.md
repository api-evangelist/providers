---
access_model:
  confidence: medium
  label: Paid · Open access
  onboarding: open
  pricing: paid
  public: true
  source:
  - plans
  - authentication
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
    mcp_registry_listing: hosted
    mcp_server: documented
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
  score: 4.7
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 4
common:
- group: commercial
  href: https://artifacts.apis.io/autrady-com/plans/autrady-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/autrady-com-plans-pricing.yml
- group: agent
  href: https://artifacts.apis.io/autrady-com/llms/autrady-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/autrady-com-llms.txt
- group: build
  href: https://artifacts.apis.io/autrady-com/mcp/autrady-com-tool-crosswalk.yml
  title: ''
  type: ToolCrosswalk
  url: mcp/autrady-com-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/autrady-com/mcp/autrady-com-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/autrady-com-mcp.yml
- group: other
  href: https://artifacts.apis.io/autrady-com/hosts/autrady-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/autrady-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/autrady-com/vendors/autrady-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/autrady-com-vendors.yml
- group: auth
  href: https://artifacts.apis.io/autrady-com/security/autrady-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/autrady-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://autrady.com/
- group: start
  title: ''
  type: GettingStarted
  url: https://autrady.com/#how-it-works
- group: commercial
  title: ''
  type: Pricing
  url: https://autrady.com/#pricing
- group: operate
  title: ''
  type: Support
  url: https://autrady.com/#faq
- group: commercial
  title: ''
  type: TermsOfService
  url: https://autrady.com/Home/Terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://autrady.com/Home/Privacy
- group: start
  title: ''
  type: SignUp
  url: https://autrady.com/Identity/Account/Login?returnUrl=%2FDatasets
- group: commercial
  href: https://artifacts.apis.io/autrady-com/terms/autrady-com-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/autrady-com-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/autrady-com/privacy/autrady-com-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/autrady-com-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/autrady-com/eligibility/autrady-com-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/autrady-com-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/autrady-com/ai-preferences/autrady-com-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/autrady-com-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/autrady-com/data-license/autrady-com-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/autrady-com-data-license.yml
coverage:
  checked: '2026-11-02'
  detail: Provider's website offers no machine‑readable API specification despite public HTML pages.
  evidence:
  - status: 404
    url: https://autrady.com/openapi.json
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-02'
description: Autrady audits trading strategies. Upload the signals behind a bot, a paid newsletter or your own backtest, and Autrady tests whether they beat the market after trading costs and allowing for luck. 14 days free with no card, then €19 a month including VAT.
image: https://autrady.com/images/og-cover.png
layout: provider
mcp_servers:
- description: Remote MCP server at autrady.com.
  name: Autrady MCP Server
  slug: autrady-com-mcp-yml
modified: '2026-11-02'
name: Autrady
nav: Providers
network: true
overview: 'Autrady is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Finance, Trading, Analytics, Research, and Software.


  Autrady''s developer surface includes getting-started guide, pricing, support, signup flow, and 15 more developer resources.'
plans:
- name: Autrady Plans Pricing
  plan_count: 1
  slug: autrady-com-plans-pricing
random_paper: 6
score:
  band: emerging
  composite: 15.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.58
      facet: regulatory
      mean: 20.6
      score: 10.1
      weight: 0.15
    base: 17.45
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 15.88
  coverage:
    artifact_dirs: 22
    catalog_earned: 35.0
    catalog_earned_first_party: 8.0
    catalog_gap: 80.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 50.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 8.1
    discoverability: 58.3
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 15.9
  provenance:
    conformance: unknown
    mcp: first-party
  regulatory:
    applies: true
    matched_via: weak_tags
    regime: Securities & Market Data
    regime_id: securities_market_data
    score: 10.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: Autrady Authentication
  slug: autrady-com-authentication
  summary_line: 0 schemes
- kind: domain-security
  name: Autrady Domain Security
  slug: autrady-com-domain-security
  summary_line: no transport/DNS hardening detected
slug: autrady-com
tags:
- Finance
- Trading
- Analytics
- Research
- Software
website: https://autrady.com/
---
