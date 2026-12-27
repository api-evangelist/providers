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
  - sandbox
  trial: false
  try_now: false
agent_readiness:
  band: agent-native
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: verified
    event_surface_described: false
    idempotency: verified
    markdown_negotiation: true
    mcp_registry_listing: na
    mcp_server: documented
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
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: served
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 45.6
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 19
  human_in_the_loop: 0
  name: ModernFi Agentic Access
  operation_count: 37
  slug: modernfi-agentic-access
  summary_line: 37 operations · 19 acting
api_count: 1
apis:
- baseURL: https://api.modernfi.com
  baseurl_source: declared
  description: The Accounts API from ModernFi — 5 operation(s) for accounts.
  name: ModernFi Accounts API
  slug: modernfi-accounts-api
- baseURL: https://api.modernfi.com
  baseurl_source: declared
  description: The auth API from ModernFi — 1 operation(s) for auth.
  name: ModernFi Auth API
  slug: modernfi-auth-api
- baseURL: https://api.modernfi.com
  baseurl_source: declared
  description: The customBenchmarks API from ModernFi — 2 operation(s) for custombenchmarks.
  name: ModernFi Custom Benchmarks API
  slug: modernfi-custombenchmarks-api
- baseURL: https://api.modernfi.com
  baseurl_source: declared
  description: The Depositors API from ModernFi — 3 operation(s) for depositors.
  name: ModernFi Depositors API
  slug: modernfi-depositors-api
- baseURL: https://api.modernfi.com
  baseurl_source: declared
  description: The files API from ModernFi — 4 operation(s) for files.
  name: ModernFi Files API
  slug: modernfi-files-api
- baseURL: https://api.modernfi.com
  baseurl_source: declared
  description: The pricingGroups API from ModernFi — 4 operation(s) for pricinggroups.
  name: ModernFi Pricing Groups API
  slug: modernfi-pricinggroups-api
- baseURL: https://api.modernfi.com
  baseurl_source: declared
  description: The Transactions API from ModernFi — 2 operation(s) for transactions.
  name: ModernFi Transactions API
  slug: modernfi-transactions-api
artifact_total: 22
collections:
- collection_type: open
  name: API Reference Accounts API
  slug: open-modernfi-accounts-api
- collection_type: open
  name: API Reference Accounts auth API
  slug: open-modernfi-auth-api
- collection_type: open
  name: API Reference Accounts customBenchmarks API
  slug: open-modernfi-custombenchmarks-api
- collection_type: open
  name: API Reference Accounts Depositors API
  slug: open-modernfi-depositors-api
- collection_type: open
  name: API Reference Accounts files API
  slug: open-modernfi-files-api
- collection_type: open
  name: API Reference Accounts pricingGroups API
  slug: open-modernfi-pricinggroups-api
- collection_type: open
  name: API Reference Accounts Transactions API
  slug: open-modernfi-transactions-api
common:
- group: company
  title: ''
  type: Blog
  url: https://modernfi.com/insights
- group: company
  title: ''
  type: BlogRSS
  url: https://modernfi.com/insights/feed.xml
- group: company
  title: ''
  type: Website
  url: https://www.modernfi.com/
- group: other
  href: https://artifacts.apis.io/modernfi/capabilities/modernfi-capability-edges.yml
  title: ModernFi Business Capability Map
  type: CapabilityMap
  url: capabilities/modernfi-capability-edges.yml
- group: start
  title: ''
  type: DeveloperPortal
  url: https://docs.modernfi.com
- group: docs
  title: ''
  type: Documentation
  url: https://docs.modernfi.com
- group: docs
  title: ''
  type: APIReference
  url: https://docs.modernfi.com/api-reference
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.modernfi.com/modernfi-developer-hub/getting-started
- group: operate
  title: ''
  type: Support
  url: https://modernfi.com/contact
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://modernfi.com/privacy
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/modernfi
- group: operate
  title: ''
  type: StatusPage
  url: https://status.modernfi.com
- group: operate
  title: ''
  type: Deprecation
  url: https://docs.modernfi.com/topics/versioning
- group: operate
  href: https://artifacts.apis.io/modernfi/changelog/modernfi-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/modernfi-changelog.yml
- group: auth
  href: https://artifacts.apis.io/modernfi/authentication/modernfi-authentication.yml
  title: ''
  type: Authentication
  url: authentication/modernfi-authentication.yml
- group: design
  href: https://artifacts.apis.io/modernfi/conventions/modernfi-conventions.yml
  title: ''
  type: Conventions
  url: conventions/modernfi-conventions.yml
- group: design
  href: https://artifacts.apis.io/modernfi/conventions/modernfi-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/modernfi-conventions.yml
- group: design
  href: https://artifacts.apis.io/modernfi/errors/modernfi-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/modernfi-problem-types.yml
- group: design
  href: https://artifacts.apis.io/modernfi/lifecycle/modernfi-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/modernfi-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/modernfi/conformance/modernfi-conformance.yml
  title: ''
  type: Conformance
  url: conformance/modernfi-conformance.yml
- group: design
  href: https://artifacts.apis.io/modernfi/data-model/modernfi-data-model.yml
  title: ''
  type: DataModel
  url: data-model/modernfi-data-model.yml
- group: start
  href: https://artifacts.apis.io/modernfi/sandbox/modernfi-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/modernfi-sandbox.yml
- group: agent
  href: https://artifacts.apis.io/modernfi/mcp/modernfi-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/modernfi-mcp.yml
- group: agent
  href: https://artifacts.apis.io/modernfi/well-known/modernfi-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/modernfi-well-known.yml
- group: other
  href: https://artifacts.apis.io/modernfi/overlays/modernfi-digital-banking-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/modernfi-digital-banking-overlay.yaml
- group: agent
  href: https://artifacts.apis.io/modernfi/llms/modernfi-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/modernfi-llms.txt
- group: agent
  href: https://artifacts.apis.io/modernfi/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: agent
  href: https://artifacts.apis.io/modernfi/agentic-access/modernfi-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/modernfi-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/modernfi/security/modernfi-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/modernfi-domain-security.yml
- group: other
  href: https://artifacts.apis.io/modernfi/privacy/modernfi-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/modernfi-privacy-policy.yml
- group: operate
  href: https://artifacts.apis.io/modernfi/deprecation/modernfi-deprecation-policy.yml
  title: ''
  type: DeprecationSchedule
  url: deprecation/modernfi-deprecation-policy.yml
created: '2026-07-17'
description: ModernFi operates institution-owned deposit networks for U.S. banks and credit unions, giving them infrastructure to grow deposits, extend reciprocal deposit insurance beyond standard FDIC/NCUA limits, optimize funding, and deepen depositor relationships. Its Digital Banking API (v1) lets member institutions programmatically manage deposit accounts, depositors, transaction records and sweeps, monthly statements and files, custom rate benchmarks, and pricing groups — authenticated with OAuth 2.0 client credentials and pulled into treasury, ALCO, risk, and reporting systems. ModernFi is backed by a16z.
image: https://modernfi.com/favicon.ico
layout: provider
mcp_servers:
- description: Official ModernFi documentation MCP server (Fern-hosted). Provides AI-powered search over the ModernFi developer documentation at docs.modernfi.com. This is a docs-search server, not a full API-operat
  name: ModernFi MCP Server
  slug: fern-docs-mcp-server
modified: '2026-10-06'
name: ModernFi
nav: Providers
network: true
overview: 'ModernFi publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 7 APIs, including Accounts API, Auth API, Custom Benchmarks API, and 4 more. Tagged areas include Company, Banking, Deposits, Fintech, and Credit Union.


  The ModernFi catalog on APIs.io includes 1 Spectral governance ruleset.


  ModernFi''s developer surface includes engineering blog, documentation, API reference, getting-started guide, support, changelog, authentication, and 24 more developer resources.'
random_paper: 12
rules:
- authorship: generated
  effective_rule_count: 91
  extends:
  - spectral:oas
  name: ModernFi API Rules
  rule_count: 50
  severity_counts:
    error: 43
    hint: 0
    info: 4
    warn: 3
  slug: modernfi-rules
score:
  band: developing
  composite: 46.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.09
      facet: regulatory
      mean: 20.4
      score: 13.1
      weight: 0.15
    - against: peer mean
      contribution: 2.07
      facet: upsert
      mean: 7.06
      score: 27.8
      weight: 0.1
    base: 45.62
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 46.59
  coverage:
    artifact_dirs: 31
    catalog_earned: 41.5
    catalog_earned_first_party: 0.0
    catalog_gap: 73.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 12.8
    contract_governance: 18.2
    contract_quality: 59.7
    developer_ergonomics: 64.5
    discoverability: 71.7
    operational_transparency: 45.2
  previous_composite: 46.6
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 100.0
      total: 7
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Banking & Open Finance
    regime_id: banking_open_finance
    score: 13.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 27.8
screenshot: https://apis.io/screenshots/modernfi/modernfi-2026-08-07T184015.png
security:
- kind: authentication
  name: ModernFi Authentication
  slug: modernfi-authentication
  summary_line: oauth2/http · 2 schemes
- kind: domain-security
  name: ModernFi Domain Security
  slug: modernfi-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 3
skills:
- name: Onboard a depositor and open a deposit account
  slug: modernfi-onboard-depositor-and-open-account
  url: https://artifacts.apis.io/modernfi/skills/modernfi-onboard-depositor-and-open-account.md
- name: Price accounts with pricing groups and custom benchmarks
  slug: modernfi-price-accounts-with-groups-and-benchmarks
  url: https://artifacts.apis.io/modernfi/skills/modernfi-price-accounts-with-groups-and-benchmarks.md
- name: Record and reconcile account transactions
  slug: modernfi-record-and-reconcile-transactions
  url: https://artifacts.apis.io/modernfi/skills/modernfi-record-and-reconcile-transactions.md
slug: modernfi
tags:
- Company
- Banking
- Deposits
- Fintech
- Credit Union
- Financial Services
- Deposit Network
- Treasury
website: https://www.modernfi.com/
---
