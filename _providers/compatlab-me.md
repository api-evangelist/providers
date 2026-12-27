---
access_model:
  confidence: medium
  gated: none
  gated_source:
  - onboarding
  label: Open access
  onboarding: open
  pricing: unknown
  public: true
  source:
  - authentication
  - rate-limits
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-ready
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: false
    cli: quarter
    consent_identity: signal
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
    pagination_ratio: na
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
  score: 34.0
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 0
  human_in_the_loop: 0
  name: CompatLab Agentic Access
  operation_count: 5
  slug: compatlab-me-agentic-access
  summary_line: 5 operations
api_count: 1
apis:
- baseURL: https://compatlab.me
  baseurl_source: declared
  description: The Packages API from CompatLab — 1 operation(s) for packages.
  name: CompatLab Packages API
  slug: compatlab-me-packages-api
- baseURL: https://compatlab.me
  baseurl_source: declared
  description: The Reports API from CompatLab — 2 operation(s) for reports.
  name: CompatLab Reports API
  slug: compatlab-me-reports-api
- baseURL: https://compatlab.me
  baseurl_source: declared
  description: The Scans API from CompatLab — 1 operation(s) for scans.
  name: CompatLab Scans API
  slug: compatlab-me-scans-api
- baseURL: https://compatlab.me
  baseurl_source: declared
  description: The Search API from CompatLab — 1 operation(s) for search.
  name: CompatLab Search API
  slug: compatlab-me-search-api
artifact_total: 20
common:
- group: agent
  href: https://artifacts.apis.io/compatlab-me/agentic-access/compatlab-me-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/compatlab-me-agentic-access.yml
- group: operate
  href: https://artifacts.apis.io/compatlab-me/rate-limits/compatlab-me-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/compatlab-me-rate-limits.yml
- group: design
  href: https://artifacts.apis.io/compatlab-me/rules/compatlab-me-rules.yml
  title: ''
  type: Spectral
  url: rules/compatlab-me-rules.yml
- group: design
  href: https://artifacts.apis.io/compatlab-me/json-ld/compatlab-me-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/compatlab-me-context.jsonld
- group: design
  href: https://artifacts.apis.io/compatlab-me/vocabulary/compatlab-me-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/compatlab-me-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/compatlab-me/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/compatlab-me/data-model/compatlab-me-data-model.yml
  title: ''
  type: DataModel
  url: data-model/compatlab-me-data-model.yml
- group: build
  href: https://artifacts.apis.io/compatlab-me/cli/compatlab-me-cli.yml
  title: ''
  type: CLI
  url: cli/compatlab-me-cli.yml
- group: operate
  href: https://artifacts.apis.io/compatlab-me/changelog/compatlab-me-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/compatlab-me-changelog.yml
- group: design
  href: https://artifacts.apis.io/compatlab-me/conventions/compatlab-me-conventions.yml
  title: ''
  type: Conventions
  url: conventions/compatlab-me-conventions.yml
- group: operate
  title: ''
  type: StatusPage
  url: https://github.com/siddiksawani/CompatLab/issues
- group: design
  href: https://artifacts.apis.io/compatlab-me/lifecycle/compatlab-me-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/compatlab-me-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/compatlab-me/errors/compatlab-me-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/compatlab-me-problem-types.yml
- group: design
  href: https://artifacts.apis.io/compatlab-me/conformance/compatlab-me-conformance.yml
  title: ''
  type: Conformance
  url: conformance/compatlab-me-conformance.yml
- group: other
  href: https://artifacts.apis.io/compatlab-me/overlays/compatlab-me-openapi-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/compatlab-me-openapi-overlay.yaml
- group: agent
  href: https://artifacts.apis.io/compatlab-me/llms/compatlab-me-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/compatlab-me-llms.txt
- group: build
  href: https://artifacts.apis.io/compatlab-me/mcp/compatlab-me-tool-crosswalk.yml
  title: ''
  type: ToolCrosswalk
  url: mcp/compatlab-me-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/compatlab-me/mcp/compatlab-me-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/compatlab-me-mcp.yml
- group: agent
  href: https://artifacts.apis.io/compatlab-me/well-known/compatlab-me-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/compatlab-me-well-known.yml
- group: other
  href: https://artifacts.apis.io/compatlab-me/hosts/compatlab-me-hosts.yml
  title: ''
  type: Hosts
  url: hosts/compatlab-me-hosts.yml
- group: other
  href: https://artifacts.apis.io/compatlab-me/vendors/compatlab-me-vendors.yml
  title: ''
  type: Vendors
  url: vendors/compatlab-me-vendors.yml
- group: auth
  href: https://artifacts.apis.io/compatlab-me/security/compatlab-me-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/compatlab-me-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/compatlab-me/security/compatlab-me-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/compatlab-me-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://compatlab.me/
- group: docs
  title: ''
  type: Documentation
  url: https://compatlab.me/api
- group: docs
  title: ''
  type: APIReference
  url: https://compatlab.me/api
- group: docs
  title: ''
  type: Documentation
  url: https://github.com/siddiksawani/CompatLab/blob/main/docs/mcp.md
- group: company
  title: ''
  type: Blog
  url: https://compatlab.me/articles
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/siddiksawani/CompatLab
- group: commercial
  title: ''
  type: TermsOfService
  url: https://compatlab.me/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://compatlab.me/privacy
- group: auth
  title: ''
  type: Security
  url: https://compatlab.me/security
- group: commercial
  href: https://artifacts.apis.io/compatlab-me/terms/compatlab-me-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/compatlab-me-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/compatlab-me/privacy/compatlab-me-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/compatlab-me-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/compatlab-me/eligibility/compatlab-me-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/compatlab-me-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/compatlab-me/data-license/compatlab-me-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/compatlab-me-data-license.yml
created: '2026-11-04'
description: CompatLab is an open-source npm compatibility checker that records how published npm packages load with import and require across pinned Node.js, Bun and Deno runtimes on Linux, with install scripts disabled. It publishes per-version reports covering root and subpath imports and requires, a methodology, and a public read-only API (no account or API key) for searching packages, resolving versions and reading stored reports and scan status, alongside an MCP server for AI agents.
image: https://compatlab.me/opengraph-image
json_schemas:
- name: PackageResponse
  property_count: 13
  slug: compatlab-me-package-response
- name: ReportEnvelope
  property_count: 3
  slug: compatlab-me-report-envelope
- name: ReportSummaryEnvelope
  property_count: 4
  slug: compatlab-me-report-summary-envelope
- name: ScanProgress
  property_count: 11
  slug: compatlab-me-scan-progress
- name: SearchResponse
  property_count: 2
  slug: compatlab-me-search-response
jsonld:
- class_count: 5
  name: Compatlab Me Context
  property_count: 27
  slug: compatlab-me-context
layout: provider
mcp_servers:
- description: Official remote MCP server from CompatLab (Streamable HTTP, anonymous) exposing two read-only tools over the public read API. Tools never start scans.
  name: CompatLab MCP Server
  slug: compatlab-mcp-server
modified: '2026-11-04'
name: CompatLab
nav: Providers
network: true
overview: 'CompatLab publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 4 APIs, including Packages API, Reports API, Scans API, and 1 more. Tagged areas include Company, npm, JavaScript, Node.js, and Bun.


  The CompatLab catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  CompatLab''s developer surface includes CLI, changelog, documentation, API reference, engineering blog, and 31 more developer resources.'
plans:
- name: CompatLab Plans Pricing
  plan_count: 0
  slug: compatlab-me-plans-pricing
random_paper: 2
rate_limits:
- limit_count: 3
  name: CompatLab Rate Limits
  slug: compatlab-me-rate-limits
rules:
- authorship: generated
  effective_rule_count: 80
  extends:
  - spectral:oas
  name: CompatLab API Rules
  rule_count: 39
  severity_counts:
    error: 37
    hint: 0
    info: 1
    warn: 1
  slug: compatlab-me-rules
score:
  band: developing
  composite: 49.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.54
      facet: regulatory
      mean: 15.1
      score: 25.4
      weight: 0.15
    base: 47.95
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 49.49
  coverage:
    artifact_dirs: 35
    catalog_earned: 74.8
    catalog_earned_first_party: 12.0
    catalog_gap: 40.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 29.8
    contract_governance: 22.0
    contract_quality: 62.5
    developer_ergonomics: 29.7
    discoverability: 85.0
    operational_transparency: 71.4
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 49.5
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 4
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 25.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: this provider''s published contracts declare no write operations, and a read-only API cannot create-or-update. Excluded from the denominator, not zeroed.'
    reason: read_only
security:
- kind: authentication
  name: CompatLab Authentication
  slug: compatlab-me-authentication
  summary_line: 0 schemes
- kind: domain-security
  name: CompatLab Domain Security
  slug: compatlab-me-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: CompatLab Vulnerability Disclosure
  slug: compatlab-me-vulnerability-disclosure
  summary_line: no policy recorded
skill_count: 2
skills:
- name: check-npm-package-compatibility
  slug: compatlab-me-check-npm-package-compatibility
  url: https://artifacts.apis.io/compatlab-me/skills/compatlab-me-check-npm-package-compatibility.md
- name: track-scan-progress
  slug: compatlab-me-track-scan-progress
  url: https://artifacts.apis.io/compatlab-me/skills/compatlab-me-track-scan-progress.md
slug: compatlab-me
tags:
- Company
- npm
- JavaScript
- Node.js
- Bun
- Deno
- Compatibility Testing
- Developer Tools
- Open Source
- MCP
website: https://compatlab.me/
---
