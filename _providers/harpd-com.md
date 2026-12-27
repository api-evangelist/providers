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
  band: agent-ready
  band_gated_from: agent-native
  dimensions:
    agent_card: flavored
    agent_skills: verified
    agentic_access: derived
    agentic_commerce: self
    auth_clarity: served
    cli: na
    consent_identity: signal
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: na
    dynamic_client_registration: true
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
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: na
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 58.0
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 0
  human_in_the_loop: 0
  name: Harpd Agentic Access
  operation_count: 8
  slug: harpd-com-agentic-access
  summary_line: 8 operations
api_count: 1
apis:
- baseURL: https://api.harpd.com
  baseurl_source: declared
  description: The Agent API from Harpd — 6 operation(s) for agent.
  name: Harpd Agent API
  slug: harpd-com-agent-api
- baseURL: https://api.harpd.com
  baseurl_source: declared
  description: The Payments API from Harpd — 2 operation(s) for payments.
  name: Harpd Payments API
  slug: harpd-com-payments-api
artifact_total: 11
common:
- group: agent
  href: https://artifacts.apis.io/harpd-com/agentic-access/harpd-com-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/harpd-com-agentic-access.yml
- group: commercial
  href: https://artifacts.apis.io/harpd-com/plans/harpd-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/harpd-com-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/harpd-com/rules/harpd-com-rules.yml
  title: ''
  type: Spectral
  url: rules/harpd-com-rules.yml
- group: design
  href: https://artifacts.apis.io/harpd-com/json-ld/harpd-com-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/harpd-com-context.jsonld
- group: design
  href: https://artifacts.apis.io/harpd-com/vocabulary/harpd-com-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/harpd-com-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/harpd-com/data-model/harpd-com-data-model.yml
  title: ''
  type: DataModel
  url: data-model/harpd-com-data-model.yml
- group: auth
  title: ''
  type: Compliance
  url: https://harpd.com/security
- group: design
  href: https://artifacts.apis.io/harpd-com/errors/harpd-com-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/harpd-com-problem-types.yml
- group: design
  href: https://artifacts.apis.io/harpd-com/conformance/harpd-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/harpd-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/harpd-com/llms/harpd-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/harpd-com-llms.txt
- group: other
  href: https://artifacts.apis.io/harpd-com/a2a/harpd-com-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/harpd-com-a2a.yml
- group: agent
  href: https://artifacts.apis.io/harpd-com/mcp/harpd-com-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/harpd-com-mcp.yml
- group: auth
  href: https://artifacts.apis.io/harpd-com/well-known/harpd-com-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/harpd-com-security.txt
- group: agent
  href: https://artifacts.apis.io/harpd-com/well-known/harpd-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/harpd-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/harpd-com/hosts/harpd-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/harpd-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/harpd-com/vendors/harpd-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/harpd-com-vendors.yml
- group: build
  href: https://artifacts.apis.io/harpd-com/packages/harpd-com-packages.yml
  title: ''
  type: SDKs
  url: packages/harpd-com-packages.yml
- group: build
  href: https://artifacts.apis.io/harpd-com/packages/harpd-com-packages.yml
  title: ''
  type: Packages
  url: packages/harpd-com-packages.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://harpd.com/terms/
- group: operate
  title: ''
  type: StatusPage
  url: https://harpd.com/status/
- group: auth
  title: ''
  type: Security
  url: https://harpd.com/security/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://harpd.com/privacy/
- group: commercial
  title: ''
  type: Pricing
  url: https://harpd.com/pricing/
- group: company
  title: ''
  type: Newsroom
  url: https://harpd.com/press/
- group: start
  title: ''
  type: Login
  url: https://app.harpd.com/login
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/harpd-dev
- group: operate
  title: ''
  type: ChangeLog
  url: https://harpd.com/changelog/
- group: company
  title: ''
  type: Blog
  url: https://harpd.com/blog/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://api.harpd.com</code
- group: docs
  title: ''
  type: APIReference
  url: https://harpd.com/developers/
- group: auth
  href: https://artifacts.apis.io/harpd-com/security/harpd-com-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/harpd-com-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/harpd-com/security/harpd-com-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/harpd-com-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/harpd-com/security/harpd-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/harpd-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://harpd.com/
- group: agent
  title: Agent Skills Index
  type: AgentSkills
  url: https://harpd.com/.well-known/agent-skills/index.json
created: '2026-11-10'
description: Harpd.com is an independent AI product discovery and ranking intelligence platform publishing rankings, comparisons, research, datasets, benchmarks and evidence. It operates Harpd Rank, a public ranking system where products can earn rank points, and provides open data APIs for datasets in JSON and CSV under CC BY 4.0.
image: https://harpd.com/og-harpd.png
json_schemas:
- name: RankIntelligenceResponse
  property_count: 8
  slug: harpd-com-rank-intelligence-response
jsonld:
- class_count: 5
  name: Harpd Com Context
  property_count: 11
  slug: harpd-com-context
layout: provider
mcp_servers:
- description: Remote MCP server at api.harpd.com; 7 tools listed.
  name: Harpd MCP Server
  slug: harpd-com-mcp-yml
modified: '2026-11-10'
name: Harpd
nav: Providers
network: true
overview: 'Harpd publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 2 APIs: Agent API and Payments API. Tagged areas include Artificial Intelligence, Rankings, Data, Research, and Open Data.


  The Harpd catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Harpd''s developer surface includes pricing, changelog, engineering blog, API reference, and 31 more developer resources.'
plans:
- name: Harpd Plans Pricing
  plan_count: 13
  slug: harpd-com-plans-pricing
random_paper: 11
rules:
- authorship: generated
  effective_rule_count: 75
  extends:
  - spectral:oas
  name: Harpd API Rules
  rule_count: 34
  severity_counts:
    error: 32
    hint: 0
    info: 1
    warn: 1
  slug: harpd-com-rules
score:
  band: strong
  composite: 55.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.97
      facet: regulatory
      mean: 13.3
      score: 33.1
      weight: 0.15
    base: 52.25
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 55.22
  coverage:
    artifact_dirs: 24
    catalog_earned: 71.2
    catalog_earned_first_party: 12.0
    catalog_gap: 43.9
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 74.5
    contract_governance: 22.0
    contract_quality: 60.1
    developer_ergonomics: 27.2
    discoverability: 86.7
    operational_transparency: 42.9
  previous_composite: 55.2
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 3
    mcp: first-party
  regulatory:
    applies: true
    matched_via: tags
    regime: Government & Public Sector
    regime_id: government
    score: 33.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: this provider''s published contracts declare no write operations, and a read-only API cannot create-or-update. Excluded from the denominator, not zeroed.'
    reason: read_only
screenshot: https://apis.io/screenshots/harpd-com/harpd-com-2026-12-08T213929.png
security:
- kind: domain-security
  name: Harpd Domain Security
  slug: harpd-com-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
- kind: vulnerability-disclosure
  name: Harpd Vulnerability Disclosure
  slug: harpd-com-vulnerability-disclosure
  summary_line: security.txt · contact published
- kind: trust-center
  name: Harpd Trust Center
  slug: harpd-com-trust-center
  summary_line: SOC 2
slug: harpd-com
tags:
- Artificial Intelligence
- Rankings
- Data
- Research
- Open Data
- Company
website: https://harpd.com/
---
