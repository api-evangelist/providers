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
    agent_skills: documented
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
    mcp_registry_listing: na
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
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 25.4
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 6
  human_in_the_loop: 0
  name: FrontSail Agentic Access
  operation_count: 13
  slug: frontsail-app-agentic-access
  summary_line: 13 operations · 6 acting
api_count: 1
apis:
- baseURL: https://aspicio-api.frontsail.app
  baseurl_source: declared
  description: The Describe API from FrontSail — 1 operation(s) for describe.
  name: FrontSail Describe API
  slug: frontsail-app-describe-api
- baseURL: https://aspicio-api.frontsail.app
  baseurl_source: declared
  description: The Describe Doc API from FrontSail — 1 operation(s) for describe doc.
  name: FrontSail Describe Doc API
  slug: frontsail-app-describe-doc-api
- baseURL: https://aspicio-api.frontsail.app
  baseurl_source: declared
  description: The Describe Pdf API from FrontSail — 1 operation(s) for describe pdf.
  name: FrontSail Describe Pdf API
  slug: frontsail-app-describe-pdf-api
- baseURL: https://aspicio-api.frontsail.app
  baseurl_source: declared
  description: The Health API from FrontSail — 1 operation(s) for health.
  name: FrontSail Health API
  slug: frontsail-app-health-api
- baseURL: https://aspicio-api.frontsail.app
  baseurl_source: declared
  description: The Render API from FrontSail — 1 operation(s) for render.
  name: FrontSail Render API
  slug: frontsail-app-render-api
- baseURL: https://aspicio-api.frontsail.app
  baseurl_source: declared
  description: The Render Doc API from FrontSail — 1 operation(s) for render doc.
  name: FrontSail Render Doc API
  slug: frontsail-app-render-doc-api
- baseURL: https://aspicio-api.frontsail.app
  baseurl_source: declared
  description: The Render Pdf API from FrontSail — 1 operation(s) for render pdf.
  name: FrontSail Render Pdf API
  slug: frontsail-app-render-pdf-api
artifact_total: 14
common:
- group: agent
  href: https://artifacts.apis.io/frontsail-app/agentic-access/frontsail-app-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/frontsail-app-agentic-access.yml
- group: design
  href: https://artifacts.apis.io/frontsail-app/rules/frontsail-app-rules.yml
  title: ''
  type: Spectral
  url: rules/frontsail-app-rules.yml
- group: design
  href: https://artifacts.apis.io/frontsail-app/json-ld/frontsail-app-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/frontsail-app-context.jsonld
- group: design
  href: https://artifacts.apis.io/frontsail-app/vocabulary/frontsail-app-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/frontsail-app-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/frontsail-app/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/frontsail-app/data-model/frontsail-app-data-model.yml
  title: ''
  type: DataModel
  url: data-model/frontsail-app-data-model.yml
- group: design
  href: https://artifacts.apis.io/frontsail-app/errors/frontsail-app-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/frontsail-app-problem-types.yml
- group: design
  href: https://artifacts.apis.io/frontsail-app/conformance/frontsail-app-conformance.yml
  title: ''
  type: Conformance
  url: conformance/frontsail-app-conformance.yml
- group: agent
  href: https://artifacts.apis.io/frontsail-app/llms/frontsail-app-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/frontsail-app-llms.txt
- group: agent
  href: https://artifacts.apis.io/frontsail-app/mcp/frontsail-app-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/frontsail-app-mcp.yml
- group: other
  href: https://artifacts.apis.io/frontsail-app/hosts/frontsail-app-hosts.yml
  title: ''
  type: Hosts
  url: hosts/frontsail-app-hosts.yml
- group: other
  href: https://artifacts.apis.io/frontsail-app/vendors/frontsail-app-vendors.yml
  title: ''
  type: Vendors
  url: vendors/frontsail-app-vendors.yml
- group: auth
  href: https://artifacts.apis.io/frontsail-app/security/frontsail-app-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/frontsail-app-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://frontsail.app/
created: '2026-11-08'
description: FrontSail Labs Inc. is a Waterloo, Ontario company building FrontSail AI, a virtual operations assistant for service businesses, and FrontSail Sites, a website studio for trades. It also offers free browser apps at frontsail.app, including a QR code generator and DXF viewer. The company focuses on AI-driven automation and web solutions for service industries, providing free tools and paid AI services.
image: https://frontsail.app/og.jpg
json_schemas:
- name: DrawingSummary
  property_count: 12
  slug: frontsail-app-drawing-summary
jsonld:
- class_count: 4
  name: Frontsail App Context
  property_count: 16
  slug: frontsail-app-context
layout: provider
mcp_servers:
- description: Remote MCP server at aspicio-api.frontsail.app.
  name: FrontSail MCP Server
  slug: frontsail-app-mcp-yml
modified: '2026-11-08'
name: FrontSail
nav: Providers
network: true
overview: 'FrontSail publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 7 APIs, including Describe API, Describe Doc API, Describe Pdf API, and 4 more. Tagged areas include Front Sail, Artificial Intelligence, Application, Sites, and Waterloo.


  The FrontSail catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.'
random_paper: 24
rules:
- authorship: generated
  effective_rule_count: 91
  extends:
  - spectral:oas
  name: FrontSail API Rules
  rule_count: 50
  severity_counts:
    error: 43
    hint: 0
    info: 1
    warn: 6
  slug: frontsail-app-rules
score:
  band: emerging
  composite: 23.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.62
      facet: regulatory
      mean: 15.1
      score: 4.3
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 25.38
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 23.05
  coverage:
    artifact_dirs: 19
    catalog_earned: 56.2
    catalog_earned_first_party: 0.0
    catalog_gap: 58.9
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 0.0
    contract_governance: 22.0
    contract_quality: 59.6
    developer_ergonomics: 1.7
    discoverability: 75.0
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 23.1
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 7
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 4.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/frontsail-app/frontsail-app-2026-12-08T210923.png
security:
- kind: domain-security
  name: FrontSail Domain Security
  slug: frontsail-app-domain-security
  summary_line: TLSv1.3 · HSTS
skill_count: 1
skills:
- name: frontsail-app-describe-and-render
  slug: frontsail-app-describe-and-render
  url: https://artifacts.apis.io/frontsail-app/skills/frontsail-app-describe-and-render.md
slug: frontsail-app
tags:
- Front Sail
- Artificial Intelligence
- Application
- Sites
- Waterloo
website: https://frontsail.app/
---
