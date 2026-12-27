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
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: bearer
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
    mcp_registry_listing: listed
    mcp_server: documented
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: false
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
    usage_api: true
    well_known_catalog: false
  schema_version: '0.2'
  score: 27.3
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 1
  human_in_the_loop: 0
  name: perceptdot Agentic Access
  operation_count: 3
  slug: perceptdot-com-agentic-access
  summary_line: 3 operations · 1 acting
api_count: 1
apis:
- baseURL: https://api.perceptdot.com
  baseurl_source: declared
  description: The Eye API from perceptdot — 1 operation(s) for eye.
  name: perceptdot Eye API
  slug: perceptdot-com-eye-api
- baseURL: https://api.perceptdot.com
  baseurl_source: declared
  description: The Free Key API from perceptdot — 1 operation(s) for free key.
  name: perceptdot Free Key API
  slug: perceptdot-com-free-key-api
- baseURL: https://api.perceptdot.com
  baseurl_source: declared
  description: The Quota API from perceptdot — 1 operation(s) for quota.
  name: perceptdot Quota API
  slug: perceptdot-com-quota-api
artifact_total: 10
common:
- group: other
  href: https://artifacts.apis.io/perceptdot-com/capabilities/perceptdot-com-capability-edges.yml
  title: perceptdot Business Capability Map
  type: CapabilityMap
  url: capabilities/perceptdot-com-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/perceptdot-com/agentic-access/perceptdot-com-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/perceptdot-com-agentic-access.yml
- group: design
  href: https://artifacts.apis.io/perceptdot-com/rules/perceptdot-com-rules.yml
  title: ''
  type: Spectral
  url: rules/perceptdot-com-rules.yml
- group: design
  href: https://artifacts.apis.io/perceptdot-com/json-ld/perceptdot-com-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/perceptdot-com-context.jsonld
- group: design
  href: https://artifacts.apis.io/perceptdot-com/vocabulary/perceptdot-com-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/perceptdot-com-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/perceptdot-com/data-model/perceptdot-com-data-model.yml
  title: ''
  type: DataModel
  url: data-model/perceptdot-com-data-model.yml
- group: design
  href: https://artifacts.apis.io/perceptdot-com/errors/perceptdot-com-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/perceptdot-com-problem-types.yml
- group: design
  href: https://artifacts.apis.io/perceptdot-com/conformance/perceptdot-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/perceptdot-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/perceptdot-com/llms/perceptdot-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/perceptdot-com-llms.txt
- group: agent
  href: https://artifacts.apis.io/perceptdot-com/mcp/perceptdot-com-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/perceptdot-com-mcp.yml
- group: agent
  href: https://artifacts.apis.io/perceptdot-com/well-known/perceptdot-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/perceptdot-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/perceptdot-com/hosts/perceptdot-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/perceptdot-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/perceptdot-com/vendors/perceptdot-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/perceptdot-com-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://perceptdot.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://perceptdot.com/privacy
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/perceptdot
- group: auth
  href: https://artifacts.apis.io/perceptdot-com/authentication/perceptdot-com-authentication.yml
  title: ''
  type: Authentication
  url: authentication/perceptdot-com-authentication.yml
- group: auth
  href: https://artifacts.apis.io/perceptdot-com/security/perceptdot-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/perceptdot-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://perceptdot.com/
created: '2026-11-20'
description: Perceptdot provides an AI-powered visual QA service that automatically captures screenshots of deployed web applications, analyzes them with Gemini 2.5 Flash vision, and returns structured findings with severity levels. It integrates with CI/CD pipelines via GitHub Actions and MCP‑compatible clients, offering a free tier of 100 credits per month and paid plans for higher usage. The service aims to catch layout bugs early, improving developer productivity and end‑user experience.
image: https://perceptdot.com/og-image.png
json_schemas:
- name: Issue
  property_count: 3
  slug: perceptdot-com-issue
jsonld:
- class_count: 2
  name: Perceptdot Com Context
  property_count: 5
  slug: perceptdot-com-context
layout: provider
mcp_servers:
- description: Remote MCP server at mcp.perceptdot.com requiring an API key.
  name: perceptdot MCP Server
  slug: perceptdot-com-mcp-yml
modified: '2026-11-20'
name: perceptdot
nav: Providers
network: true
overview: 'perceptdot publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 3 APIs: Eye API, Free Key API, and Quota API. Tagged areas include Artificial Intelligence, Visual QA, CI/CD, Screenshots, and Automation.


  The perceptdot catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  perceptdot''s developer surface includes authentication and 18 more developer resources.'
random_paper: 6
rules:
- authorship: generated
  effective_rule_count: 80
  extends:
  - spectral:oas
  name: perceptdot API Rules
  rule_count: 39
  severity_counts:
    error: 37
    hint: 0
    info: 1
    warn: 1
  slug: perceptdot-com-rules
score:
  band: thin
  composite: 31.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.34
      facet: regulatory
      mean: 15.1
      score: 17.4
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 31.56
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 31.2
  coverage:
    artifact_dirs: 22
    catalog_earned: 53.2
    catalog_earned_first_party: 0.0
    catalog_gap: 61.9
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 17.0
    contract_governance: 22.0
    contract_quality: 60.3
    developer_ergonomics: 11.6
    discoverability: 75.0
    operational_transparency: 4.8
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 31.2
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 100.0
      total: 3
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 17.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
security:
- kind: authentication
  name: perceptdot Authentication
  slug: perceptdot-com-authentication
  summary_line: apiKey · 1 scheme
- kind: domain-security
  name: perceptdot Domain Security
  slug: perceptdot-com-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: perceptdot-com
tags:
- Artificial Intelligence
- Visual QA
- CI/CD
- Screenshots
- Automation
website: https://perceptdot.com/
---
