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
  - sandbox
  trial: false
  try_now: false
agent_readiness:
  band: agent-ready
  band_gated_from: agent-native
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: verified
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: hosted
    mcp_server: verified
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
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 53.6
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 0
  human_in_the_loop: 0
  name: DeSci Labs Agentic Access
  operation_count: 12
  slug: desci-labs-agentic-access
  summary_line: 12 operations
api_count: 1
apis:
- baseURL: https://beta.dpid.org/api
  baseurl_source: declared
  conformant_ops: 0
  description: '**Data utilities** - IPFS-related utilities like folder tree listing by dPID or CID. Useful for directory browsing UIs and content explorers.'
  name: DeSci Labs Data API
  slug: desci-labs-data-api
- baseURL: https://beta.dpid.org/api
  baseurl_source: declared
  conformant_ops: 4
  description: '**Research discovery and browse functionality** - Ideal for browse pages, search, and analytics. Paginated lists of research objects with optional metadata resolution, version history, and filtering c'
  name: DeSci Labs Query API
  slug: desci-labs-query-api
- baseURL: https://beta.dpid.org/api
  baseurl_source: declared
  description: '**Individual research object resolution** - Perfect for detail pages, file access, and direct DPID links. Get complete research objects with full version history, specific files, or content in differe'
  name: DeSci Labs Resolve API
  slug: desci-labs-resolve-api
artifact_total: 13
collections:
- collection_type: open
  name: dPID Resolver Data API
  slug: open-desci-labs-data-api
- collection_type: open
  name: dPID Resolver Data Query API
  slug: open-desci-labs-query-api
- collection_type: open
  name: dPID Resolver Data Resolve API
  slug: open-desci-labs-resolve-api
common:
- group: company
  title: ''
  type: Website
  url: https://www.desci.com/
- group: other
  href: https://artifacts.apis.io/desci-labs/capabilities/desci-labs-capability-edges.yml
  title: DeSci Labs Business Capability Map
  type: CapabilityMap
  url: capabilities/desci-labs-capability-edges.yml
- group: other
  href: https://artifacts.apis.io/desci-labs/overlays/desci-labs-dpid-resolver-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/desci-labs-dpid-resolver-overlay.yaml
- group: auth
  href: https://artifacts.apis.io/desci-labs/security/desci-labs-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/desci-labs-domain-security.yml
- group: agent
  href: https://artifacts.apis.io/desci-labs/agentic-access/desci-labs-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/desci-labs-agentic-access.yml
- group: build
  href: https://artifacts.apis.io/desci-labs/packages/desci-labs-packages.yml
  title: ''
  type: Packages
  url: packages/desci-labs-packages.yml
- group: build
  href: https://artifacts.apis.io/desci-labs/packages/desci-labs-packages.yml
  title: ''
  type: SDKs
  url: packages/desci-labs-packages.yml
- group: agent
  href: https://artifacts.apis.io/desci-labs/mcp/desci-labs-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/desci-labs-mcp.yml
- group: agent
  href: https://artifacts.apis.io/desci-labs/llms/desci-labs-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/desci-labs-llms.txt
- group: auth
  href: https://artifacts.apis.io/desci-labs/authentication/desci-labs-authentication.yml
  title: ''
  type: Authentication
  url: authentication/desci-labs-authentication.yml
- group: design
  href: https://artifacts.apis.io/desci-labs/conventions/desci-labs-conventions.yml
  title: ''
  type: Conventions
  url: conventions/desci-labs-conventions.yml
- group: design
  href: https://artifacts.apis.io/desci-labs/conformance/desci-labs-conformance.yml
  title: ''
  type: Conformance
  url: conformance/desci-labs-conformance.yml
- group: design
  href: https://artifacts.apis.io/desci-labs/lifecycle/desci-labs-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/desci-labs-lifecycle.yml
- group: operate
  title: ''
  type: StatusPage
  url: https://status.desci.com
- group: start
  href: https://artifacts.apis.io/desci-labs/sandbox/desci-labs-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/desci-labs-sandbox.yml
- group: agent
  href: https://artifacts.apis.io/desci-labs/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: docs
  title: ''
  type: Documentation
  url: https://docs.desci.com
- group: docs
  title: ''
  type: APIReference
  url: https://beta.dpid.org/api-docs/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://desci-labs.github.io/nodes/
- group: start
  title: ''
  type: GettingStarted
  url: https://github.com/desci-labs/nodes-integration-template
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/desci-labs
- group: company
  title: ''
  type: Blog
  url: https://www.desci.com/blog
- group: operate
  title: ''
  type: Support
  url: https://docs.desci.com/find-help
- group: start
  title: ''
  type: SignUp
  url: https://nodes.desci.com
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.desci.com/terms-of-service
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.desci.com/privacy
- group: commercial
  href: https://artifacts.apis.io/desci-labs/terms/desci-labs-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/desci-labs-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/desci-labs/privacy/desci-labs-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/desci-labs-privacy-policy.yml
- group: docs
  href: https://artifacts.apis.io/desci-labs/ai-preferences/desci-labs-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/desci-labs-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/desci-labs/data-license/desci-labs-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/desci-labs-data-license.yml
created: '2026-07-17'
description: DeSci Labs builds decentralized-science infrastructure for open, verifiable, and AI-native scholarly communication. Its products include DeSci Publish (DeSci Nodes) — a preprint and open-access publishing platform with rapid peer review and versioned, PID-addressed research objects; SciWeave — an AI research-discovery engine over 300M+ scientific works that ships a hosted Model Context Protocol (MCP) server; the DeSci Referee Finder for editorial reviewer matching; and the open-source dPID Resolver, an HTTP API that bridges decentralized persistent identifiers (dPIDs) to IPFS content and the Ceramic network. Developers integrate via the @desci-labs/nodes-lib client library and the public dPID Resolver API. Backed by hv-capital.
image: https://avatars.githubusercontent.com/desci-labs
layout: provider
mcp_servers:
- description: Claude connector for research paper search and AI-powered answers grounded in SciWeave's index of 300M+ scientific works; all tools are read-only and return verifiable DOIs.
  name: SciWeave MCP Server
  slug: sciweave-mcp-server
modified: '2026-07-18'
name: DeSci Labs
nav: Providers
network: true
overview: 'DeSci Labs publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 3 APIs: Data API, Query API, and Resolve API. Tagged areas include Company, Ai Enterprise Software, Research Infrastructure, Decentralized Science, and Scholarly Communication.


  The DeSci Labs catalog on APIs.io includes 1 Spectral governance ruleset.


  DeSci Labs'' developer surface includes authentication, sandbox, documentation, API reference, getting-started guide, engineering blog, support, and 23 more developer resources.'
random_paper: 23
rules:
- authorship: generated
  effective_rule_count: 101
  extends:
  - spectral:oas
  name: DeSci Labs API Rules
  rule_count: 60
  severity_counts:
    error: 52
    hint: 0
    info: 5
    warn: 3
  slug: desci-labs-rules
score:
  band: developing
  composite: 46.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.21
      facet: regulatory
      mean: 18.4
      score: 19.8
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 46.81
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 46.31
  coverage:
    artifact_dirs: 33
    catalog_earned: 41.5
    catalog_earned_first_party: 0.0
    catalog_gap: 73.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 40.4
    contract_governance: 18.2
    contract_quality: 49.1
    developer_ergonomics: 71.5
    discoverability: 75.0
    operational_transparency: 19.0
  previous_composite: 46.3
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 3
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Education & Research
    regime_id: education
    score: 19.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/desci-labs/desci-labs-2026-07-25T211750.png
security:
- kind: authentication
  name: DeSci Labs Authentication
  slug: desci-labs-authentication
  summary_line: none/apiKey/oauth2 · 4 schemes
- kind: domain-security
  name: DeSci Labs Domain Security
  slug: desci-labs-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 2
skills:
- name: Query and page through research objects
  slug: desci-labs-query-research-objects
  url: https://artifacts.apis.io/desci-labs/skills/desci-labs-query-research-objects.md
- name: Resolve a dPID to a research object
  slug: desci-labs-resolve-dpid
  url: https://artifacts.apis.io/desci-labs/skills/desci-labs-resolve-dpid.md
slug: desci-labs
tags:
- Company
- Ai Enterprise Software
- Research Infrastructure
- Decentralized Science
- Scholarly Communication
- Persistent Identifiers
- Open Access
- AI Research Tools
- IPFS
- MCP
website: https://www.desci.com/
---
