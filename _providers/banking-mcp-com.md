---
access_model:
  confidence: medium
  gated: none
  gated_source:
  - onboarding
  label: Paid · Self-serve signup
  onboarding: self-serve
  pricing: paid
  public: false
  source:
  - plans
  - authentication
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
    protected_resource_metadata: verified
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 22.8
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: BankingMCP is the banking MCP server for your bank accounts. Connect your bank once and ask Claude, ChatGPT, Mistral or Cursor about transactions and balances.
  name: BankingMCP API
  slug: bankingmcp-api
artifact_total: 6
common:
- group: commercial
  href: https://artifacts.apis.io/banking-mcp-com/plans/banking-mcp-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/banking-mcp-com-plans-pricing.yml
- group: build
  href: https://artifacts.apis.io/banking-mcp-com/cli/banking-mcp-com-cli.yml
  title: ''
  type: CLI
  url: cli/banking-mcp-com-cli.yml
- group: auth
  href: https://artifacts.apis.io/banking-mcp-com/authentication/banking-mcp-com-authentication.yml
  title: ''
  type: Authentication
  url: authentication/banking-mcp-com-authentication.yml
- group: design
  href: https://artifacts.apis.io/banking-mcp-com/conformance/banking-mcp-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/banking-mcp-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/banking-mcp-com/llms/banking-mcp-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/banking-mcp-com-llms.txt
- group: agent
  href: https://artifacts.apis.io/banking-mcp-com/mcp/banking-mcp-com-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/banking-mcp-com-mcp.yml
- group: agent
  href: https://artifacts.apis.io/banking-mcp-com/well-known/banking-mcp-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/banking-mcp-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/banking-mcp-com/hosts/banking-mcp-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/banking-mcp-com-hosts.yml
- group: start
  title: ''
  type: Login
  url: https://banking-mcp.com/en/login
- group: auth
  href: https://artifacts.apis.io/banking-mcp-com/security/banking-mcp-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/banking-mcp-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://banking-mcp.com/
- group: docs
  title: ''
  type: Documentation
  url: https://banking-mcp.com/en
- group: commercial
  title: ''
  type: Pricing
  url: https://banking-mcp.com/en/pricing
- group: commercial
  title: ''
  type: TermsOfService
  url: https://banking-mcp.com/en/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://banking-mcp.com/en/privacy
- group: company
  title: ''
  type: Blog
  url: https://banking-mcp.com/en/blog
- group: start
  title: ''
  type: GettingStarted
  url: https://banking-mcp.com/en/setup
- group: other
  title: ''
  type: Image
  url: https://banking-mcp.com/en/opengraph-image?c2e4a0ea31761e41
- group: commercial
  href: https://artifacts.apis.io/banking-mcp-com/terms/banking-mcp-com-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/banking-mcp-com-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/banking-mcp-com/privacy/banking-mcp-com-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/banking-mcp-com-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/banking-mcp-com/eligibility/banking-mcp-com-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/banking-mcp-com-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/banking-mcp-com/ai-preferences/banking-mcp-com-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/banking-mcp-com-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/banking-mcp-com/data-license/banking-mcp-com-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/banking-mcp-com-data-license.yml
coverage:
  checked: '2026-11-02'
  detail: No OpenAPI, AsyncAPI, GraphQL, gRPC, or WSDL contract could be found despite probing documented hosts.
  evidence:
  - status: 404
    url: https://banking-mcp.com/openapi.json
  - status: 0
    url: https://api.banking-mcp.com/openapi.json
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-02'
description: Escher Consulting GmbH develops BankingMCP, a banking MCP server that lets users connect their bank accounts to AI assistants such as Claude, ChatGPT, Mistral, and Cursor. It supports a wide range of German banks and expanding across Europe, offering read‑only access to transaction and balance data. Users can try a free 7‑day trial before a €5 per month subscription. The service emphasizes security, never storing passwords, and plans future payment capabilities with explicit user approval.
image: https://banking-mcp.com/en/opengraph-image?c2e4a0ea31761e41
layout: provider
mcp_servers:
- description: Remote MCP server at banking-mcp.com.
  name: Escher Consulting GmbH MCP Server
  slug: banking-mcp-com-mcp-yml
modified: '2026-11-02'
name: Escher Consulting GmbH
nav: Providers
network: true
overview: 'Escher Consulting GmbH is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Banking, Artificial Intelligence, Finance, Open Banking, and MCP.


  Escher Consulting GmbH''s developer surface includes CLI, authentication, documentation, pricing, engineering blog, getting-started guide, and 17 more developer resources.'
plans:
- name: Escher Consulting GmbH Plans Pricing
  plan_count: 1
  slug: banking-mcp-com-plans-pricing
random_paper: 19
rate_limits:
- limit_count: 0
  name: Escher Consulting GmbH Rate Limits
  slug: banking-mcp-com-rate-limits
score:
  band: thin
  composite: 30.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.78
      facet: regulatory
      mean: 20.4
      score: 15.2
      weight: 0.15
    base: 31.31
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 30.53
  coverage:
    artifact_dirs: 28
    catalog_earned: 40.0
    catalog_earned_first_party: 8.0
    catalog_gap: 75.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 68.1
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 44.2
    discoverability: 66.7
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - europe
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 30.5
  provenance:
    conformance: first-party
    mcp: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Banking & Open Finance
    regime_id: banking_open_finance
    score: 15.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: Escher Consulting GmbH Authentication
  slug: banking-mcp-com-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: Escher Consulting GmbH Domain Security
  slug: banking-mcp-com-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: banking-mcp-com
tags:
- Banking
- Artificial Intelligence
- Finance
- Open Banking
- MCP
- Europe
website: https://banking-mcp.com/
---
