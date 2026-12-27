---
access_model:
  confidence: medium
  gated: none
  gated_source:
  - onboarding
  label: Free · Open access
  onboarding: open
  pricing: free
  public: true
  source:
  - plans
  - rate-limits
  - security
  trial: false
  try_now: true
agent_readiness:
  band: agent-ready
  band_gated_from: agent-native
  dimensions:
    agent_card: flavored
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: self
    auth_clarity: served
    cli: na
    consent_identity: deployed
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: verified
    event_surface_described: false
    idempotency: false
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
    protected_resource_metadata: verified
    rate_limit_signal: verified
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 56.7
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 5
  human_in_the_loop: 0
  name: PhishDestroy Agentic Access
  operation_count: 26
  slug: phishdestroy-io-agentic-access
  summary_line: 26 operations · 5 acting
api_count: 2
apis:
- baseURL: https://phishdestroy.io
  baseurl_source: declared
  description: Read-only MCP and A2A JSON-RPC endpoints
  name: PhishDestroy Agent Protocols API
  slug: phishdestroy-io-agent-protocols-api
- baseURL: https://api.destroy.tools
  baseurl_source: declared
  description: Domain verdicts
  name: PhishDestroy Check API
  slug: phishdestroy-io-check-api
- baseURL: https://api.destroy.tools
  baseurl_source: declared
  description: Per-domain enrichment and the bulk RAG corpus. Read-only; absence of intelligence is not evidence of safety; no WHOIS emails / personal data are exposed.
  name: PhishDestroy Intelligence API
  slug: phishdestroy-io-intelligence-api
- baseURL: https://api.destroy.tools
  baseurl_source: declared
  description: Statistics and service health
  name: PhishDestroy Meta API
  slug: phishdestroy-io-meta-api
- baseURL: https://phishdestroy.io
  baseurl_source: declared
  description: Rate-limited domain availability probes
  name: PhishDestroy Probe API
  slug: phishdestroy-io-probe-api
- baseURL: https://phishdestroy.io
  baseurl_source: declared
  description: The Report intake API from PhishDestroy, for report intake.
  name: PhishDestroy Report intake API
  slug: phishdestroy-io-report-intake-api
- baseURL: https://api.destroy.tools
  baseurl_source: declared
  description: Substring search over listed domains
  name: PhishDestroy Search API
  slug: phishdestroy-io-search-api
- baseURL: https://phishdestroy.io
  baseurl_source: declared
  description: Defined platform and CTI counters
  name: PhishDestroy Stats API
  slug: phishdestroy-io-stats-api
- baseURL: https://api.destroy.tools
  baseurl_source: declared
  description: Domain-security and editorial feeds
  name: PhishDestroy Feeds API
  slug: phishdestroy-io-feeds-api
artifact_total: 37
common:
- group: agent
  href: https://artifacts.apis.io/phishdestroy-io/agentic-access/phishdestroy-io-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/phishdestroy-io-agentic-access.yml
- group: operate
  href: https://artifacts.apis.io/phishdestroy-io/rate-limits/phishdestroy-io-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/phishdestroy-io-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/phishdestroy-io/plans/phishdestroy-io-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/phishdestroy-io-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/phishdestroy-io/rules/phishdestroy-io-rules.yml
  title: ''
  type: Spectral
  url: rules/phishdestroy-io-rules.yml
- group: design
  href: https://artifacts.apis.io/phishdestroy-io/json-ld/phishdestroy-io-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/phishdestroy-io-context.jsonld
- group: design
  href: https://artifacts.apis.io/phishdestroy-io/vocabulary/phishdestroy-io-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/phishdestroy-io-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/phishdestroy-io/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/phishdestroy-io/data-model/phishdestroy-io-data-model.yml
  title: ''
  type: DataModel
  url: data-model/phishdestroy-io-data-model.yml
- group: operate
  href: https://artifacts.apis.io/phishdestroy-io/changelog/phishdestroy-io-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/phishdestroy-io-changelog.yml
- group: design
  href: https://artifacts.apis.io/phishdestroy-io/conventions/phishdestroy-io-conventions.yml
  title: ''
  type: Conventions
  url: conventions/phishdestroy-io-conventions.yml
- group: design
  href: https://artifacts.apis.io/phishdestroy-io/lifecycle/phishdestroy-io-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/phishdestroy-io-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/phishdestroy-io/errors/phishdestroy-io-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/phishdestroy-io-problem-types.yml
- group: design
  href: https://artifacts.apis.io/phishdestroy-io/conformance/phishdestroy-io-conformance.yml
  title: ''
  type: Conformance
  url: conformance/phishdestroy-io-conformance.yml
- group: agent
  href: https://artifacts.apis.io/phishdestroy-io/llms/phishdestroy-io-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/phishdestroy-io-llms.txt
- group: agent
  href: https://artifacts.apis.io/phishdestroy-io/llms/phishdestroy-io-destroy-api-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/phishdestroy-io-destroy-api-llms.txt
- group: other
  href: https://artifacts.apis.io/phishdestroy-io/a2a/phishdestroy-io-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/phishdestroy-io-a2a.yml
- group: build
  href: https://artifacts.apis.io/phishdestroy-io/mcp/phishdestroy-io-tool-crosswalk.yml
  title: ''
  type: X-ToolCrosswalk
  url: mcp/phishdestroy-io-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/phishdestroy-io/mcp/phishdestroy-io-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/phishdestroy-io-mcp.yml
- group: auth
  href: https://artifacts.apis.io/phishdestroy-io/well-known/phishdestroy-io-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/phishdestroy-io-security.txt
- group: auth
  href: https://artifacts.apis.io/phishdestroy-io/well-known/phishdestroy-io-api-destroy-tools-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/phishdestroy-io-api-destroy-tools-security.txt
- group: agent
  href: https://artifacts.apis.io/phishdestroy-io/well-known/phishdestroy-io-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/phishdestroy-io-well-known.yml
- group: other
  href: https://artifacts.apis.io/phishdestroy-io/hosts/phishdestroy-io-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/phishdestroy-io-hosts.yml
- group: build
  href: https://artifacts.apis.io/phishdestroy-io/integrations/phishdestroy-io-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/phishdestroy-io-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/phishdestroy-io/vendors/phishdestroy-io-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/phishdestroy-io-vendors.yml
- group: auth
  title: ''
  type: Security
  url: https://phishdestroy.io/security
- group: start
  title: ''
  type: GettingStarted
  url: https://phishdestroy.io/api/#connect
- group: auth
  href: https://artifacts.apis.io/phishdestroy-io/security/phishdestroy-io-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/phishdestroy-io-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/phishdestroy-io/security/phishdestroy-io-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/phishdestroy-io-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://phishdestroy.io/
- group: docs
  title: ''
  type: Documentation
  url: https://phishdestroy.io/api/
- group: docs
  title: ''
  type: APIReference
  url: https://api.destroy.tools/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/phishdestroy
- group: company
  title: ''
  type: Blog
  url: https://phishdestroy.io/news
- group: operate
  title: ''
  type: Support
  url: https://phishdestroy.io/contact
- group: commercial
  title: ''
  type: TermsOfService
  url: https://phishdestroy.io/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://phishdestroy.io/privacy
- group: other
  title: ''
  type: DataSubjectRequest
  url: https://phishdestroy.io/privacy
created: '2026-12-25'
description: 'PhishDestroy is an independent, non-commercial anti-phishing research group (since 2019) that detects phishing and crypto-drainer domains, preserves timestamped evidence and reports them to registrars and hosts. It publishes the free DestroyList blocklists and two keyless public APIs: the PhishDestroy CTI site API (platform statistics, live domain probes, report intake and Atom threat feeds) and the Destroy API at api.destroy.tools (domain checks, bulk checks, search, feeds in many formats, threat intel, campaigns and investigation), each with a remote MCP server and an A2A agent.'
image: https://phishdestroy.io/assets/images/logo.webp
json_schemas:
- name: CtiStatsResponse
  property_count: 8
  slug: phishdestroy-io-cti-stats-response
- name: FeedCatalog
  property_count: 2
  slug: phishdestroy-io-feed-catalog
- name: Health
  property_count: 9
  slug: phishdestroy-io-health
- name: IntelResponse
  property_count: 3
  slug: phishdestroy-io-intel-response
- name: Investigation
  property_count: 15
  slug: phishdestroy-io-investigation
- name: JsonRpcRequest
  property_count: 4
  slug: phishdestroy-io-json-rpc-request
- name: ListedResult
  property_count: 17
  slug: phishdestroy-io-listed-result
- name: ReportSession
  property_count: 11
  slug: phishdestroy-io-report-session
- name: ReportStatus
  property_count: 16
  slug: phishdestroy-io-report-status
- name: ReportSubmitRequest
  property_count: 4
  slug: phishdestroy-io-report-submit-request
- name: StatsResponse
  property_count: 5
  slug: phishdestroy-io-stats-response
- name: Stats
  property_count: 7
  slug: phishdestroy-io-stats
jsonld:
- class_count: 36
  name: Phishdestroy Io Context
  property_count: 159
  slug: phishdestroy-io-context
layout: provider
mcp_servers:
- description: 'PhishDestroy runs two remote, keyless Streamable HTTP MCP servers: the CTI site server (listed in the official MCP Registry as io.phishdestroy/cti) and the Destroy API server. tools/list was called an'
  name: PhishDestroy MCP servers
  slug: phishdestroy-mcp-servers
modified: '2026-12-25'
name: PhishDestroy
nav: Providers
network: true
overview: 'PhishDestroy publishes 2 API contracts, indexed on the [APIs.io](https://apis.io/) network as 9 APIs, including Agent Protocols API, Check API, Intelligence API, and 6 more. Tagged areas include Company, Cybersecurity, Threat Intelligence, Phishing, and Blocklists.


  The PhishDestroy catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  PhishDestroy''s developer surface includes changelog, getting-started guide, documentation, API reference, engineering blog, support, and 31 more developer resources.'
plans:
- name: PhishDestroy Plans Pricing
  plan_count: 1
  slug: phishdestroy-io-plans-pricing
random_paper: 19
rate_limits:
- limit_count: 5
  name: PhishDestroy Rate Limits
  slug: phishdestroy-io-rate-limits
rules:
- authorship: generated
  effective_rule_count: 97
  extends:
  - spectral:oas
  name: PhishDestroy API Rules
  rule_count: 56
  severity_counts:
    error: 42
    hint: 0
    info: 4
    warn: 10
  slug: phishdestroy-io-rules
score:
  band: developing
  composite: 53.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 3.7
      facet: regulatory
      mean: 13.3
      score: 38.0
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 50.13
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 53.13
  coverage:
    artifact_dirs: 26
    catalog_earned: 82.8
    catalog_earned_first_party: 20.0
    catalog_gap: 32.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 34.0
    contract_governance: 22.0
    contract_quality: 69.8
    developer_ergonomics: 36.6
    discoverability: 85.0
    operational_transparency: 57.1
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 9
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Government & Public Sector
    regime_id: government
    score: 38.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: true
    score: 0.0
security:
- kind: domain-security
  name: PhishDestroy Domain Security
  slug: phishdestroy-io-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
- kind: vulnerability-disclosure
  name: PhishDestroy Vulnerability Disclosure
  slug: phishdestroy-io-vulnerability-disclosure
  summary_line: security.txt · contact published
skill_count: 8
skills:
- name: check-domains
  slug: phishdestroy-io-check-domains
  url: https://artifacts.apis.io/phishdestroy-io/skills/phishdestroy-io-check-domains.md
- name: get-cti-stats
  slug: phishdestroy-io-get-cti-stats
  url: https://artifacts.apis.io/phishdestroy-io/skills/phishdestroy-io-get-cti-stats.md
- name: get-domain-threat-report
  slug: phishdestroy-io-get-domain-threat-report
  url: https://artifacts.apis.io/phishdestroy-io/skills/phishdestroy-io-get-domain-threat-report.md
- name: get-platform-stats
  slug: phishdestroy-io-get-platform-stats
  url: https://artifacts.apis.io/phishdestroy-io/skills/phishdestroy-io-get-platform-stats.md
- name: phishdestroy-link-safety
  slug: phishdestroy-io-link-safety
  url: https://artifacts.apis.io/phishdestroy-io/skills/phishdestroy-io-link-safety.md
- name: probe-domain
  slug: phishdestroy-io-probe-domain
  url: https://artifacts.apis.io/phishdestroy-io/skills/phishdestroy-io-probe-domain.md
- name: threat-feed
  slug: phishdestroy-io-threat-feed
  url: https://artifacts.apis.io/phishdestroy-io/skills/phishdestroy-io-threat-feed.md
- name: triage-suspicious-message
  slug: phishdestroy-io-triage-suspicious-message
  url: https://artifacts.apis.io/phishdestroy-io/skills/phishdestroy-io-triage-suspicious-message.md
slug: phishdestroy-io
tags:
- Company
- Cybersecurity
- Threat Intelligence
- Phishing
- Blocklists
- Domains
- MCP
- Open Data
website: https://phishdestroy.io/
---
