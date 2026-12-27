---
access_model:
  confidence: low
  gated: none
  gated_source:
  - onboarding
  label: Open access
  onboarding: open
  pricing: unknown
  public: true
  source:
  - authentication
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-native
  dimensions:
    agent_card: false
    agent_skills: verified
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: served
    cli: false
    consent_identity: signal
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: verified
    event_surface_described: false
    idempotency: verified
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
    pagination_ratio: paginated
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: verified
    ratelimit_headers_declared: full
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 60.1
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 3
  human_in_the_loop: 0
  name: PepBank Agentic Access
  operation_count: 27
  slug: pepbank-io-agentic-access
  summary_line: 27 operations · 3 acting
api_count: 1
apis:
- baseURL: https://pepbank.io
  baseurl_source: declared
  conformant_ops: 3
  description: Plan, usage and source freshness.
  name: PepBank Account API
  slug: pepbank-io-account-api
- baseURL: https://pepbank.io
  baseurl_source: declared
  description: Error reports and extraction requests.
  name: PepBank Contribute API
  slug: pepbank-io-contribute-api
- baseURL: https://pepbank.io
  baseurl_source: declared
  conformant_ops: 3
  description: Study results, stored papers, trials and live search.
  name: PepBank Evidence API
  slug: pepbank-io-evidence-api
- baseURL: https://pepbank.io
  baseurl_source: declared
  description: Whole result sets as one file.
  name: PepBank Exports API
  slug: pepbank-io-exports-api
- baseURL: https://pepbank.io
  baseurl_source: declared
  conformant_ops: 3
  description: Identity, briefs, evidence maps and comparison.
  name: PepBank Peptides API
  slug: pepbank-io-peptides-api
- baseURL: https://pepbank.io
  baseurl_source: declared
  conformant_ops: 3
  description: Single records by ID, also at an earlier data_seq.
  name: PepBank Records API
  slug: pepbank-io-records-api
- baseURL: https://pepbank.io
  baseurl_source: declared
  conformant_ops: 2
  description: Change feed and query replay.
  name: PepBank Sync API
  slug: pepbank-io-sync-api
artifact_total: 31
common:
- group: other
  href: https://artifacts.apis.io/pepbank-io/capabilities/pepbank-io-capability-edges.yml
  title: PepBank Business Capability Map
  type: CapabilityMap
  url: capabilities/pepbank-io-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/pepbank-io/agentic-access/pepbank-io-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/pepbank-io-agentic-access.yml
- group: design
  href: https://artifacts.apis.io/pepbank-io/rules/pepbank-io-rules.yml
  title: ''
  type: Spectral
  url: rules/pepbank-io-rules.yml
- group: design
  href: https://artifacts.apis.io/pepbank-io/json-ld/pepbank-io-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/pepbank-io-context.jsonld
- group: design
  href: https://artifacts.apis.io/pepbank-io/vocabulary/pepbank-io-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/pepbank-io-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/pepbank-io/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/pepbank-io/data-model/pepbank-io-data-model.yml
  title: ''
  type: DataModel
  url: data-model/pepbank-io-data-model.yml
- group: design
  href: https://artifacts.apis.io/pepbank-io/errors/pepbank-io-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/pepbank-io-problem-types.yml
- group: design
  href: https://artifacts.apis.io/pepbank-io/conformance/pepbank-io-conformance.yml
  title: ''
  type: Conformance
  url: conformance/pepbank-io-conformance.yml
- group: agent
  href: https://artifacts.apis.io/pepbank-io/llms/pepbank-io-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/pepbank-io-llms.txt
- group: build
  href: https://artifacts.apis.io/pepbank-io/mcp/pepbank-io-tool-crosswalk.yml
  title: ''
  type: ToolCrosswalk
  url: mcp/pepbank-io-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/pepbank-io/mcp/pepbank-io-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/pepbank-io-mcp.yml
- group: agent
  href: https://artifacts.apis.io/pepbank-io/well-known/pepbank-io-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/pepbank-io-well-known.yml
- group: other
  href: https://artifacts.apis.io/pepbank-io/hosts/pepbank-io-hosts.yml
  title: ''
  type: Hosts
  url: hosts/pepbank-io-hosts.yml
- group: other
  href: https://artifacts.apis.io/pepbank-io/vendors/pepbank-io-vendors.yml
  title: ''
  type: Vendors
  url: vendors/pepbank-io-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://pepbank.io/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://pepbank.io/privacy
- group: start
  title: ''
  type: Login
  url: https://pepbank.io/sign-in
- group: operate
  title: ''
  type: ChangeLog
  url: https://pepbank.io/changelog
- group: docs
  title: ''
  type: APIReference
  url: https://pepbank.io/v1/docs
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/pepbank
- group: auth
  href: https://artifacts.apis.io/pepbank-io/security/pepbank-io-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/pepbank-io-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://pepbank.io
- group: docs
  title: ''
  type: Documentation
  url: https://pepbank.io/developers
- group: start
  title: ''
  type: GettingStarted
  url: https://pepbank.io/developers
- group: commercial
  title: ''
  type: Pricing
  url: https://pepbank.io/pricing
- group: operate
  title: ''
  type: Support
  url: https://pepbank.io/contact
- group: commercial
  href: https://artifacts.apis.io/pepbank-io/terms/pepbank-io-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/pepbank-io-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/pepbank-io/privacy/pepbank-io-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/pepbank-io-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/pepbank-io/eligibility/pepbank-io-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/pepbank-io-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/pepbank-io/ai-preferences/pepbank-io-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/pepbank-io-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/pepbank-io/data-license/pepbank-io-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/pepbank-io-data-license.yml
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/pepbank/peptide-research-mcp
created: '2026-11-06'
description: PepBank is a free peptide guide and research database that aggregates peptide data from scientific studies, provides searchable entries, links to original research, and offers tools for comparing peptides, asking questions, and exploring methods. It aims to make peptide information accessible to researchers, educators, and enthusiasts worldwide.
image: https://pepbank.io/opengraph-image
json_schemas:
- name: AccountUsage
  property_count: 6
  slug: pepbank-io-account-usage
- name: ExportJob
  property_count: 17
  slug: pepbank-io-export-job
- name: ExtractionRequestResult
  property_count: 10
  slug: pepbank-io-extraction-request-result
- name: FeedbackReceipt
  property_count: 8
  slug: pepbank-io-feedback-receipt
- name: FindingSearchResponse
  property_count: 15
  slug: pepbank-io-finding-search-response
- name: FreshnessReport
  property_count: 5
  slug: pepbank-io-freshness-report
- name: PeptideBrief
  property_count: 17
  slug: pepbank-io-peptide-brief
- name: PeptideSearchResponse
  property_count: 15
  slug: pepbank-io-peptide-search-response
- name: PlanList
  property_count: 4
  slug: pepbank-io-plan-list
- name: PublicationSearchResponse
  property_count: 15
  slug: pepbank-io-publication-search-response
- name: QueryReplay
  property_count: 10
  slug: pepbank-io-query-replay
- name: RecordResponse
  property_count: 8
  slug: pepbank-io-record-response
- name: UnifiedSearch
  property_count: 11
  slug: pepbank-io-unified-search
jsonld:
- class_count: 20
  name: Pepbank Io Context
  property_count: 95
  slug: pepbank-io-context
layout: provider
mcp_servers:
- description: Remote MCP server at pepbank.io.
  name: PepBank MCP Server
  slug: pepbank-io-mcp-yml
modified: '2026-11-06'
name: PepBank
nav: Providers
network: true
overview: 'PepBank publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 7 APIs, including Account API, Contribute API, Evidence API, and 4 more. Tagged areas include Peptides, Research, Database, Biotechnology, and Free.


  The PepBank catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  PepBank''s developer surface includes changelog, API reference, documentation, getting-started guide, pricing, support, and 27 more developer resources.'
plans:
- name: PepBank Plans Pricing
  plan_count: 0
  slug: pepbank-io-plans-pricing
random_paper: 38
rate_limits:
- limit_count: 0
  name: PepBank Rate Limits
  slug: pepbank-io-rate-limits
rules:
- authorship: generated
  effective_rule_count: 117
  extends:
  - spectral:oas
  name: PepBank API Rules
  rule_count: 76
  severity_counts:
    error: 67
    hint: 0
    info: 2
    warn: 7
  slug: pepbank-io-rules
score:
  band: developing
  composite: 48.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.05
      facet: regulatory
      mean: 15.1
      score: 15.4
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 48.82
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 48.15
  coverage:
    artifact_dirs: 38
    catalog_earned: 62.8
    catalog_earned_first_party: 0.0
    catalog_gap: 52.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 51.1
    contract_governance: 22.0
    contract_quality: 72.9
    developer_ergonomics: 38.8
    discoverability: 75.0
    operational_transparency: 19.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 48.2
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 7
    mcp: first-party
    skills: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 15.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
security:
- kind: authentication
  name: PepBank Authentication
  slug: pepbank-io-authentication
  summary_line: 0 schemes
- kind: domain-security
  name: PepBank Domain Security
  slug: pepbank-io-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 3
skills:
- name: get-peptide-brief
  slug: pepbank-io-get-peptide-brief
  url: https://artifacts.apis.io/pepbank-io/skills/pepbank-io-get-peptide-brief.md
- name: resolve-peptide
  slug: pepbank-io-resolve-peptide
  url: https://artifacts.apis.io/pepbank-io/skills/pepbank-io-resolve-peptide.md
- name: search-peptides
  slug: pepbank-io-search-peptides
  url: https://artifacts.apis.io/pepbank-io/skills/pepbank-io-search-peptides.md
slug: pepbank-io
tags:
- Peptides
- Research
- Database
- Biotechnology
- Free
website: https://pepbank.io
---
