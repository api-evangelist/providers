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
  band: agent-native
  dimensions:
    agent_card: false
    agent_skills: verified
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: false
    cli: na
    consent_identity: signal
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: verified
    event_surface_described: false
    idempotency: verified
    markdown_negotiation: true
    mcp_registry_listing: hosted
    mcp_server: documented
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: partial
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: false
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: verified
    ratelimit_headers_declared: full
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 45.7
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 3
  human_in_the_loop: 0
  name: JENRIKS Agentic Access
  operation_count: 41
  slug: jenriks-com-agentic-access
  summary_line: 41 operations · 3 acting
api_count: 1
apis:
- baseURL: https://jenriks.com
  baseurl_source: declared
  description: Feeds, structured-data feeds and markdown twins
  name: JENRIKS Content API
  slug: jenriks-com-content-api
- baseURL: https://jenriks.com
  baseurl_source: declared
  description: Well-known and machine-readable documents
  name: JENRIKS Discovery documents API
  slug: jenriks-com-discovery-documents-api
- baseURL: https://jenriks.com
  baseurl_source: declared
  description: Model Context Protocol server (Streamable HTTP, JSON responses)
  name: JENRIKS MCP API
  slug: jenriks-com-mcp-api
- baseURL: https://jenriks.com
  baseurl_source: declared
  description: Natural-language search endpoint following the NLWeb protocol (JSON or SSE)
  name: JENRIKS NL Web API
  slug: jenriks-com-nlweb-api
- baseURL: https://jenriks.com
  baseurl_source: declared
  description: Search and fetch photographs from the archive
  name: JENRIKS Photos API
  slug: jenriks-com-photos-api
- baseURL: https://jenriks.com
  baseurl_source: declared
  description: Site-level information, batch requests and health
  name: JENRIKS Site API
  slug: jenriks-com-site-api
artifact_total: 19
common:
- group: other
  href: https://artifacts.apis.io/jenriks-com/capabilities/jenriks-com-capability-edges.yml
  title: JENRIKS Business Capability Map
  type: CapabilityMap
  url: capabilities/jenriks-com-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/jenriks-com/agentic-access/jenriks-com-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/jenriks-com-agentic-access.yml
- group: design
  href: https://artifacts.apis.io/jenriks-com/rules/jenriks-com-rules.yml
  title: ''
  type: Spectral
  url: rules/jenriks-com-rules.yml
- group: design
  href: https://artifacts.apis.io/jenriks-com/json-ld/jenriks-com-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/jenriks-com-context.jsonld
- group: design
  href: https://artifacts.apis.io/jenriks-com/vocabulary/jenriks-com-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/jenriks-com-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/jenriks-com/data-model/jenriks-com-data-model.yml
  title: ''
  type: DataModel
  url: data-model/jenriks-com-data-model.yml
- group: design
  href: https://artifacts.apis.io/jenriks-com/conventions/jenriks-com-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/jenriks-com-conventions.yml
- group: design
  href: https://artifacts.apis.io/jenriks-com/conventions/jenriks-com-conventions.yml
  title: ''
  type: Conventions
  url: conventions/jenriks-com-conventions.yml
- group: auth
  href: https://artifacts.apis.io/jenriks-com/security/jenriks-com-vulnerability-disclosure.yml
  title: ''
  type: Security
  url: security/jenriks-com-vulnerability-disclosure.yml
- group: design
  href: https://artifacts.apis.io/jenriks-com/errors/jenriks-com-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/jenriks-com-problem-types.yml
- group: design
  href: https://artifacts.apis.io/jenriks-com/conformance/jenriks-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/jenriks-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/jenriks-com/llms/jenriks-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/jenriks-com-llms.txt
- group: build
  href: https://artifacts.apis.io/jenriks-com/mcp/jenriks-com-tool-crosswalk.yml
  title: ''
  type: ToolCrosswalk
  url: mcp/jenriks-com-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/jenriks-com/mcp/jenriks-com-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/jenriks-com-mcp.yml
- group: auth
  href: https://artifacts.apis.io/jenriks-com/well-known/jenriks-com-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/jenriks-com-security.txt
- group: agent
  href: https://artifacts.apis.io/jenriks-com/well-known/jenriks-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/jenriks-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/jenriks-com/hosts/jenriks-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/jenriks-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/jenriks-com/vendors/jenriks-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/jenriks-com-vendors.yml
- group: start
  title: ''
  type: SignUp
  url: https://jenriks.com/2022/04/05/register/
- group: auth
  href: https://artifacts.apis.io/jenriks-com/security/jenriks-com-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/jenriks-com-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/jenriks-com/security/jenriks-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/jenriks-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://jenriks.com/
- group: docs
  title: ''
  type: Documentation
  url: https://jenriks.com/developers/
- group: docs
  title: ''
  type: APIReference
  url: https://jenriks.com/openapi.json
- group: agent
  title: ''
  type: LLMS
  url: https://jenriks.com/llms.txt
- group: company
  title: ''
  type: Blog
  url: https://jenriks.com/
- group: agent
  title: Agent Skills Index
  type: AgentSkills
  url: https://jenriks.com/.well-known/agent-skills/index.json
created: '2026-11-12'
description: JENRIKS is the world’s longest‑running daily photoblog, publishing one photo every day since January 1 2006. It showcases daily photography from its founders and contributors, offering a rich archive of images, blog posts, and community engagement across multiple social platforms. The site provides an API for accessing photoblog metadata, image URLs, and related content, supporting developers in building integrations and visual applications.
image: https://img.jenriks.com/large/EH3828_Absorb_DSCF1728.jpg
json_schemas:
- name: AiCatalog
  property_count: 3
  slug: jenriks-com-ai-catalog
- name: McpServerCard
  property_count: 24
  slug: jenriks-com-mcp-server-card
- name: NlwebAnswer
  property_count: 4
  slug: jenriks-com-nlweb-answer
- name: NlwebRequest
  property_count: 9
  slug: jenriks-com-nlweb-request
- name: PhotoSearchResult
  property_count: 9
  slug: jenriks-com-photo-search-result
- name: SiteOverview
  property_count: 11
  slug: jenriks-com-site-overview
jsonld:
- class_count: 24
  name: Jenriks Com Context
  property_count: 111
  slug: jenriks-com-context
layout: provider
mcp_servers:
- description: Remote MCP server at jenriks.com.
  name: JENRIKS MCP Server
  slug: jenriks-com-mcp-yml
modified: '2026-11-12'
name: JENRIKS
nav: Providers
network: true
overview: 'JENRIKS publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 6 APIs, including Content API, Discovery documents API, MCP API, and 3 more. Tagged areas include Photography, Blog, Media, and Community.


  The JENRIKS catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  JENRIKS''s developer surface includes signup flow, documentation, API reference, engineering blog, and 23 more developer resources.'
random_paper: 2
rate_limits:
- limit_count: 0
  name: JENRIKS Rate Limits
  slug: jenriks-com-rate-limits
rules:
- authorship: generated
  effective_rule_count: 109
  extends:
  - spectral:oas
  name: JENRIKS API Rules
  rule_count: 68
  severity_counts:
    error: 54
    hint: 0
    info: 4
    warn: 10
  slug: jenriks-com-rules
score:
  band: thin
  composite: 35.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.44
      facet: regulatory
      mean: 15.1
      score: 18.0
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 35.82
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 35.55
  coverage:
    artifact_dirs: 24
    catalog_earned: 57.8
    catalog_earned_first_party: 0.0
    catalog_gap: 57.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 10.6
    contract_governance: 22.0
    contract_quality: 68.7
    developer_ergonomics: 24.9
    discoverability: 76.7
    operational_transparency: 9.5
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 35.5
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 6
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 18.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/jenriks-com/jenriks-com-2026-12-08T221707.png
security:
- kind: domain-security
  name: JENRIKS Domain Security
  slug: jenriks-com-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC
- kind: vulnerability-disclosure
  name: JENRIKS Vulnerability Disclosure
  slug: jenriks-com-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: jenriks-com
tags:
- Photography
- Blog
- Media
- Community
website: https://jenriks.com/
---
