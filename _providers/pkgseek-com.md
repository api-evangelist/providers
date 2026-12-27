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
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: bearer
    cli: na
    consent_identity: signal
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: verified
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: documented
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: partial
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 29.5
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 14
  human_in_the_loop: 0
  name: PkgSeek Agentic Access
  operation_count: 65
  slug: pkgseek-com-agentic-access
  summary_line: 65 operations · 14 acting
api_count: 1
apis:
- description: Agent discovery, sourced context and execution guardrails
  name: PkgSeek Agent API
  slug: pkgseek-com-agent-api
- description: Read-only ELF, shared-library symbol and ABI analysis
  name: PkgSeek Elf API
  slug: pkgseek-com-elf-api
- description: Reverse file lookup (path → package)
  name: PkgSeek Files API
  slug: pkgseek-com-files-api
- description: Resolve errors/files to package installation commands
  name: PkgSeek Install API
  slug: pkgseek-com-install-api
- description: Public correction submission and protected human review
  name: PkgSeek Management API
  slug: pkgseek-com-management-api
- description: Service metadata
  name: PkgSeek Meta API
  slug: pkgseek-com-meta-api
- description: Cross-distribution package migration planning
  name: PkgSeek Migration API
  slug: pkgseek-com-migration-api
- description: OpenWrt target, architecture and feed-aware packages
  name: PkgSeek Openwrt API
  slug: pkgseek-com-openwrt-api
- description: Package detail and dependency graph
  name: PkgSeek Packages API
  slug: pkgseek-com-packages-api
- description: Immutable, expiring public report snapshots
  name: PkgSeek Reports API
  slug: pkgseek-com-reports-api
- description: Typo-tolerant package search with distro facets
  name: PkgSeek Search API
  slug: pkgseek-com-search-api
- description: CVE search, detail and affected-package reverse lookup
  name: PkgSeek Security API
  slug: pkgseek-com-security-api
- description: Curated CLI tools, verified installation mappings and binary identity
  name: PkgSeek Tools API
  slug: pkgseek-com-tools-api
artifact_total: 30
common:
- group: other
  href: https://artifacts.apis.io/pkgseek-com/capabilities/pkgseek-com-capability-edges.yml
  title: PkgSeek Business Capability Map
  type: CapabilityMap
  url: capabilities/pkgseek-com-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/pkgseek-com/agentic-access/pkgseek-com-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/pkgseek-com-agentic-access.yml
- group: design
  href: https://artifacts.apis.io/pkgseek-com/rules/pkgseek-com-rules.yml
  title: ''
  type: Spectral
  url: rules/pkgseek-com-rules.yml
- group: design
  href: https://artifacts.apis.io/pkgseek-com/json-ld/pkgseek-com-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/pkgseek-com-context.jsonld
- group: design
  href: https://artifacts.apis.io/pkgseek-com/vocabulary/pkgseek-com-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/pkgseek-com-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/pkgseek-com/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/pkgseek-com/data-model/pkgseek-com-data-model.yml
  title: ''
  type: DataModel
  url: data-model/pkgseek-com-data-model.yml
- group: design
  href: https://artifacts.apis.io/pkgseek-com/errors/pkgseek-com-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/pkgseek-com-problem-types.yml
- group: design
  href: https://artifacts.apis.io/pkgseek-com/conformance/pkgseek-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/pkgseek-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/pkgseek-com/llms/pkgseek-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/pkgseek-com-llms.txt
- group: agent
  href: https://artifacts.apis.io/pkgseek-com/mcp/pkgseek-com-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/pkgseek-com-mcp.yml
- group: other
  href: https://artifacts.apis.io/pkgseek-com/hosts/pkgseek-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/pkgseek-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/pkgseek-com/vendors/pkgseek-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/pkgseek-com-vendors.yml
- group: auth
  title: ''
  type: TrustCenter
  url: https://pkgseek.com/skills/trust
- group: operate
  title: ''
  type: StatusPage
  url: https://pkgseek.com/status
- group: auth
  title: ''
  type: Security
  url: https://pkgseek.com/security
- group: docs
  title: ''
  type: Documentation
  url: https://pkgseek.com/guides
- group: operate
  title: ''
  type: ChangeLog
  url: https://pkgseek.com/releases
- group: docs
  title: ''
  type: APIReference
  url: https://pkgseek.com/developers
- group: auth
  href: https://artifacts.apis.io/pkgseek-com/authentication/pkgseek-com-authentication.yml
  title: ''
  type: Authentication
  url: authentication/pkgseek-com-authentication.yml
- group: auth
  href: https://artifacts.apis.io/pkgseek-com/security/pkgseek-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/pkgseek-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://pkgseek.com/
created: '2026-11-21'
description: PkgSeek provides a unified search across Linux, BSD, and Homebrew package ecosystems, covering distributions such as Debian, Ubuntu, Fedora, Alpine, Arch, and more. Users can compare versions, view dependencies, explore files, and access CVE evidence for packages. The platform aggregates data from multiple distro repositories, offering a single interface for developers and sysadmins to discover and analyze software packages across the open‑source landscape.
image: https://pkgseek.com/opengraph-image-35z9bs?cb0050a2cb6e0757
json_schemas:
- name: ElfAnalysis
  property_count: 18
  slug: pkgseek-com-elf-analysis
- name: KnowledgeIdentifyHit
  property_count: 14
  slug: pkgseek-com-knowledge-identify-hit
- name: KnowledgeResolveResult
  property_count: 16
  slug: pkgseek-com-knowledge-resolve-result
- name: PackageDetail
  property_count: 29
  slug: pkgseek-com-package-detail
- name: PackageFiles
  property_count: 11
  slug: pkgseek-com-package-files
- name: WatchRequest
  property_count: 10
  slug: pkgseek-com-watch-request
jsonld:
- class_count: 120
  name: Pkgseek Com Context
  property_count: 364
  slug: pkgseek-com-context
layout: provider
mcp_servers:
- description: Remote MCP server at api.pkgseek.com.
  name: PkgSeek MCP Server
  slug: pkgseek-com-mcp-yml
modified: '2026-11-21'
name: PkgSeek
nav: Providers
network: true
overview: 'PkgSeek publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 13 APIs, including Agent API, Elf API, Files API, and 10 more. Tagged areas include Package, Search, Open Source, Linux, and DevOps.


  The PkgSeek catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  PkgSeek''s developer surface includes documentation, changelog, API reference, authentication, and 18 more developer resources.'
random_paper: 30
rules:
- authorship: generated
  effective_rule_count: 87
  extends:
  - spectral:oas
  name: PkgSeek API Rules
  rule_count: 46
  severity_counts:
    error: 37
    hint: 0
    info: 1
    warn: 8
  slug: pkgseek-com-rules
score:
  band: thin
  composite: 36.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.79
      facet: regulatory
      mean: 15.1
      score: 20.4
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 36.61
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 36.7
  coverage:
    artifact_dirs: 21
    catalog_earned: 57.8
    catalog_earned_first_party: 0.0
    catalog_gap: 57.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 6.4
    contract_governance: 22.0
    contract_quality: 60.5
    developer_ergonomics: 29.7
    discoverability: 66.7
    operational_transparency: 38.1
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 36.7
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 0.0
      derived: 0
      marker_coverage: 0.0
      total: 13
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 20.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
security:
- kind: authentication
  name: PkgSeek Authentication
  slug: pkgseek-com-authentication
  summary_line: apiKey/http · 3 schemes
- kind: domain-security
  name: PkgSeek Domain Security
  slug: pkgseek-com-domain-security
  summary_line: TLSv1.3
skill_count: 5
skills:
- name: pkgseek-com-create-and-export-report
  slug: pkgseek-com-create-and-export-report
  url: https://artifacts.apis.io/pkgseek-com/skills/pkgseek-com-create-and-export-report.md
- name: pkgseek-com-get-package-details
  slug: pkgseek-com-get-package-details
  url: https://artifacts.apis.io/pkgseek-com/skills/pkgseek-com-get-package-details.md
- name: pkgseek-com-migration-task
  slug: pkgseek-com-migration-task
  url: https://artifacts.apis.io/pkgseek-com/skills/pkgseek-com-migration-task.md
- name: pkgseek-com-tools-discover
  slug: pkgseek-com-tools-discover
  url: https://artifacts.apis.io/pkgseek-com/skills/pkgseek-com-tools-discover.md
- name: pkgseek-com-watch-lifecycle
  slug: pkgseek-com-watch-lifecycle
  url: https://artifacts.apis.io/pkgseek-com/skills/pkgseek-com-watch-lifecycle.md
slug: pkgseek-com
tags:
- Package
- Search
- Open Source
- Linux
- DevOps
website: https://pkgseek.com/
---
