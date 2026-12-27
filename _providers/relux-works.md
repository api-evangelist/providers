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
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: derived
    event_surface_described: false
    idempotency: false
    markdown_negotiation: true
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
    protected_resource_metadata: verified
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 42.6
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 1
  human_in_the_loop: 0
  name: Relux Works Agentic Access
  operation_count: 2
  slug: relux-works-agentic-access
  summary_line: 2 operations · 1 acting
api_count: 1
apis:
- baseURL: https://api.relux.works
  baseurl_source: declared
  description: The Inquiries API from Relux Works — 1 operation(s) for inquiries.
  name: Relux Works Inquiries API
  slug: relux-works-inquiries-api
- baseURL: https://api.relux.works
  baseurl_source: declared
  description: The Services API from Relux Works — 1 operation(s) for services.
  name: Relux Works Services API
  slug: relux-works-services-api
artifact_total: 11
common:
- group: agent
  href: https://artifacts.apis.io/relux-works/agentic-access/relux-works-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/relux-works-agentic-access.yml
- group: design
  href: https://artifacts.apis.io/relux-works/rules/relux-works-rules.yml
  title: ''
  type: Spectral
  url: rules/relux-works-rules.yml
- group: design
  href: https://artifacts.apis.io/relux-works/json-ld/relux-works-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/relux-works-context.jsonld
- group: design
  href: https://artifacts.apis.io/relux-works/vocabulary/relux-works-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/relux-works-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/relux-works/data-model/relux-works-data-model.yml
  title: ''
  type: DataModel
  url: data-model/relux-works-data-model.yml
- group: design
  href: https://artifacts.apis.io/relux-works/errors/relux-works-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/relux-works-problem-types.yml
- group: design
  href: https://artifacts.apis.io/relux-works/conformance/relux-works-conformance.yml
  title: ''
  type: Conformance
  url: conformance/relux-works-conformance.yml
- group: agent
  href: https://artifacts.apis.io/relux-works/llms/relux-works-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/relux-works-llms.txt
- group: agent
  href: https://artifacts.apis.io/relux-works/mcp/relux-works-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/relux-works-mcp.yml
- group: agent
  href: https://artifacts.apis.io/relux-works/well-known/relux-works-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/relux-works-well-known.yml
- group: other
  href: https://artifacts.apis.io/relux-works/hosts/relux-works-hosts.yml
  title: ''
  type: Hosts
  url: hosts/relux-works-hosts.yml
- group: other
  href: https://artifacts.apis.io/relux-works/vendors/relux-works-vendors.yml
  title: ''
  type: Vendors
  url: vendors/relux-works-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://relux.works/en/terms-of-use/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://relux.works/en/privacy-policy/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/relux-works
- group: company
  title: ''
  type: Blog
  url: https://relux.works/en/blog/
- group: auth
  href: https://artifacts.apis.io/relux-works/authentication/relux-works-authentication.yml
  title: ''
  type: Authentication
  url: authentication/relux-works-authentication.yml
- group: auth
  href: https://artifacts.apis.io/relux-works/security/relux-works-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/relux-works-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://relux.works/
created: '2026-11-22'
description: Relux Works is an AI-native software studio offering fixed-price MVP development for mobile, web, and backend products. They provide vibe‑code rescue, continuous agent development cycles, and client‑owned code, covering Python services, Go microservices, and more, serving worldwide customers with expertise in AI‑assisted development and enterprise software architecture.
image: https://relux.works/og-image.png?v=2
json_schemas:
- name: InquiryInput
  property_count: 11
  slug: relux-works-inquiry-input
- name: InquiryResult
  property_count: 3
  slug: relux-works-inquiry-result
- name: ServicesResponse
  property_count: 6
  slug: relux-works-services-response
jsonld:
- class_count: 4
  name: Relux Works Context
  property_count: 22
  slug: relux-works-context
layout: provider
mcp_servers:
- description: Remote MCP server at api.relux.works.
  name: Relux Works MCP Server
  slug: relux-works-mcp-yml
modified: '2026-11-22'
name: Relux Works
nav: Providers
network: true
overview: 'Relux Works publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 2 APIs: Inquiries API and Services API. Tagged areas include Artificial Intelligence, MVP, Software Development, Vibe-Code Rescue, and Backend Services.


  The Relux Works catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Relux Works'' developer surface includes engineering blog, authentication, and 17 more developer resources.'
random_paper: 11
rules:
- authorship: generated
  effective_rule_count: 92
  extends:
  - spectral:oas
  name: Relux Works API Rules
  rule_count: 51
  severity_counts:
    error: 49
    hint: 0
    info: 1
    warn: 1
  slug: relux-works-rules
score:
  band: thin
  composite: 34.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.39
      facet: regulatory
      mean: 15.1
      score: 17.7
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 35.11
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 34.8
  coverage:
    artifact_dirs: 21
    catalog_earned: 59.8
    catalog_earned_first_party: 0.0
    catalog_gap: 55.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 17.0
    contract_governance: 22.0
    contract_quality: 68.6
    developer_ergonomics: 14.0
    discoverability: 85.0
    operational_transparency: 4.8
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 34.8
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
    score: 17.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
security:
- kind: authentication
  name: Relux Works Authentication
  slug: relux-works-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: Relux Works Domain Security
  slug: relux-works-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
slug: relux-works
tags:
- Artificial Intelligence
- MVP
- Software Development
- Vibe-Code Rescue
- Backend Services
website: https://relux.works/
---
