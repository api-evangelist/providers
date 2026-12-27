---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: false
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: na
    dynamic_client_registration: false
    error_semantics: derived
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
  score: 23.5
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 0
  human_in_the_loop: 0
  name: Football Atlas Agentic Access
  operation_count: 10
  slug: futbolatlas-app-agentic-access
  summary_line: 10 operations
api_count: 1
apis:
- baseURL: https://futbolatlas.app
  baseurl_source: declared
  description: 'The knowledge itself: objects, their index and the evidence behind them.'
  name: Football Atlas Corpus API
  slug: futbolatlas-app-corpus-api
- baseURL: https://futbolatlas.app
  baseurl_source: declared
  description: 'What this deployment is and what it serves: manifests, versions, this document.'
  name: Football Atlas Deployment API
  slug: futbolatlas-app-deployment-api
artifact_total: 6
common:
- group: agent
  href: https://artifacts.apis.io/futbolatlas-app/agentic-access/futbolatlas-app-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/futbolatlas-app-agentic-access.yml
- group: design
  href: https://artifacts.apis.io/futbolatlas-app/rules/futbolatlas-app-rules.yml
  title: ''
  type: Spectral
  url: rules/futbolatlas-app-rules.yml
- group: design
  href: https://artifacts.apis.io/futbolatlas-app/vocabulary/futbolatlas-app-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/futbolatlas-app-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/futbolatlas-app/errors/futbolatlas-app-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/futbolatlas-app-problem-types.yml
- group: design
  href: https://artifacts.apis.io/futbolatlas-app/conformance/futbolatlas-app-conformance.yml
  title: ''
  type: Conformance
  url: conformance/futbolatlas-app-conformance.yml
- group: agent
  href: https://artifacts.apis.io/futbolatlas-app/llms/futbolatlas-app-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/futbolatlas-app-llms.txt
- group: agent
  href: https://artifacts.apis.io/futbolatlas-app/mcp/futbolatlas-app-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/futbolatlas-app-mcp.yml
- group: other
  href: https://artifacts.apis.io/futbolatlas-app/hosts/futbolatlas-app-hosts.yml
  title: ''
  type: Hosts
  url: hosts/futbolatlas-app-hosts.yml
- group: other
  href: https://artifacts.apis.io/futbolatlas-app/vendors/futbolatlas-app-vendors.yml
  title: ''
  type: Vendors
  url: vendors/futbolatlas-app-vendors.yml
- group: auth
  href: https://artifacts.apis.io/futbolatlas-app/security/futbolatlas-app-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/futbolatlas-app-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://futbolatlas.app/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://futbolatlas.app/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://futbolatlas.app/privacy
- group: other
  title: ''
  type: CookiePolicy
  url: https://futbolatlas.app/cookies
- group: commercial
  title: ''
  type: License
  url: https://spdx.org/licenses/CC-BY-4.0.html
created: '2026-11-09'
description: Football Atlas provides a comprehensive, sourced knowledge base of the Laws of the Game and world football competitions. It aggregates primary sources, claims, and data objects, offering searchable entities, statistics, and detailed comparisons across football topics.
layout: provider
mcp_servers:
- description: Remote MCP server at futbolatlas.app.
  name: Football Atlas MCP Server
  slug: futbolatlas-app-mcp-yml
modified: '2026-11-09'
name: Football Atlas
nav: Providers
network: true
overview: 'Football Atlas publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 2 APIs: Corpus API and Deployment API. Tagged areas include Football, Sports, Knowledge Base, Data, and Open Data.


  The Football Atlas catalog on APIs.io includes 1 Spectral governance ruleset.'
random_paper: 31
rules:
- authorship: generated
  effective_rule_count: 82
  extends:
  - spectral:oas
  name: Football Atlas API Rules
  rule_count: 41
  severity_counts:
    error: 39
    hint: 0
    info: 1
    warn: 1
  slug: futbolatlas-app-rules
score:
  band: thin
  composite: 29.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.15
      facet: regulatory
      mean: 13.3
      score: 14.3
      weight: 0.15
    base: 29.45
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 29.6
  coverage:
    artifact_dirs: 16
    catalog_earned: 40.8
    catalog_earned_first_party: 0.0
    catalog_gap: 59.3
    catalog_max: 100.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 34.8
    contract_governance: 22.0
    contract_quality: 50.7
    developer_ergonomics: 0.0
    discoverability: 71.7
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 29.6
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 2
    mcp: first-party
  regulatory:
    applies: true
    matched_via: tags
    regime: Government & Public Sector
    regime_id: government
    score: 14.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: this provider''s published contracts declare no write operations, and a read-only API cannot create-or-update. Excluded from the denominator, not zeroed.'
    reason: read_only
screenshot: https://apis.io/screenshots/futbolatlas-app/futbolatlas-app-2026-12-08T211130.png
security:
- kind: domain-security
  name: Football Atlas Domain Security
  slug: futbolatlas-app-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: futbolatlas-app
tags:
- Football
- Sports
- Knowledge Base
- Data
- Open Data
website: https://futbolatlas.app/
---
