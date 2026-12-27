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
    agent_card: false
    agent_skills: false
    agentic_access: derived
    agentic_commerce: false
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
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: false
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
  score: 48.1
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 0
  human_in_the_loop: 0
  name: VerifyMCP Agentic Access
  operation_count: 6
  slug: verifymcp-io-agentic-access
  summary_line: 6 operations
api_count: 1
apis:
- baseURL: https://verifymcp.io
  baseurl_source: declared
  description: 'What changed for one component and when: tools, parameters, capabilities, advisories and score movements.'
  name: VerifyMCP Change feeds API
  slug: verifymcp-io-change-feeds-api
- baseURL: https://verifymcp.io
  baseurl_source: declared
  description: Resolve a name to a server in the directory.
  name: VerifyMCP Search API
  slug: verifymcp-io-search-api
- baseURL: https://verifymcp.io
  baseurl_source: declared
  description: A component's full scored report, as an agent-readable document.
  name: VerifyMCP Trust reports API
  slug: verifymcp-io-trust-reports-api
artifact_total: 11
common:
- group: agent
  href: https://artifacts.apis.io/verifymcp-io/agentic-access/verifymcp-io-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/verifymcp-io-agentic-access.yml
- group: design
  href: https://artifacts.apis.io/verifymcp-io/rules/verifymcp-io-rules.yml
  title: ''
  type: Spectral
  url: rules/verifymcp-io-rules.yml
- group: design
  href: https://artifacts.apis.io/verifymcp-io/json-ld/verifymcp-io-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/verifymcp-io-context.jsonld
- group: design
  href: https://artifacts.apis.io/verifymcp-io/vocabulary/verifymcp-io-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/verifymcp-io-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/verifymcp-io/data-model/verifymcp-io-data-model.yml
  title: ''
  type: DataModel
  url: data-model/verifymcp-io-data-model.yml
- group: operate
  href: https://artifacts.apis.io/verifymcp-io/changelog/verifymcp-io-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/verifymcp-io-changelog.yml
- group: auth
  href: https://artifacts.apis.io/verifymcp-io/authentication/verifymcp-io-authentication.yml
  title: ''
  type: Authentication
  url: authentication/verifymcp-io-authentication.yml
- group: design
  href: https://artifacts.apis.io/verifymcp-io/errors/verifymcp-io-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/verifymcp-io-problem-types.yml
- group: design
  href: https://artifacts.apis.io/verifymcp-io/conformance/verifymcp-io-conformance.yml
  title: ''
  type: Conformance
  url: conformance/verifymcp-io-conformance.yml
- group: agent
  href: https://artifacts.apis.io/verifymcp-io/llms/verifymcp-io-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/verifymcp-io-llms.txt
- group: agent
  href: https://artifacts.apis.io/verifymcp-io/well-known/verifymcp-io-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/verifymcp-io-well-known.yml
- group: other
  href: https://artifacts.apis.io/verifymcp-io/hosts/verifymcp-io-hosts.yml
  title: ''
  type: Hosts
  url: hosts/verifymcp-io-hosts.yml
- group: other
  href: https://artifacts.apis.io/verifymcp-io/vendors/verifymcp-io-vendors.yml
  title: ''
  type: Vendors
  url: vendors/verifymcp-io-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://verifymcp.io/terms
- group: auth
  title: ''
  type: Security
  url: https://verifymcp.io/browse/topic/security
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://verifymcp.io/privacy
- group: start
  title: ''
  type: Login
  url: https://verifymcp.io/auth/sign-in
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/Im5tu
- group: docs
  title: ''
  type: APIReference
  url: https://verifymcp.io/docs/scoring/changelog
- group: auth
  href: https://artifacts.apis.io/verifymcp-io/security/verifymcp-io-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/verifymcp-io-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://verifymcp.io/
- group: docs
  title: ''
  type: Documentation
  url: https://verifymcp.io/docs
- group: company
  title: ''
  type: Blog
  url: https://verifymcp.io/blog
- group: other
  title: ''
  type: Stats
  url: https://verifymcp.io/stats
- group: other
  title: ''
  type: KnownMalware
  url: https://verifymcp.io/known-malware
created: '2026-11-27'
description: VerifyMCP provides a trust scoring directory for Managed Cloud Platforms (MCP) servers. It aggregates data on thousands of MCP servers, rescans them daily, and offers scores, verification status, and detailed metadata. Users can browse products, known malware, documentation, blogs, and statistics, and search for servers by score, name, or channel. The platform is in beta and aims to improve security and transparency for MCP ecosystems.
image: https://verifymcp.io/og/default.png
json_schemas:
- name: VerifyMCP component change feed
  property_count: 8
  slug: verifymcp-io-change-feed
- name: SearchSuggestions
  property_count: 0
  slug: verifymcp-io-search-suggestions
- name: VerifyMCP trust report
  property_count: 21
  slug: verifymcp-io-trust-report
jsonld:
- class_count: 3
  name: Verifymcp Io Context
  property_count: 29
  slug: verifymcp-io-context
layout: provider
modified: '2026-11-27'
name: VerifyMCP
nav: Providers
network: true
overview: 'VerifyMCP publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 3 APIs: Change feeds API, Search API, and Trust reports API. Tagged areas include Security, MCP, Directory, Trust Score, and Beta.


  The VerifyMCP catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  VerifyMCP''s developer surface includes changelog, authentication, API reference, documentation, engineering blog, and 20 more developer resources.'
random_paper: 2
rules:
- authorship: generated
  effective_rule_count: 97
  extends:
  - spectral:oas
  name: VerifyMCP API Rules
  rule_count: 56
  severity_counts:
    error: 53
    hint: 0
    info: 2
    warn: 1
  slug: verifymcp-io-rules
score:
  band: developing
  composite: 45.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.88
      facet: regulatory
      mean: 15.1
      score: 27.6
      weight: 0.15
    base: 44.0
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 45.87
  coverage:
    artifact_dirs: 23
    catalog_earned: 56.2
    catalog_earned_first_party: 0.0
    catalog_gap: 43.9
    catalog_max: 100.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 34.8
    contract_governance: 22.0
    contract_quality: 65.0
    developer_ergonomics: 30.2
    discoverability: 83.9
    operational_transparency: 28.6
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 45.9
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 3
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 27.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: this provider''s published contracts declare no write operations, and a read-only API cannot create-or-update. Excluded from the denominator, not zeroed.'
    reason: read_only
security:
- kind: authentication
  name: VerifyMCP Authentication
  slug: verifymcp-io-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: VerifyMCP Domain Security
  slug: verifymcp-io-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
slug: verifymcp-io
tags:
- Security
- MCP
- Directory
- Trust Score
- Beta
website: https://verifymcp.io/
---
