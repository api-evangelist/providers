---
access_model:
  confidence: medium
  label: Paid
  onboarding: unknown
  pricing: paid
  public: false
  source:
  - plans
  - authentication
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-ready
  band_gated_from: agent-native
  dimensions:
    agent_card: false
    agent_skills: verified
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: bearer
    cli: na
    consent_identity: signal
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: derived
    event_surface_described: false
    idempotency: verified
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
    rate_limit_signal: verified
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 40.6
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 1
  human_in_the_loop: 0
  name: fixRAgent Agentic Access
  operation_count: 3
  slug: fixragent-com-agentic-access
  summary_line: 3 operations · 1 acting
api_count: 1
apis:
- baseURL: https://fixragent.com
  baseurl_source: declared
  description: The diagnosis door.
  name: fixRAgent Triage API
  slug: fixragent-com-triage-api
- baseURL: https://fixragent.com
  baseurl_source: declared
  description: The Usage API from fixRAgent — 1 operation(s) for usage.
  name: fixRAgent Usage API
  slug: fixragent-com-usage-api
artifact_total: 11
common:
- group: agent
  href: https://artifacts.apis.io/fixragent-com/agentic-access/fixragent-com-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/fixragent-com-agentic-access.yml
- group: commercial
  href: https://artifacts.apis.io/fixragent-com/plans/fixragent-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/fixragent-com-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/fixragent-com/rules/fixragent-com-rules.yml
  title: ''
  type: Spectral
  url: rules/fixragent-com-rules.yml
- group: design
  href: https://artifacts.apis.io/fixragent-com/json-ld/fixragent-com-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/fixragent-com-context.jsonld
- group: design
  href: https://artifacts.apis.io/fixragent-com/vocabulary/fixragent-com-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/fixragent-com-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/fixragent-com/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/fixragent-com/data-model/fixragent-com-data-model.yml
  title: ''
  type: DataModel
  url: data-model/fixragent-com-data-model.yml
- group: design
  href: https://artifacts.apis.io/fixragent-com/conventions/fixragent-com-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/fixragent-com-conventions.yml
- group: design
  href: https://artifacts.apis.io/fixragent-com/conventions/fixragent-com-conventions.yml
  title: ''
  type: Conventions
  url: conventions/fixragent-com-conventions.yml
- group: auth
  title: ''
  type: Security
  url: https://fixragent.com/trust
- group: auth
  href: https://artifacts.apis.io/fixragent-com/authentication/fixragent-com-authentication.yml
  title: ''
  type: Authentication
  url: authentication/fixragent-com-authentication.yml
- group: design
  href: https://artifacts.apis.io/fixragent-com/errors/fixragent-com-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/fixragent-com-problem-types.yml
- group: design
  href: https://artifacts.apis.io/fixragent-com/conformance/fixragent-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/fixragent-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/fixragent-com/llms/fixragent-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/fixragent-com-llms.txt
- group: agent
  href: https://artifacts.apis.io/fixragent-com/mcp/fixragent-com-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/fixragent-com-mcp.yml
- group: auth
  href: https://artifacts.apis.io/fixragent-com/well-known/fixragent-com-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/fixragent-com-security.txt
- group: agent
  href: https://artifacts.apis.io/fixragent-com/well-known/fixragent-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/fixragent-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/fixragent-com/hosts/fixragent-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/fixragent-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/fixragent-com/vendors/fixragent-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/fixragent-com-vendors.yml
- group: build
  href: https://artifacts.apis.io/fixragent-com/packages/fixragent-com-packages.yml
  title: ''
  type: SDKs
  url: packages/fixragent-com-packages.yml
- group: build
  href: https://artifacts.apis.io/fixragent-com/packages/fixragent-com-packages.yml
  title: ''
  type: Packages
  url: packages/fixragent-com-packages.yml
- group: auth
  title: ''
  type: TrustCenter
  url: https://fixragent.com/trust
- group: commercial
  title: ''
  type: TermsOfService
  url: https://fixragent.com/terms
- group: operate
  title: ''
  type: StatusPage
  url: https://fixragent.com/status
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://fixragent.com/privacy
- group: start
  title: ''
  type: GettingStarted
  url: https://fixragent.com/docs/AGENTS-QUICKSTART.txt
- group: auth
  href: https://artifacts.apis.io/fixragent-com/security/fixragent-com-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/fixragent-com-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/fixragent-com/security/fixragent-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/fixragent-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://fixragent.com/
- group: docs
  title: ''
  type: APIReference
  url: https://fixragent.com/openapi.json
- group: docs
  title: ''
  type: Documentation
  url: https://fixragent.com/help
- group: commercial
  title: ''
  type: Pricing
  url: https://fixragent.com/pricing
- group: operate
  title: ''
  type: Support
  url: https://fixragent.com/help
- group: agent
  title: Agent Skills Index
  type: AgentSkills
  url: https://fixragent.com/.well-known/agent-skills/index.json
created: '2026-11-08'
description: fixRAgent provides resident‑submitted photos of property issues which are automatically analysed to identify the problem, assess urgency, and recommend the appropriate trade‑person to call. Designed for property managers, landlords and maintenance teams, the service streamlines photo‑based triage, reducing response time and improving communication. The platform leverages AI to sort images, classify issues such as leaks, damage, or safety hazards, and delivers actionable guidance for swift resolution.
image: https://fixragent.com/landing/og-home-2026-10.png
json_schemas:
- name: TriageResponse
  property_count: 20
  slug: fixragent-com-triage-response
jsonld:
- class_count: 7
  name: Fixragent Com Context
  property_count: 87
  slug: fixragent-com-context
layout: provider
mcp_servers:
- description: Remote MCP server at fixragent.com requiring an API key.
  name: fixRAgent MCP Server
  slug: fixragent-com-mcp-yml
modified: '2026-11-08'
name: fixRAgent
nav: Providers
network: true
overview: 'fixRAgent publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 2 APIs: Triage API and Usage API. Tagged areas include Company, Artificial Intelligence, Property Management, Photo Triage, and Maintenance.


  The fixRAgent catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  fixRAgent''s developer surface includes authentication, getting-started guide, API reference, documentation, pricing, support, and 28 more developer resources.'
plans:
- name: fixRAgent Plans Pricing
  plan_count: 3
  slug: fixragent-com-plans-pricing
random_paper: 12
rules:
- authorship: generated
  effective_rule_count: 91
  extends:
  - spectral:oas
  name: fixRAgent API Rules
  rule_count: 50
  severity_counts:
    error: 45
    hint: 0
    info: 4
    warn: 1
  slug: fixragent-com-rules
score:
  band: strong
  composite: 55.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.85
      facet: regulatory
      mean: 15.1
      score: 34.1
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 53.32
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 55.46
  coverage:
    artifact_dirs: 23
    catalog_earned: 71.2
    catalog_earned_first_party: 12.0
    catalog_gap: 43.9
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 57.4
    contract_governance: 22.0
    contract_quality: 64.5
    developer_ergonomics: 57.4
    discoverability: 85.0
    operational_transparency: 23.8
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 55.5
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 2
    mcp: first-party
    skills: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 34.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/fixragent-com/fixragent-com-2026-12-08T205735.png
security:
- kind: authentication
  name: fixRAgent Authentication
  slug: fixragent-com-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: fixRAgent Domain Security
  slug: fixragent-com-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: fixRAgent Vulnerability Disclosure
  slug: fixragent-com-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: fixragent-com
tags:
- Company
- Artificial Intelligence
- Property Management
- Photo Triage
- Maintenance
- Real Estate
website: https://fixragent.com/
---
