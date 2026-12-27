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
  band: agent-native
  dimensions:
    agent_card: false
    agent_skills: partial
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: signal
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: na
    dynamic_client_registration: false
    error_semantics: verified
    event_surface_described: false
    idempotency: na
    markdown_negotiation: na
    mcp_registry_listing: listed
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
    protected_resource_metadata: documented
    rate_limit_signal: verified
    ratelimit_headers_declared: full
    reversibility_documented: na
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 50.8
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 0
  human_in_the_loop: 0
  name: Framekeep Agentic Access
  operation_count: 3
  slug: framekeep-com-agentic-access
  summary_line: 3 operations
api_count: 1
apis:
- baseURL: https://framekeep.com
  baseurl_source: declared
  description: Read-only endpoints that require no authentication.
  name: Framekeep Public discovery API
  slug: framekeep-com-public-discovery-api
artifact_total: 11
common:
- group: agent
  href: https://artifacts.apis.io/framekeep-com/agentic-access/framekeep-com-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/framekeep-com-agentic-access.yml
- group: design
  href: https://artifacts.apis.io/framekeep-com/rules/framekeep-com-rules.yml
  title: ''
  type: Spectral
  url: rules/framekeep-com-rules.yml
- group: design
  href: https://artifacts.apis.io/framekeep-com/json-ld/framekeep-com-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/framekeep-com-context.jsonld
- group: design
  href: https://artifacts.apis.io/framekeep-com/vocabulary/framekeep-com-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/framekeep-com-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/framekeep-com/data-model/framekeep-com-data-model.yml
  title: ''
  type: DataModel
  url: data-model/framekeep-com-data-model.yml
- group: auth
  title: ''
  type: Compliance
  url: https://framekeep.com/security
- group: design
  href: https://artifacts.apis.io/framekeep-com/errors/framekeep-com-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/framekeep-com-problem-types.yml
- group: design
  href: https://artifacts.apis.io/framekeep-com/conformance/framekeep-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/framekeep-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/framekeep-com/llms/framekeep-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/framekeep-com-llms.txt
- group: agent
  href: https://artifacts.apis.io/framekeep-com/mcp/framekeep-com-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/framekeep-com-mcp.yml
- group: agent
  href: https://artifacts.apis.io/framekeep-com/well-known/framekeep-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/framekeep-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/framekeep-com/hosts/framekeep-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/framekeep-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/framekeep-com/vendors/framekeep-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/framekeep-com-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://framekeep.com/terms
- group: auth
  title: ''
  type: Security
  url: https://framekeep.com/security
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://framekeep.com/privacy
- group: start
  title: ''
  type: Login
  url: https://framekeep.com/login
- group: docs
  title: ''
  type: Documentation
  url: https://framekeep.com/guides
- group: company
  title: ''
  type: Blog
  url: https://framekeep.com/blog
- group: docs
  title: ''
  type: APIReference
  url: https://framekeep.com/developers
- group: auth
  href: https://artifacts.apis.io/framekeep-com/authentication/framekeep-com-authentication.yml
  title: ''
  type: Authentication
  url: authentication/framekeep-com-authentication.yml
- group: auth
  href: https://artifacts.apis.io/framekeep-com/security/framekeep-com-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/framekeep-com-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/framekeep-com/security/framekeep-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/framekeep-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://framekeep.com/
- group: agent
  title: Agent Skills Index
  type: AgentSkills
  url: https://framekeep.com/.well-known/agent-skills/index.json
created: '2026-11-08'
description: Framekeep provides free private galleries for boudoir photographers, allowing them to share client photos securely without requiring accounts. Studios can brand galleries with logos, colors, and themes, while clients receive password‑protected links that expire after 14 days. The service includes features like favorites, protected proofs, and high‑resolution downloads, aiming to simplify private photo delivery for intimate portrait work.
image: https://framekeep.com/api/public-image?src=%2Fbrand%2Fboudoir%2Fsession-details.webp&w=1200&h=630&fit=cover&q=82&format=jpeg&v=20260724
json_schemas:
- name: ApiIndex
  property_count: 6
  slug: framekeep-com-api-index
- name: HealthResponse
  property_count: 3
  slug: framekeep-com-health-response
- name: ProductResponse
  property_count: 4
  slug: framekeep-com-product-response
jsonld:
- class_count: 4
  name: Framekeep Com Context
  property_count: 17
  slug: framekeep-com-context
layout: provider
mcp_servers:
- description: Remote MCP server at framekeep.com.
  name: Framekeep MCP Server
  slug: framekeep-com-mcp-yml
modified: '2026-11-08'
name: Framekeep
nav: Providers
network: true
overview: 'Framekeep publishes 1 API contract indexed on the [APIs.io](https://apis.io/) network: Public discovery API. Tagged areas include Photography, Private Galleries, Boudoir, and Branding.


  The Framekeep catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Framekeep''s developer surface includes documentation, engineering blog, API reference, authentication, and 21 more developer resources.'
random_paper: 28
rules:
- authorship: generated
  effective_rule_count: 98
  extends:
  - spectral:oas
  name: Framekeep API Rules
  rule_count: 57
  severity_counts:
    error: 55
    hint: 0
    info: 1
    warn: 1
  slug: framekeep-com-rules
score:
  band: developing
  composite: 46.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.24
      facet: regulatory
      mean: 15.1
      score: 30.0
      weight: 0.15
    base: 44.08
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 46.31
  coverage:
    artifact_dirs: 20
    catalog_earned: 54.8
    catalog_earned_first_party: 0.0
    catalog_gap: 60.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 40.4
    contract_governance: 22.0
    contract_quality: 68.6
    developer_ergonomics: 36.5
    discoverability: 76.7
    operational_transparency: 9.5
  previous_composite: 46.3
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 1
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 30.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: this provider''s published contracts declare no write operations, and a read-only API cannot create-or-update. Excluded from the denominator, not zeroed.'
    reason: read_only
security:
- kind: authentication
  name: Framekeep Authentication
  slug: framekeep-com-authentication
  summary_line: apiKey · 1 scheme
- kind: domain-security
  name: Framekeep Domain Security
  slug: framekeep-com-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC
- kind: trust-center
  name: Framekeep Trust Center
  slug: framekeep-com-trust-center
  summary_line: trust center published
slug: framekeep-com
tags:
- Photography
- Private Galleries
- Boudoir
- Branding
website: https://framekeep.com/
---
