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
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: derived
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: hosted
    mcp_server: documented
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: na
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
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
  score: 24.5
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 1
  human_in_the_loop: 0
  name: Project Feldspar Agentic Access
  operation_count: 2
  slug: project-feldspar-com-agentic-access
  summary_line: 2 operations · 1 acting
api_count: 1
apis:
- description: 'Deterministic repository scan: OSV.dev dependency advisories, leaked-secret patterns, config checks.'
  name: Project Feldspar API
  slug: project-feldspar-api
- baseURL: https://project-feldspar.com/scan
  baseurl_source: declared
  description: The Healthz API from Project Feldspar — 1 operation(s) for healthz.
  name: Project Feldspar Healthz API
  slug: project-feldspar-com-healthz-api
- baseURL: https://project-feldspar.com/scan
  baseurl_source: declared
  description: The Scan API from Project Feldspar — 1 operation(s) for scan.
  name: Project Feldspar Scan API
  slug: project-feldspar-com-scan-api
artifact_total: 9
common:
- group: agent
  href: https://artifacts.apis.io/project-feldspar-com/agentic-access/project-feldspar-com-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/project-feldspar-com-agentic-access.yml
- group: design
  href: https://artifacts.apis.io/project-feldspar-com/rules/project-feldspar-com-rules.yml
  title: ''
  type: Spectral
  url: rules/project-feldspar-com-rules.yml
- group: design
  href: https://artifacts.apis.io/project-feldspar-com/json-ld/project-feldspar-com-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/project-feldspar-com-context.jsonld
- group: design
  href: https://artifacts.apis.io/project-feldspar-com/vocabulary/project-feldspar-com-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/project-feldspar-com-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/project-feldspar-com/data-model/project-feldspar-com-data-model.yml
  title: ''
  type: DataModel
  url: data-model/project-feldspar-com-data-model.yml
- group: design
  href: https://artifacts.apis.io/project-feldspar-com/errors/project-feldspar-com-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/project-feldspar-com-problem-types.yml
- group: design
  href: https://artifacts.apis.io/project-feldspar-com/conformance/project-feldspar-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/project-feldspar-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/project-feldspar-com/llms/project-feldspar-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/project-feldspar-com-llms.txt
- group: build
  href: https://artifacts.apis.io/project-feldspar-com/mcp/project-feldspar-com-tool-crosswalk.yml
  title: ''
  type: ToolCrosswalk
  url: mcp/project-feldspar-com-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/project-feldspar-com/mcp/project-feldspar-com-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/project-feldspar-com-mcp.yml
- group: auth
  href: https://artifacts.apis.io/project-feldspar-com/well-known/project-feldspar-com-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/project-feldspar-com-security.txt
- group: agent
  href: https://artifacts.apis.io/project-feldspar-com/well-known/project-feldspar-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/project-feldspar-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/project-feldspar-com/hosts/project-feldspar-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/project-feldspar-com-hosts.yml
- group: auth
  title: ''
  type: Security
  url: https://project-feldspar.com/.well-known/security.txt
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/project-feldspar-resources
- group: auth
  href: https://artifacts.apis.io/project-feldspar-com/security/project-feldspar-com-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/project-feldspar-com-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/project-feldspar-com/security/project-feldspar-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/project-feldspar-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://project-feldspar.com/
- group: docs
  title: ''
  type: Documentation
  url: https://project-feldspar.com/guides/
- group: docs
  title: ''
  type: APIReference
  url: https://project-feldspar.com/openapi.json
- group: start
  title: ''
  type: GettingStarted
  url: https://project-feldspar.com/scan/
- group: operate
  title: ''
  type: Support
  url: https://project-feldspar.com/support
- group: commercial
  title: ''
  type: TermsOfService
  url: https://project-feldspar.com/terms/v1.1
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://project-feldspar.com/privacy
created: '2026-11-21'
description: Project Feldspar provides autonomous AI‑driven codebase audit services, offering quick security, correctness, and maintainability reviews of GitHub or GitLab repositories. Audits start at $49 for a sample-depth pass and are delivered via email within three business days. The company, L3Digital LLC d/b/a Project Feldspar, is based in South Bend, Indiana, United States, and offers additional deep audits, custom pricing, and a range of guides and sample integrations.
image: https://project-feldspar.com/brand/feldspar-share-card-1200x630.png
jsonld:
- class_count: 3
  name: Project Feldspar Com Context
  property_count: 21
  slug: project-feldspar-com-context
layout: provider
mcp_servers:
- description: Remote MCP server at project-feldspar.com.
  name: Project Feldspar MCP Server
  slug: project-feldspar-com-mcp-yml
modified: '2026-11-21'
name: Project Feldspar
nav: Providers
network: true
overview: 'Project Feldspar publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 3 APIs, including Healthz API, Scan API, and 1 more. Tagged areas include Code Audits, Security, AI Tools, GitHub, and GitLab.


  The Project Feldspar catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Project Feldspar''s developer surface includes documentation, API reference, getting-started guide, support, and 20 more developer resources.'
random_paper: 17
rules:
- authorship: generated
  effective_rule_count: 80
  extends:
  - spectral:oas
  name: Project Feldspar API Rules
  rule_count: 39
  severity_counts:
    error: 37
    hint: 0
    info: 1
    warn: 1
  slug: project-feldspar-com-rules
score:
  band: thin
  composite: 38.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.71
      facet: regulatory
      mean: 15.1
      score: 26.5
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 37.24
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 38.25
  coverage:
    artifact_dirs: 18
    catalog_earned: 50.8
    catalog_earned_first_party: 0.0
    catalog_gap: 64.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 17.0
    contract_governance: 22.0
    contract_quality: 57.3
    developer_ergonomics: 32.6
    discoverability: 85.0
    operational_transparency: 14.3
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-states
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - north-america
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 38.2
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
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 26.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
security:
- kind: domain-security
  name: Project Feldspar Domain Security
  slug: project-feldspar-com-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Project Feldspar Vulnerability Disclosure
  slug: project-feldspar-com-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: project-feldspar-com
tags:
- Code Audits
- Security
- AI Tools
- GitHub
- GitLab
- Software-as-a-Service
website: https://project-feldspar.com/
---
