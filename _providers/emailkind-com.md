---
access_model:
  confidence: medium
  gated: none
  gated_source:
  - onboarding
  label: Freemium · Self-serve signup
  onboarding: self-serve
  pricing: freemium
  public: false
  source:
  - plans
  - authentication
  - security
  trial: false
  try_now: true
agent_readiness:
  band: agent-ready
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: bearer
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: documented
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
  score: 35.6
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 3
  human_in_the_loop: 0
  name: EmailKind Agentic Access
  operation_count: 4
  slug: emailkind-com-agentic-access
  summary_line: 4 operations · 3 acting
api_count: 1
apis:
- baseURL: https://emailkind.com/v1
  baseurl_source: declared
  description: The Classify API from EmailKind — 2 operation(s) for classify.
  name: EmailKind Classify API
  slug: emailkind-com-classify-api
- baseURL: https://emailkind.com/v1
  baseurl_source: declared
  description: The Signup API from EmailKind — 2 operation(s) for signup.
  name: EmailKind Signup API
  slug: emailkind-com-signup-api
artifact_total: 16
common:
- group: other
  href: https://artifacts.apis.io/emailkind-com/capabilities/emailkind-com-capability-edges.yml
  title: EmailKind Business Capability Map
  type: CapabilityMap
  url: capabilities/emailkind-com-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/emailkind-com/agentic-access/emailkind-com-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/emailkind-com-agentic-access.yml
- group: commercial
  href: https://artifacts.apis.io/emailkind-com/plans/emailkind-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/emailkind-com-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/emailkind-com/rules/emailkind-com-rules.yml
  title: ''
  type: Spectral
  url: rules/emailkind-com-rules.yml
- group: design
  href: https://artifacts.apis.io/emailkind-com/json-ld/emailkind-com-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/emailkind-com-context.jsonld
- group: design
  href: https://artifacts.apis.io/emailkind-com/vocabulary/emailkind-com-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/emailkind-com-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/emailkind-com/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/emailkind-com/data-model/emailkind-com-data-model.yml
  title: ''
  type: DataModel
  url: data-model/emailkind-com-data-model.yml
- group: auth
  href: https://artifacts.apis.io/emailkind-com/authentication/emailkind-com-authentication.yml
  title: ''
  type: Authentication
  url: authentication/emailkind-com-authentication.yml
- group: design
  href: https://artifacts.apis.io/emailkind-com/errors/emailkind-com-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/emailkind-com-problem-types.yml
- group: design
  href: https://artifacts.apis.io/emailkind-com/conformance/emailkind-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/emailkind-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/emailkind-com/llms/emailkind-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/emailkind-com-llms.txt
- group: agent
  href: https://artifacts.apis.io/emailkind-com/mcp/emailkind-com-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/emailkind-com-mcp.yml
- group: other
  href: https://artifacts.apis.io/emailkind-com/hosts/emailkind-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/emailkind-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/emailkind-com/vendors/emailkind-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/emailkind-com-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://emailkind.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://emailkind.com/privacy
- group: commercial
  title: ''
  type: Pricing
  url: https://emailkind.com/pricing
- group: start
  title: ''
  type: Login
  url: https://emailkind.com/login
- group: start
  title: ''
  type: GettingStarted
  url: https://emailkind.com/docs/getting-started
- group: auth
  href: https://artifacts.apis.io/emailkind-com/security/emailkind-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/emailkind-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://emailkind.com/
- group: docs
  title: ''
  type: Documentation
  url: https://emailkind.com/docs
- group: docs
  title: ''
  type: APIReference
  url: https://emailkind.com/openapi.json
- group: agent
  title: ''
  type: llms.txt
  url: https://emailkind.com/llms.txt
created: '2026-11-06'
description: EmailKind provides a single API endpoint that identifies the exact email service provider behind any email address, covering Google Workspace, Microsoft 365, Zoho and over 150 other providers. It also distinguishes business versus personal accounts, detects disposable addresses, and enriches the data with company information, all in one call.
image: https://emailkind.com/static/img/og-image.png
json_schemas:
- name: BatchRequest
  property_count: 3
  slug: emailkind-com-batch-request
- name: SignupConfirmRequest
  property_count: 2
  slug: emailkind-com-signup-confirm-request
- name: SignupConfirmResponse
  property_count: 8
  slug: emailkind-com-signup-confirm-response
- name: SignupRequest
  property_count: 2
  slug: emailkind-com-signup-request
- name: SignupResponse
  property_count: 6
  slug: emailkind-com-signup-response
- name: SuccessResponse
  property_count: 11
  slug: emailkind-com-success-response
jsonld:
- class_count: 12
  name: Emailkind Com Context
  property_count: 39
  slug: emailkind-com-context
layout: provider
mcp_servers:
- description: Remote MCP server at emailkind.com requiring an API key.
  name: EmailKind MCP Server
  slug: emailkind-com-mcp-yml
modified: '2026-11-06'
name: EmailKind
nav: Providers
network: true
overview: 'EmailKind publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 2 APIs: Classify API and Signup API. Tagged areas include Email, Email Verification, Data Enrichment, and Software-as-a-Service.


  The EmailKind catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  EmailKind''s developer surface includes authentication, pricing, getting-started guide, documentation, API reference, and 20 more developer resources.'
plans:
- name: EmailKind Plans Pricing
  plan_count: 5
  slug: emailkind-com-plans-pricing
random_paper: 26
rules:
- authorship: generated
  effective_rule_count: 92
  extends:
  - spectral:oas
  name: EmailKind API Rules
  rule_count: 51
  severity_counts:
    error: 49
    hint: 0
    info: 1
    warn: 1
  slug: emailkind-com-rules
score:
  band: developing
  composite: 50.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.87
      facet: regulatory
      mean: 15.1
      score: 20.9
      weight: 0.15
    - against: peer mean
      contribution: 0.4
      facet: upsert
      mean: 7.06
      score: 11.1
      weight: 0.1
    base: 48.79
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 50.06
  coverage:
    artifact_dirs: 21
    catalog_earned: 69.8
    catalog_earned_first_party: 12.0
    catalog_gap: 45.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 61.7
    contract_governance: 22.0
    contract_quality: 75.5
    developer_ergonomics: 41.3
    discoverability: 66.7
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 50.1
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 2
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 20.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 11.1
security:
- kind: authentication
  name: EmailKind Authentication
  slug: emailkind-com-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: EmailKind Domain Security
  slug: emailkind-com-domain-security
  summary_line: TLSv1.3 · DNSSEC · DMARC
skill_count: 1
skills:
- name: emailkind-com-signup-flow
  slug: emailkind-com-signup-flow
  url: https://artifacts.apis.io/emailkind-com/skills/emailkind-com-signup-flow.md
slug: emailkind-com
tags:
- Email
- Email Verification
- Data Enrichment
- Software-as-a-Service
website: https://emailkind.com/
---
