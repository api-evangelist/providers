---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - authentication
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-ready
  band_gated_from: agent-native
  dimensions:
    agent_card: conformant
    agent_skills: false
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: na
    dynamic_client_registration: true
    error_semantics: derived
    event_surface_described: false
    idempotency: na
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: false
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
  score: 40.8
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 0
  human_in_the_loop: 0
  name: Redbark Agentic Access
  operation_count: 9
  slug: redbark-com-agentic-access
  summary_line: 9 operations
api_count: 1
apis:
- baseURL: https://api.redbark.com/v2
  baseurl_source: declared
  description: The Accounts API from Redbark — 2 operation(s) for accounts.
  name: Redbark Accounts API
  slug: redbark-com-accounts-api
- baseURL: https://api.redbark.com/v2
  baseurl_source: declared
  description: The Balances API from Redbark — 1 operation(s) for balances.
  name: Redbark Balances API
  slug: redbark-com-balances-api
- baseURL: https://api.redbark.com/v2
  baseurl_source: declared
  description: The Categories API from Redbark — 1 operation(s) for categories.
  name: Redbark Categories API
  slug: redbark-com-categories-api
- baseURL: https://api.redbark.com/v2
  baseurl_source: declared
  description: The Connections API from Redbark — 1 operation(s) for connections.
  name: Redbark Connections API
  slug: redbark-com-connections-api
- baseURL: https://api.redbark.com/v2
  baseurl_source: declared
  description: The Health API from Redbark — 1 operation(s) for health.
  name: Redbark Health API
  slug: redbark-com-health-api
- baseURL: https://api.redbark.com/v2
  baseurl_source: declared
  description: The Holdings API from Redbark — 1 operation(s) for holdings.
  name: Redbark Holdings API
  slug: redbark-com-holdings-api
- baseURL: https://api.redbark.com/v2
  baseurl_source: declared
  description: The Trades API from Redbark — 1 operation(s) for trades.
  name: Redbark Trades API
  slug: redbark-com-trades-api
- baseURL: https://api.redbark.com/v2
  baseurl_source: declared
  description: The Transactions API from Redbark — 1 operation(s) for transactions.
  name: Redbark Transactions API
  slug: redbark-com-transactions-api
artifact_total: 14
common:
- group: other
  href: https://artifacts.apis.io/redbark-com/capabilities/redbark-com-capability-edges.yml
  title: Redbark Business Capability Map
  type: CapabilityMap
  url: capabilities/redbark-com-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/redbark-com/agentic-access/redbark-com-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/redbark-com-agentic-access.yml
- group: design
  href: https://artifacts.apis.io/redbark-com/rules/redbark-com-rules.yml
  title: ''
  type: Spectral
  url: rules/redbark-com-rules.yml
- group: auth
  title: ''
  type: Compliance
  url: https://redbark.com/security
- group: design
  href: https://artifacts.apis.io/redbark-com/errors/redbark-com-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/redbark-com-problem-types.yml
- group: design
  href: https://artifacts.apis.io/redbark-com/conformance/redbark-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/redbark-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/redbark-com/llms/redbark-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/redbark-com-llms.txt
- group: other
  href: https://artifacts.apis.io/redbark-com/a2a/redbark-com-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/redbark-com-a2a.yml
- group: agent
  href: https://artifacts.apis.io/redbark-com/well-known/redbark-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/redbark-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/redbark-com/hosts/redbark-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/redbark-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/redbark-com/vendors/redbark-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/redbark-com-vendors.yml
- group: auth
  title: ''
  type: Security
  url: https://redbark.com/security
- group: start
  title: ''
  type: Login
  url: https://app.redbark.com/sign-in
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/redbark-co
- group: start
  title: ''
  type: DeveloperPortal
  url: https://redbark.com/developers
- group: auth
  href: https://artifacts.apis.io/redbark-com/authentication/redbark-com-authentication.yml
  title: ''
  type: Authentication
  url: authentication/redbark-com-authentication.yml
- group: auth
  href: https://artifacts.apis.io/redbark-com/security/redbark-com-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/redbark-com-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/redbark-com/security/redbark-com-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/redbark-com-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/redbark-com/security/redbark-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/redbark-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://redbark.com/
- group: docs
  title: ''
  type: Documentation
  url: https://redbark.com/docs
- group: docs
  title: ''
  type: APIReference
  url: https://redbark.com/docs/api-reference/v2/overview
- group: company
  title: ''
  type: Blog
  url: https://redbark.com/blog
- group: commercial
  title: ''
  type: Pricing
  url: https://redbark.com/pricing
- group: commercial
  title: ''
  type: TermsOfService
  url: https://redbark.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://redbark.com/privacy
created: '2026-11-23'
description: Redbark provides a platform to sync bank and brokerage data from Australia, New Zealand, and the United States into Google Sheets, Notion, Airtable, and other tools. It offers APIs, webhooks, and an MCP for developers to integrate financial data without storing it, enabling budgeting and automation workflows.
image: https://redbark.com/meta.jpg
layout: provider
modified: '2026-11-23'
name: Redbark
nav: Providers
network: true
overview: 'Redbark publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 8 APIs, including Accounts API, Balances API, Categories API, and 5 more. Tagged areas include Finance, Banking, Data Sync, and Automation.


  The Redbark catalog on APIs.io includes 1 Spectral governance ruleset.


  Redbark''s developer surface includes authentication, documentation, API reference, engineering blog, pricing, and 21 more developer resources.'
random_paper: 15
rules:
- authorship: generated
  effective_rule_count: 78
  extends:
  - spectral:oas
  name: Redbark API Rules
  rule_count: 37
  severity_counts:
    error: 31
    hint: 0
    info: 5
    warn: 1
  slug: redbark-com-rules
score:
  band: developing
  composite: 40.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.14
      facet: regulatory
      mean: 20.4
      score: 28.0
      weight: 0.15
    base: 39.58
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 40.72
  coverage:
    artifact_dirs: 19
    catalog_earned: 36.5
    catalog_earned_first_party: 0.0
    catalog_gap: 78.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 48.9
    contract_governance: 18.2
    contract_quality: 45.7
    developer_ergonomics: 39.5
    discoverability: 64.3
    operational_transparency: 14.3
  previous_composite: 40.7
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 0.0
      derived: 0
      marker_coverage: 0.0
      total: 8
    mcp: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Banking & Open Finance
    regime_id: banking_open_finance
    score: 28.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: this provider''s published contracts declare no write operations, and a read-only API cannot create-or-update. Excluded from the denominator, not zeroed.'
    reason: read_only
security:
- kind: authentication
  name: Redbark Authentication
  slug: redbark-com-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: Redbark Domain Security
  slug: redbark-com-domain-security
  summary_line: TLSv1.3 · DMARC
- kind: vulnerability-disclosure
  name: Redbark Vulnerability Disclosure
  slug: redbark-com-vulnerability-disclosure
  summary_line: no policy recorded
- kind: trust-center
  name: Redbark Trust Center
  slug: redbark-com-trust-center
  summary_line: SOC 2
slug: redbark-com
tags:
- Finance
- Banking
- Data Sync
- Automation
website: https://redbark.com/
---
