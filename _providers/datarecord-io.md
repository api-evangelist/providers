---
access_model:
  confidence: high
  label: Paid
  onboarding: unknown
  pricing: paid
  public: false
  source:
  - plans
  - authentication
  - rate-limits
  - security
  - sandbox
  trial: false
  try_now: false
agent_readiness:
  band: agent-ready
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: bearer
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: na
    dynamic_client_registration: false
    error_semantics: documented
    event_surface_described: false
    idempotency: na
    markdown_negotiation: na
    mcp_registry_listing: hosted
    mcp_server: documented
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: na
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 32.7
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 0
  human_in_the_loop: 0
  name: DataRecord Agentic Access
  operation_count: 11
  slug: datarecord-io-agentic-access
  summary_line: 11 operations
api_count: 2
apis:
- description: 'Remote, read-only MCP server (streamable HTTP) that lets an AI assistant list categories, search rows, fetch a record, read changes and build export links using the same API key, plan, quota and rate '
  name: DataRecord MCP Server
  slug: datarecord-mcp-server
- baseURL: https://datarecord.io
  baseurl_source: declared
  description: Collected snapshots per category, read with a bearer key (demo sample without one).
  name: DataRecord Category API
  slug: datarecord-io-category-api-api
- baseURL: https://datarecord.io
  baseurl_source: declared
  description: The Changes API from DataRecord, for changes.
  name: DataRecord Changes API
  slug: datarecord-io-changes-api
- baseURL: https://datarecord.io
  baseurl_source: declared
  description: The DataRecord API API from DataRecord, for datarecord api.
  name: DataRecord DataRecord API
  slug: datarecord-io-datarecord-api-api
- baseURL: https://datarecord.io
  baseurl_source: declared
  description: The Datasets API from DataRecord, for datasets.
  name: DataRecord Datasets API
  slug: datarecord-io-datasets-api
- baseURL: https://datarecord.io
  baseurl_source: declared
  description: Keyless demo endpoints returning samples and examples.
  name: DataRecord Demo API
  slug: datarecord-io-demo-api
- baseURL: https://datarecord.io
  baseurl_source: declared
  description: The Export API from DataRecord, for export.
  name: DataRecord Export API
  slug: datarecord-io-export-api
- baseURL: https://datarecord.io
  baseurl_source: declared
  description: The History API from DataRecord, for history.
  name: DataRecord History API
  slug: datarecord-io-history-api
- baseURL: https://datarecord.io
  baseurl_source: declared
  description: The Meta API from DataRecord, for meta.
  name: DataRecord Meta API
  slug: datarecord-io-meta-api
- baseURL: https://datarecord.io
  baseurl_source: declared
  description: The Search API from DataRecord, for search.
  name: DataRecord Search API
  slug: datarecord-io-search-api
- baseURL: https://datarecord.io
  baseurl_source: declared
  description: The Stats API from DataRecord, for stats.
  name: DataRecord Stats API
  slug: datarecord-io-stats-api
artifact_total: 22
common:
- group: agent
  href: https://artifacts.apis.io/datarecord-io/agentic-access/datarecord-io-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/datarecord-io-agentic-access.yml
- group: operate
  href: https://artifacts.apis.io/datarecord-io/rate-limits/datarecord-io-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/datarecord-io-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/datarecord-io/plans/datarecord-io-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/datarecord-io-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/datarecord-io/rules/datarecord-io-rules.yml
  title: ''
  type: Spectral
  url: rules/datarecord-io-rules.yml
- group: design
  href: https://artifacts.apis.io/datarecord-io/vocabulary/datarecord-io-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/datarecord-io-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/datarecord-io/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: operate
  href: https://artifacts.apis.io/datarecord-io/changelog/datarecord-io-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/datarecord-io-changelog.yml
- group: design
  href: https://artifacts.apis.io/datarecord-io/conventions/datarecord-io-conventions.yml
  title: ''
  type: Conventions
  url: conventions/datarecord-io-conventions.yml
- group: start
  href: https://artifacts.apis.io/datarecord-io/sandbox/datarecord-io-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/datarecord-io-sandbox.yml
- group: auth
  href: https://artifacts.apis.io/datarecord-io/security/datarecord-io-vulnerability-disclosure.yml
  title: ''
  type: Security
  url: security/datarecord-io-vulnerability-disclosure.yml
- group: design
  href: https://artifacts.apis.io/datarecord-io/lifecycle/datarecord-io-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/datarecord-io-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/datarecord-io/errors/datarecord-io-error-codes.yml
  title: ''
  type: ErrorCatalog
  url: errors/datarecord-io-error-codes.yml
- group: design
  href: https://artifacts.apis.io/datarecord-io/errors/datarecord-io-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/datarecord-io-problem-types.yml
- group: design
  href: https://artifacts.apis.io/datarecord-io/conformance/datarecord-io-conformance.yml
  title: ''
  type: Conformance
  url: conformance/datarecord-io-conformance.yml
- group: other
  href: https://artifacts.apis.io/datarecord-io/overlays/datarecord-io-openapi-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/datarecord-io-openapi-overlay.yaml
- group: agent
  href: https://artifacts.apis.io/datarecord-io/llms/datarecord-io-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/datarecord-io-llms.txt
- group: build
  href: https://artifacts.apis.io/datarecord-io/mcp/datarecord-io-tool-crosswalk.yml
  title: ''
  type: X-ToolCrosswalk
  url: mcp/datarecord-io-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/datarecord-io/mcp/datarecord-io-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/datarecord-io-mcp.yml
- group: auth
  href: https://artifacts.apis.io/datarecord-io/well-known/datarecord-io-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/datarecord-io-security.txt
- group: agent
  href: https://artifacts.apis.io/datarecord-io/well-known/datarecord-io-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/datarecord-io-well-known.yml
- group: other
  href: https://artifacts.apis.io/datarecord-io/hosts/datarecord-io-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/datarecord-io-hosts.yml
- group: other
  href: https://artifacts.apis.io/datarecord-io/vendors/datarecord-io-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/datarecord-io-vendors.yml
- group: company
  title: ''
  type: Newsroom
  url: https://datarecord.io/datasets/media
- group: auth
  href: https://artifacts.apis.io/datarecord-io/authentication/datarecord-io-authentication.yml
  title: ''
  type: Authentication
  url: authentication/datarecord-io-authentication.yml
- group: auth
  href: https://artifacts.apis.io/datarecord-io/security/datarecord-io-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/datarecord-io-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/datarecord-io/security/datarecord-io-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/datarecord-io-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://datarecord.io/
- group: docs
  title: ''
  type: Documentation
  url: https://datarecord.io/docs/
- group: docs
  title: ''
  type: APIReference
  url: https://datarecord.io/docs/
- group: start
  title: ''
  type: GettingStarted
  url: https://datarecord.io/docs/quickstart
- group: commercial
  title: ''
  type: Pricing
  url: https://datarecord.io/pricing
- group: start
  title: ''
  type: Login
  url: https://datarecord.io/account
- group: operate
  title: ''
  type: ChangeLog
  url: https://datarecord.io/changelog
- group: commercial
  title: ''
  type: TermsOfService
  url: https://datarecord.io/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://datarecord.io/privacy
- group: operate
  title: ''
  type: Support
  url: https://datarecord.io/contact
- group: company
  title: ''
  type: About
  url: https://datarecord.io/about
- group: operate
  title: ''
  type: FAQ
  url: https://datarecord.io/faq
- group: other
  title: ''
  type: X-AcceptableUsePolicy
  url: https://datarecord.io/acceptable-use
- group: other
  title: ''
  type: X-RefundPolicy
  url: https://datarecord.io/refunds
- group: other
  title: ''
  type: DataSubjectRequest
  url: https://datarecord.io/privacy
created: '2026-12-24'
description: DataRecord sells structured web datasets - dated snapshots of e-commerce prices and stock, job postings, real estate listings, hotel and flight fares, local business listings, company register data and other categories collected from public pages and open data - read through a bearer-key REST API, a remote read-only MCP server, or bought as CSV/JSONL data packs and custom collections. A keyless demo API serves samples, and a search results (SERP) API is listed as early access. DataRecord is operated by Linkin Black Or White Ltd., Hong Kong.
image: https://datarecord.io/og-card.png
layout: provider
mcp_servers:
- description: Remote MCP server at datarecord.io over streamable HTTP requiring an API key; 5 tools listed.
  name: DataRecord MCP Server
  slug: datarecord
modified: '2026-12-24'
name: DataRecord
nav: Providers
network: true
overview: 'DataRecord publishes 2 API contracts, indexed on the [APIs.io](https://apis.io/) network as 11 APIs, including Category API, Changes API, DataRecord API, and 8 more. Tagged areas include Company, Web Data, Datasets, Price Data, and Job Postings.


  The DataRecord catalog on APIs.io includes 1 Spectral governance ruleset.


  DataRecord''s developer surface includes changelog, sandbox, authentication, documentation, API reference, getting-started guide, pricing, and 34 more developer resources.'
plans:
- name: DataRecord Plans Pricing
  plan_count: 6
  slug: datarecord-io-plans-pricing
random_paper: 30
rate_limits:
- limit_count: 3
  name: DataRecord Rate Limits
  slug: datarecord-io-rate-limits
rules:
- authorship: generated
  effective_rule_count: 84
  extends:
  - spectral:oas
  name: DataRecord API Rules
  rule_count: 43
  severity_counts:
    error: 39
    hint: 0
    info: 1
    warn: 3
  slug: datarecord-io-rules
score:
  band: strong
  composite: 57.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.93
      facet: regulatory
      mean: 15.1
      score: 34.6
      weight: 0.15
    base: 55.02
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 57.94
  coverage:
    artifact_dirs: 24
    catalog_earned: 66.8
    catalog_earned_first_party: 24.0
    catalog_gap: 48.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 61.7
    contract_governance: 22.0
    contract_quality: 55.9
    developer_ergonomics: 52.9
    discoverability: 86.7
    operational_transparency: 52.4
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 100.0
      total: 10
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 34.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: this provider''s published contracts declare no write operations, and a read-only API cannot create-or-update. Excluded from the denominator, not zeroed.'
    reason: read_only
security:
- kind: authentication
  name: DataRecord Authentication
  slug: datarecord-io-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: DataRecord Domain Security
  slug: datarecord-io-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: DataRecord Vulnerability Disclosure
  slug: datarecord-io-vulnerability-disclosure
  summary_line: security.txt · contact published
skill_count: 3
skills:
- name: explore-demo
  slug: datarecord-io-explore-demo
  url: https://artifacts.apis.io/datarecord-io/skills/datarecord-io-explore-demo.md
- name: read-category-snapshot
  slug: datarecord-io-read-category-snapshot
  url: https://artifacts.apis.io/datarecord-io/skills/datarecord-io-read-category-snapshot.md
- name: sync-category-changes
  slug: datarecord-io-sync-category-changes
  url: https://artifacts.apis.io/datarecord-io/skills/datarecord-io-sync-category-changes.md
slug: datarecord-io
tags:
- Company
- Web Data
- Datasets
- Price Data
- Job Postings
- Real Estate
- MCP
- Data Marketplace
website: https://datarecord.io/
---
