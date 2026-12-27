---
access_model:
  confidence: high
  gated: none
  gated_source:
  - onboarding
  label: Free · Self-serve signup
  onboarding: self-serve
  pricing: free
  public: false
  source:
  - plans
  - authentication
  - rate-limits
  - security
  trial: false
  try_now: true
agent_readiness:
  band: agent-native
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
    error_semantics: verified
    event_surface_described: false
    idempotency: na
    markdown_negotiation: true
    mcp_registry_listing: hosted
    mcp_server: documented
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: paginated
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: verified
    ratelimit_headers_declared: na
    reversibility_documented: na
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 49.5
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 0
  human_in_the_loop: 0
  name: BallotWatch Agentic Access
  operation_count: 12
  slug: ballotwatch-io-agentic-access
  summary_line: 12 operations
api_count: 1
apis:
- description: Remote, stateless Streamable HTTP MCP server with no authentication that exposes the congressional record to AI assistants - resolving an address or ZIP to representatives, searching members and bills
  name: BallotWatch MCP Server
  slug: ballotwatch-mcp-server
- baseURL: https://www.ballotwatch.io
  baseurl_source: declared
  description: The Bills API from BallotWatch, for bills.
  name: BallotWatch Bills API
  slug: ballotwatch-io-bills-api
- baseURL: https://www.ballotwatch.io
  baseurl_source: declared
  description: The Datasets API from BallotWatch, for datasets.
  name: BallotWatch Datasets API
  slug: ballotwatch-io-datasets-api
- baseURL: https://www.ballotwatch.io
  baseurl_source: declared
  description: The Floor API from BallotWatch, for floor.
  name: BallotWatch Floor API
  slug: ballotwatch-io-floor-api
- baseURL: https://www.ballotwatch.io
  baseurl_source: declared
  description: The Members API from BallotWatch, for members.
  name: BallotWatch Members API
  slug: ballotwatch-io-members-api
- baseURL: https://www.ballotwatch.io
  baseurl_source: declared
  description: The Search API from BallotWatch, for search.
  name: BallotWatch Search API
  slug: ballotwatch-io-search-api
- baseURL: https://www.ballotwatch.io
  baseurl_source: declared
  description: The Stats API from BallotWatch, for stats.
  name: BallotWatch Stats API
  slug: ballotwatch-io-stats-api
- baseURL: https://www.ballotwatch.io
  baseurl_source: declared
  description: The Votes API from BallotWatch, for votes.
  name: BallotWatch Votes API
  slug: ballotwatch-io-votes-api
artifact_total: 26
common:
- group: agent
  href: https://artifacts.apis.io/ballotwatch-io/agentic-access/ballotwatch-io-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/ballotwatch-io-agentic-access.yml
- group: operate
  href: https://artifacts.apis.io/ballotwatch-io/rate-limits/ballotwatch-io-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/ballotwatch-io-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/ballotwatch-io/plans/ballotwatch-io-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/ballotwatch-io-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/ballotwatch-io/rules/ballotwatch-io-rules.yml
  title: ''
  type: Spectral
  url: rules/ballotwatch-io-rules.yml
- group: design
  href: https://artifacts.apis.io/ballotwatch-io/json-ld/ballotwatch-io-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/ballotwatch-io-context.jsonld
- group: design
  href: https://artifacts.apis.io/ballotwatch-io/vocabulary/ballotwatch-io-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/ballotwatch-io-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/ballotwatch-io/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/ballotwatch-io/data-model/ballotwatch-io-data-model.yml
  title: ''
  type: DataModel
  url: data-model/ballotwatch-io-data-model.yml
- group: operate
  href: https://artifacts.apis.io/ballotwatch-io/changelog/ballotwatch-io-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/ballotwatch-io-changelog.yml
- group: design
  href: https://artifacts.apis.io/ballotwatch-io/conventions/ballotwatch-io-conventions.yml
  title: ''
  type: Conventions
  url: conventions/ballotwatch-io-conventions.yml
- group: auth
  title: ''
  type: Security
  url: https://github.com/SparkTechStudios/Ballotwatch/blob/main/SECURITY.md
- group: auth
  href: https://artifacts.apis.io/ballotwatch-io/security/ballotwatch-io-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/ballotwatch-io-vulnerability-disclosure.yml
- group: operate
  href: https://artifacts.apis.io/ballotwatch-io/lifecycle/ballotwatch-io-lifecycle.yml
  title: ''
  type: Deprecation
  url: lifecycle/ballotwatch-io-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/ballotwatch-io/lifecycle/ballotwatch-io-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/ballotwatch-io-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/ballotwatch-io/errors/ballotwatch-io-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/ballotwatch-io-problem-types.yml
- group: design
  href: https://artifacts.apis.io/ballotwatch-io/conformance/ballotwatch-io-conformance.yml
  title: ''
  type: Conformance
  url: conformance/ballotwatch-io-conformance.yml
- group: other
  href: https://artifacts.apis.io/ballotwatch-io/overlays/ballotwatch-io-openapi-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/ballotwatch-io-openapi-overlay.yaml
- group: agent
  href: https://artifacts.apis.io/ballotwatch-io/llms/ballotwatch-io-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/ballotwatch-io-llms.txt
- group: build
  href: https://artifacts.apis.io/ballotwatch-io/mcp/ballotwatch-io-tool-crosswalk.yml
  title: ''
  type: X-ToolCrosswalk
  url: mcp/ballotwatch-io-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/ballotwatch-io/mcp/ballotwatch-io-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/ballotwatch-io-mcp.yml
- group: agent
  href: https://artifacts.apis.io/ballotwatch-io/well-known/ballotwatch-io-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/ballotwatch-io-well-known.yml
- group: other
  href: https://artifacts.apis.io/ballotwatch-io/hosts/ballotwatch-io-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/ballotwatch-io-hosts.yml
- group: other
  href: https://artifacts.apis.io/ballotwatch-io/vendors/ballotwatch-io-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/ballotwatch-io-vendors.yml
- group: auth
  href: https://artifacts.apis.io/ballotwatch-io/authentication/ballotwatch-io-authentication.yml
  title: ''
  type: Authentication
  url: authentication/ballotwatch-io-authentication.yml
- group: auth
  href: https://artifacts.apis.io/ballotwatch-io/security/ballotwatch-io-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/ballotwatch-io-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.ballotwatch.io/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://www.ballotwatch.io/developers
- group: docs
  title: ''
  type: Documentation
  url: https://www.ballotwatch.io/developers/docs
- group: start
  title: ''
  type: GettingStarted
  url: https://www.ballotwatch.io/how-it-works
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/SparkTechStudios
- group: build
  title: ''
  type: SourceCode
  url: https://github.com/SparkTechStudios/Ballotwatch
- group: start
  title: ''
  type: Login
  url: https://www.ballotwatch.io/auth
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.ballotwatch.io/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.ballotwatch.io/privacy
- group: commercial
  title: ''
  type: License
  url: https://www.ballotwatch.io/open
- group: operate
  title: ''
  type: ChangeLog
  url: https://github.com/SparkTechStudios/Ballotwatch/blob/main/CHANGELOG.md
- group: other
  title: ''
  type: AITransparency
  url: https://www.ballotwatch.io/llms.txt
- group: other
  title: ''
  type: DataSubjectRequest
  url: https://www.ballotwatch.io/privacy
created: '2026-12-24'
description: BallotWatch is a free, open-source, nonpartisan reference for the U.S. congressional record. It lets voters, journalists, researchers and AI agents look up their representatives by ZIP code or address, see how each member voted on every recorded roll call, and read plain-English explanations of bills, with every fact linked to its official source on Congress.gov, the House Clerk or the Senate. It publishes a keyless public JSON API, a remote MCP server, an OpenAPI 3.1 description, an llms.txt agent guide and daily CC0 bulk data downloads.
image: https://www.ballotwatch.io/apple-touch-icon.png
json_schemas:
- name: Bill
  property_count: 7
  slug: ballotwatch-io-bill
- name: DatasetManifest
  property_count: 15
  slug: ballotwatch-io-dataset-manifest
- name: FloorScheduleWeek
  property_count: 8
  slug: ballotwatch-io-floor-schedule-week
- name: Member
  property_count: 8
  slug: ballotwatch-io-member
- name: Meta
  property_count: 3
  slug: ballotwatch-io-meta
- name: RollCall
  property_count: 6
  slug: ballotwatch-io-roll-call
jsonld:
- class_count: 14
  name: Ballotwatch Io Context
  property_count: 57
  slug: ballotwatch-io-context
layout: provider
mcp_servers:
- description: Remote MCP server at www.ballotwatch.io over streamable HTTP; 15 tools listed.
  name: BallotWatch MCP Server
  slug: ballotwatch
modified: '2026-12-24'
name: BallotWatch
nav: Providers
network: true
overview: 'BallotWatch publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 8 APIs, including Bills API, Datasets API, Floor API, and 5 more. Tagged areas include Company, Civic Tech, Government, Congress, and Elections.


  The BallotWatch catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  BallotWatch''s developer surface includes changelog, authentication, documentation, getting-started guide, and 34 more developer resources.'
plans:
- name: BallotWatch Plans Pricing
  plan_count: 2
  slug: ballotwatch-io-plans-pricing
random_paper: 34
rate_limits:
- limit_count: 4
  name: BallotWatch Rate Limits
  slug: ballotwatch-io-rate-limits
rules:
- authorship: generated
  effective_rule_count: 82
  extends:
  - spectral:oas
  name: BallotWatch API Rules
  rule_count: 41
  severity_counts:
    error: 39
    hint: 0
    info: 1
    warn: 1
  slug: ballotwatch-io-rules
score:
  band: strong
  composite: 58.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 3.03
      facet: regulatory
      mean: 13.3
      score: 33.5
      weight: 0.15
    base: 55.66
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 58.69
  coverage:
    artifact_dirs: 27
    catalog_earned: 82.8
    catalog_earned_first_party: 20.0
    catalog_gap: 32.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 44.7
    contract_governance: 22.0
    contract_quality: 78.0
    developer_ergonomics: 43.6
    discoverability: 75.0
    operational_transparency: 64.3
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
    regime: Government & Public Sector
    regime_id: government
    score: 33.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: this provider''s published contracts declare no write operations, and a read-only API cannot create-or-update. Excluded from the denominator, not zeroed.'
    reason: read_only
security:
- kind: authentication
  name: BallotWatch Authentication
  slug: ballotwatch-io-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: BallotWatch Domain Security
  slug: ballotwatch-io-domain-security
  summary_line: TLSv1.3 · HSTS
- kind: vulnerability-disclosure
  name: BallotWatch Vulnerability Disclosure
  slug: ballotwatch-io-vulnerability-disclosure
  summary_line: contact published
skill_count: 3
skills:
- name: bill-and-roll-calls
  slug: ballotwatch-io-bill-and-roll-calls
  url: https://artifacts.apis.io/ballotwatch-io/skills/ballotwatch-io-bill-and-roll-calls.md
- name: bulk-open-data
  slug: ballotwatch-io-bulk-open-data
  url: https://artifacts.apis.io/ballotwatch-io/skills/ballotwatch-io-bulk-open-data.md
- name: member-voting-record
  slug: ballotwatch-io-member-voting-record
  url: https://artifacts.apis.io/ballotwatch-io/skills/ballotwatch-io-member-voting-record.md
slug: ballotwatch-io
tags:
- Company
- Civic Tech
- Government
- Congress
- Elections
- Open Data
- Legislation
- MCP
website: https://www.ballotwatch.io/
---
