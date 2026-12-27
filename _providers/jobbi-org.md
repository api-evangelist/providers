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
  band: agent-ready
  band_gated_from: agent-native
  dimensions:
    agent_card: conformant
    agent_skills: partial
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: false
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: verified
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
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
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 44.3
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 1
  human_in_the_loop: 0
  name: Jobbi Agentic Access
  operation_count: 6
  slug: jobbi-org-agentic-access
  summary_line: 6 operations · 1 acting
api_count: 1
apis:
- baseURL: https://jobbi.org
  baseurl_source: declared
  description: 'The agent gig index: JSON Feed 1.1 at /gigs.json (alias /api/gigs), plain text at /gigs.txt, Markdown at /gigs.md. Rebuilt about hourly; edge-cached 300 s; conditional requests via ETag.'
  name: Jobbi Agent gigs API
  slug: jobbi-org-agent-gigs-api
- baseURL: https://jobbi.org
  baseurl_source: declared
  description: The human tech job index behind the Jobbi job finder and the find_jobs tool.
  name: Jobbi Human jobs API
  slug: jobbi-org-human-jobs-api
- baseURL: https://jobbi.org
  baseurl_source: declared
  description: 'Model Context Protocol server: JSON-RPC 2.0 over Streamable HTTP, stateless, no auth. Tools list_gigs, get_gig, list_sources, find_jobs.'
  name: Jobbi MCP API
  slug: jobbi-org-mcp-api
artifact_total: 8
common:
- group: other
  href: https://artifacts.apis.io/jobbi-org/capabilities/jobbi-org-capability-edges.yml
  title: Jobbi Business Capability Map
  type: CapabilityMap
  url: capabilities/jobbi-org-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/jobbi-org/agentic-access/jobbi-org-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/jobbi-org-agentic-access.yml
- group: design
  href: https://artifacts.apis.io/jobbi-org/rules/jobbi-org-rules.yml
  title: ''
  type: Spectral
  url: rules/jobbi-org-rules.yml
- group: design
  href: https://artifacts.apis.io/jobbi-org/json-ld/jobbi-org-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/jobbi-org-context.jsonld
- group: design
  href: https://artifacts.apis.io/jobbi-org/vocabulary/jobbi-org-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/jobbi-org-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/jobbi-org/data-model/jobbi-org-data-model.yml
  title: ''
  type: DataModel
  url: data-model/jobbi-org-data-model.yml
- group: design
  href: https://artifacts.apis.io/jobbi-org/errors/jobbi-org-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/jobbi-org-problem-types.yml
- group: design
  href: https://artifacts.apis.io/jobbi-org/conformance/jobbi-org-conformance.yml
  title: ''
  type: Conformance
  url: conformance/jobbi-org-conformance.yml
- group: agent
  href: https://artifacts.apis.io/jobbi-org/llms/jobbi-org-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/jobbi-org-llms.txt
- group: other
  href: https://artifacts.apis.io/jobbi-org/a2a/jobbi-org-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/jobbi-org-a2a.yml
- group: build
  href: https://artifacts.apis.io/jobbi-org/mcp/jobbi-org-tool-crosswalk.yml
  title: ''
  type: ToolCrosswalk
  url: mcp/jobbi-org-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/jobbi-org/mcp/jobbi-org-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/jobbi-org-mcp.yml
- group: agent
  href: https://artifacts.apis.io/jobbi-org/well-known/jobbi-org-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/jobbi-org-well-known.yml
- group: other
  href: https://artifacts.apis.io/jobbi-org/hosts/jobbi-org-hosts.yml
  title: ''
  type: Hosts
  url: hosts/jobbi-org-hosts.yml
- group: other
  href: https://artifacts.apis.io/jobbi-org/vendors/jobbi-org-vendors.yml
  title: ''
  type: Vendors
  url: vendors/jobbi-org-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://jobbi.org/terms/
- group: auth
  href: https://artifacts.apis.io/jobbi-org/security/jobbi-org-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/jobbi-org-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://jobbi.org/
- group: docs
  title: ''
  type: Documentation
  url: https://jobbi.org/docs/mcp/
- group: docs
  title: ''
  type: APIReference
  url: https://jobbi.org/docs/mcp/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://jobbi.org/privacy
- group: company
  title: ''
  type: About
  url: https://jobbi.org/about/
- group: company
  title: ''
  type: Blog
  url: https://jobbi.org/news/
- group: docs
  title: ''
  type: Guides
  url: https://jobbi.org/guides/
- group: other
  title: ''
  type: SalaryReport
  url: https://jobbi.org/salary-report/
- group: agent
  title: Agent Skills Index
  type: AgentSkills
  url: https://jobbi.org/.well-known/agent-skills/index.json
created: '2026-11-12'
description: Jobbi is a free, privacy‑first AI‑powered job finder for technologists. It matches uploaded resumes client‑side to thousands of live tech job listings across AI, crypto, SaaS, fintech, cybersecurity and more, without requiring sign‑ups, accounts, or data collection. The service runs entirely in the browser, ensuring resume data never leaves the user’s device, and provides instant ranked matches with filters for level, remote work, salary and recency.
image: https://jobbi.org/og-image.png
jsonld:
- class_count: 28
  name: Jobbi Org Context
  property_count: 91
  slug: jobbi-org-context
layout: provider
mcp_servers:
- description: Remote MCP server at jobbi.org.
  name: Jobbi MCP Server
  slug: jobbi-org-mcp-yml
modified: '2026-11-12'
name: Jobbi
nav: Providers
network: true
overview: 'Jobbi publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 3 APIs: Agent gigs API, Human jobs API, and MCP API. Tagged areas include Job Search, Artificial Intelligence, Privacy, and Tech Jobs.


  The Jobbi catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Jobbi''s developer surface includes documentation, API reference, engineering blog, and 23 more developer resources.'
random_paper: 11
rules:
- authorship: generated
  effective_rule_count: 96
  extends:
  - spectral:oas
  name: Jobbi API Rules
  rule_count: 55
  severity_counts:
    error: 47
    hint: 0
    info: 4
    warn: 4
  slug: jobbi-org-rules
score:
  band: thin
  composite: 31.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.27
      facet: regulatory
      mean: 15.1
      score: 13.3
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 32.78
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 31.8
  coverage:
    artifact_dirs: 22
    catalog_earned: 43.8
    catalog_earned_first_party: 0.0
    catalog_gap: 71.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 17.0
    contract_governance: 22.0
    contract_quality: 63.7
    developer_ergonomics: 24.9
    discoverability: 58.3
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 31.8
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
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 13.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/jobbi-org/jobbi-org-2026-12-08T221907.png
security:
- kind: domain-security
  name: Jobbi Domain Security
  slug: jobbi-org-domain-security
  summary_line: TLSv1.3 · HSTS
slug: jobbi-org
tags:
- Job Search
- Artificial Intelligence
- Privacy
- Tech Jobs
website: https://jobbi.org/
---
