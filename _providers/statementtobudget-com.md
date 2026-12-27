---
access_model:
  confidence: low
  label: Freemium · Open access
  onboarding: open
  pricing: freemium
  public: true
  source:
  - plans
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
artifact_total: 3
common:
- group: commercial
  href: https://artifacts.apis.io/statementtobudget-com/plans/statementtobudget-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/statementtobudget-com-plans-pricing.yml
- group: agent
  href: https://artifacts.apis.io/statementtobudget-com/llms/statementtobudget-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/statementtobudget-com-llms.txt
- group: agent
  href: https://artifacts.apis.io/statementtobudget-com/mcp/statementtobudget-com-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/statementtobudget-com-mcp.yml
- group: other
  href: https://artifacts.apis.io/statementtobudget-com/hosts/statementtobudget-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/statementtobudget-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/statementtobudget-com/vendors/statementtobudget-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/statementtobudget-com-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.statementtobudget.com/terms-of-service
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.statementtobudget.com/privacy-policy
- group: commercial
  title: ''
  type: Pricing
  url: https://www.statementtobudget.com/pricing
- group: docs
  title: ''
  type: Documentation
  url: https://www.statementtobudget.com/guides
- group: company
  title: ''
  type: Blog
  url: https://www.statementtobudget.com/blog
- group: start
  title: ''
  type: GettingStarted
  url: https://www.statementtobudget.com/guides/automated-entire-budget-complete-setup
- group: auth
  href: https://artifacts.apis.io/statementtobudget-com/security/statementtobudget-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/statementtobudget-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://statementtobudget.com/
coverage:
  checked: '2026-11-26'
  detail: Documentation is public HTML but no OpenAPI, AsyncAPI, GraphQL, or other machine-readable contract was found.
  evidence:
  - status: 200
    url: https://www.statementtobudget.com/guides
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-25'
description: Statement to Budget provides a web-based tool that converts PDF bank statements into accounting-friendly formats such as QuickBooks CSV, Xero CSV, OFX, Excel, and generic CSV. Users can upload up to three pages for free without signing up, receiving a downloadable file ready for import into budgeting or bookkeeping software. The service emphasizes privacy, does not require an account, and aims to simplify personal finance management by automating data extraction from bank statements.
image: https://www.statementtobudget.com/og-image.png
layout: provider
mcp_servers:
- description: Remote MCP server at www.statementtobudget.com.
  name: Statement to Budget MCP Server
  slug: statementtobudget-com-mcp-yml
modified: '2026-11-25'
name: Statement to Budget
nav: Providers
network: true
overview: 'Statement to Budget is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Bank Statement Conversion, PDF to CSV, QuickBooks, and Xero.


  Statement to Budget''s developer surface includes pricing, documentation, engineering blog, getting-started guide, and 9 more developer resources.'
plans:
- name: Statement to Budget Plans Pricing
  plan_count: 5
  slug: statementtobudget-com-plans-pricing
random_paper: 7
score:
  band: emerging
  composite: 18.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.89
      facet: regulatory
      mean: 20.4
      score: 7.8
      weight: 0.15
    base: 19.88
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 17.99
  coverage:
    artifact_dirs: 11
    catalog_earned: 34.0
    catalog_earned_first_party: 12.0
    catalog_gap: 81.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 51.1
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 23.3
    discoverability: 50.0
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 18.0
  provenance:
    mcp: first-party
  regulatory:
    applies: true
    matched_via: tags
    regime: Banking & Open Finance
    regime_id: banking_open_finance
    score: 7.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Statement to Budget Domain Security
  slug: statementtobudget-com-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: statementtobudget-com
tags:
- Bank Statement Conversion
- PDF to CSV
- QuickBooks
- Xero
website: https://statementtobudget.com/
---
