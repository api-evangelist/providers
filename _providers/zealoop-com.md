---
access_model:
  confidence: medium
  label: Freemium
  onboarding: unknown
  pricing: freemium
  public: false
  source:
  - plans
  - authentication
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-ready
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: false
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: false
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
    protected_resource_metadata: verified
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 33.2
  scored_at: '2026-12-26'
api_count: 2
apis:
- description: REST API for Zealoop AI customer support agent
  name: Zealoop REST API
  slug: zealoop-rest-api
- baseURL: https://api.zealoop.com
  baseurl_source: declared
  description: Zealoop API as documented publicly. Contract generated from the documentation by API Evangelist (2026-11-29); not the provider's own document.
  name: Zealoop API
  slug: zealoop-com-api
artifact_total: 10
common:
- group: commercial
  href: https://artifacts.apis.io/zealoop-com/plans/zealoop-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/zealoop-com-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/zealoop-com/rules/zealoop-com-rules.yml
  title: ''
  type: Spectral
  url: rules/zealoop-com-rules.yml
- group: design
  href: https://artifacts.apis.io/zealoop-com/json-ld/zealoop-com-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/zealoop-com-context.jsonld
- group: design
  href: https://artifacts.apis.io/zealoop-com/vocabulary/zealoop-com-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/zealoop-com-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/zealoop-com/data-model/zealoop-com-data-model.yml
  title: ''
  type: DataModel
  url: data-model/zealoop-com-data-model.yml
- group: auth
  href: https://artifacts.apis.io/zealoop-com/authentication/zealoop-com-authentication.yml
  title: ''
  type: Authentication
  url: authentication/zealoop-com-authentication.yml
- group: design
  href: https://artifacts.apis.io/zealoop-com/conformance/zealoop-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/zealoop-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/zealoop-com/llms/zealoop-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/zealoop-com-llms.txt
- group: agent
  href: https://artifacts.apis.io/zealoop-com/mcp/zealoop-com-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/zealoop-com-mcp.yml
- group: agent
  href: https://artifacts.apis.io/zealoop-com/well-known/zealoop-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/zealoop-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/zealoop-com/hosts/zealoop-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/zealoop-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/zealoop-com/vendors/zealoop-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/zealoop-com-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.zealoop.com/legal/terms
- group: auth
  title: ''
  type: Security
  url: https://www.zealoop.com/legal/security
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.zealoop.com/legal/privacy
- group: commercial
  title: ''
  type: Pricing
  url: https://www.zealoop.com/pricing
- group: docs
  title: ''
  type: Documentation
  url: https://www.zealoop.com/docs
- group: company
  title: ''
  type: Blog
  url: https://www.zealoop.com/blog
- group: start
  title: ''
  type: GettingStarted
  url: https://www.zealoop.com/docs/quickstart
- group: auth
  href: https://artifacts.apis.io/zealoop-com/security/zealoop-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/zealoop-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://zealoop.com/
created: '2026-11-29'
description: Zealoop provides an AI-powered customer support agent for SaaS teams, offering a script‑based widget that answers from your documentation, looks up customer data, and performs guarded actions. It supports multi‑tenant deployments with free and paid plans, delivering grounded answers with citations and turn‑level traceability.
image: https://www.zealoop.com/opengraph-image
json_schemas:
- name: PostApiAuthLoginRequest
  property_count: 2
  slug: zealoop-com-post-api-auth-login-request
- name: PostApiAuthTokenRequest
  property_count: 1
  slug: zealoop-com-post-api-auth-token-request
jsonld:
- class_count: 2
  name: Zealoop Com Context
  property_count: 3
  slug: zealoop-com-context
layout: provider
mcp_servers:
- description: Remote MCP server at api.zealoop.com.
  name: Zealoop MCP Server
  slug: zealoop-com-mcp-yml
modified: '2026-11-29'
name: Zealoop
nav: Providers
network: true
overview: 'Zealoop is listed with 2 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Artificial Intelligence, Customer Service, Software-as-a-Service, Chatbots, and Automation.


  The Zealoop catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Zealoop''s developer surface includes authentication, pricing, documentation, engineering blog, getting-started guide, and 16 more developer resources.'
plans:
- name: Zealoop Plans Pricing
  plan_count: 4
  slug: zealoop-com-plans-pricing
random_paper: 6
rules:
- authorship: generated
  effective_rule_count: 83
  extends:
  - spectral:oas
  name: Zealoop API Rules
  rule_count: 42
  severity_counts:
    error: 40
    hint: 0
    info: 1
    warn: 1
  slug: zealoop-com-rules
score:
  band: thin
  composite: 34.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.02
      facet: regulatory
      mean: 17.9
      score: 24.7
      weight: 0.15
    base: 33.72
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 34.74
  coverage:
    artifact_dirs: 20
    catalog_earned: 63.8
    catalog_earned_first_party: 12.0
    catalog_gap: 51.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 51.1
    contract_governance: 22.0
    contract_quality: 23.9
    developer_ergonomics: 34.9
    discoverability: 66.7
    operational_transparency: 9.5
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 34.7
  provenance:
    conformance: derived
    contracts:
      callable: 100.0
      derived: 1
      marker_coverage: 100.0
      total: 1
    mcp: derived
  regulatory:
    applies: true
    matched_via: residual_tags
    regime: AI & Biometrics
    regime_id: ai_biometrics
    score: 24.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: Zealoop Authentication
  slug: zealoop-com-authentication
  summary_line: 2 schemes
- kind: domain-security
  name: Zealoop Domain Security
  slug: zealoop-com-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
slug: zealoop-com
tags:
- Artificial Intelligence
- Customer Service
- Software-as-a-Service
- Chatbots
- Automation
website: https://zealoop.com/
---
