---
access_model:
  confidence: high
  label: Paid
  onboarding: unknown
  pricing: paid
  public: false
  source:
  - plans
  - authentication
  - scopes
  - rate-limits
  - security
  - sandbox
  trial: false
  try_now: false
agent_readiness:
  band: agent-ready
  band_gated_from: agent-native
  dimensions:
    agent_card: conformant
    agent_skills: verified
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: signal
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: verified
    event_surface_described: verified
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: documented
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: full
    protected_resource_metadata: verified
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: verified
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 69.1
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 95
  human_in_the_loop: 0
  name: 1lookup.dev Agentic Access
  operation_count: 96
  slug: 1lookup-agentic-access
  summary_line: 96 operations · 95 acting
api_count: 1
apis:
- baseURL: https://api.1lookup.dev/v1
  baseurl_source: declared
  description: 'REST API where every lookup product (phone validation, email validation, IP intelligence, company firmographics, registry, web, SEO, social and media data) is a POST to /v1/{product-slug} with a JSON '
  name: 1lookup.dev API
  slug: 1lookup-api
- description: Remote streamable-HTTP MCP server that gives AI assistants tools to validate phones, verify emails, look up IPs, run any catalog product by slug, search products, submit and poll bulk jobs and read th
  name: 1lookup.dev MCP Server
  slug: 1lookup-mcp
artifact_total: 29
asyncapis:
- description: ''
  name: 1Lookup Webhooks
  slug: 1lookup-webhooks
common:
- group: other
  href: https://artifacts.apis.io/1lookup/capabilities/1lookup-capability-edges.yml
  title: 1lookup.dev Business Capability Map
  type: CapabilityMap
  url: capabilities/1lookup-capability-edges.yml
- group: company
  title: ''
  type: Website
  url: https://1lookup.dev
- group: auth
  href: https://artifacts.apis.io/1lookup/well-known/1lookup-api-1lookup-dev-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/1lookup-api-1lookup-dev-security.txt
- group: auth
  href: https://artifacts.apis.io/1lookup/well-known/1lookup-1lookup-dev-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/1lookup-1lookup-dev-security.txt
- group: agent
  href: https://artifacts.apis.io/1lookup/agentic-access/1lookup-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/1lookup-agentic-access.yml
- group: operate
  href: https://artifacts.apis.io/1lookup/rate-limits/1lookup-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/1lookup-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/1lookup/plans/1lookup-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/1lookup-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/1lookup/rules/1lookup-rules.yml
  title: ''
  type: Spectral
  url: rules/1lookup-rules.yml
- group: design
  href: https://artifacts.apis.io/1lookup/json-ld/1lookup-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/1lookup-context.jsonld
- group: design
  href: https://artifacts.apis.io/1lookup/vocabulary/1lookup-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/1lookup-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/1lookup/asyncapi/1lookup-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/1lookup-webhooks.yml
- group: design
  href: https://artifacts.apis.io/1lookup/data-model/1lookup-data-model.yml
  title: ''
  type: DataModel
  url: data-model/1lookup-data-model.yml
- group: design
  href: https://artifacts.apis.io/1lookup/conventions/1lookup-conventions.yml
  title: ''
  type: Conventions
  url: conventions/1lookup-conventions.yml
- group: start
  href: https://artifacts.apis.io/1lookup/sandbox/1lookup-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/1lookup-sandbox.yml
- group: design
  href: https://artifacts.apis.io/1lookup/errors/1lookup-error-codes.yml
  title: ''
  type: ErrorCatalog
  url: errors/1lookup-error-codes.yml
- group: design
  href: https://artifacts.apis.io/1lookup/errors/1lookup-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/1lookup-problem-types.yml
- group: design
  href: https://artifacts.apis.io/1lookup/conformance/1lookup-conformance.yml
  title: ''
  type: Conformance
  url: conformance/1lookup-conformance.yml
- group: agent
  href: https://artifacts.apis.io/1lookup/llms/1lookup-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/1lookup-llms.txt
- group: other
  href: https://artifacts.apis.io/1lookup/a2a/1lookup-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/1lookup-a2a.yml
- group: build
  href: https://artifacts.apis.io/1lookup/mcp/1lookup-tool-crosswalk.yml
  title: ''
  type: ToolCrosswalk
  url: mcp/1lookup-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/1lookup/mcp/1lookup-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/1lookup-mcp.yml
- group: auth
  href: https://artifacts.apis.io/1lookup/well-known/1lookup-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/1lookup-security.txt
- group: auth
  href: https://artifacts.apis.io/1lookup/well-known/1lookup-mcp-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/1lookup-mcp-security.txt
- group: auth
  href: https://artifacts.apis.io/1lookup/well-known/1lookup-api-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/1lookup-api-security.txt
- group: agent
  href: https://artifacts.apis.io/1lookup/well-known/1lookup-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/1lookup-well-known.yml
- group: build
  href: https://artifacts.apis.io/1lookup/integrations/1lookup-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/1lookup-integration-edges.yml
- group: auth
  href: https://artifacts.apis.io/1lookup/security/1lookup-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/1lookup-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/1lookup/security/1lookup-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/1lookup-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/1lookup/authentication/1lookup-authentication.yml
  title: ''
  type: Authentication
  url: authentication/1lookup-authentication.yml
- group: docs
  title: ''
  type: Documentation
  url: https://1lookup.dev/docs
- group: docs
  title: ''
  type: APIReference
  url: https://1lookup.dev/docs/api
- group: commercial
  title: ''
  type: Pricing
  url: https://1lookup.dev/pricing
- group: start
  title: ''
  type: SignUp
  url: https://1lookup.dev/signup
- group: start
  title: ''
  type: Login
  url: https://1lookup.dev/login
- group: operate
  title: ''
  type: Support
  url: https://1lookup.dev/contact
- group: company
  title: ''
  type: Blog
  url: https://1lookup.dev/blog
- group: operate
  title: ''
  type: FAQ
  url: https://1lookup.dev/faq
- group: build
  title: ''
  type: Integrations
  url: https://1lookup.dev/integrations
- group: commercial
  title: ''
  type: TermsOfService
  url: https://1lookup.dev/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://1lookup.dev/privacy
- group: auth
  title: ''
  type: Security
  url: https://1lookup.dev/security
- group: company
  title: ''
  type: About
  url: https://1lookup.dev/about
- group: agent
  title: Agent Skills Index
  type: AgentSkills
  url: https://1lookup.dev/.well-known/agent-skills/index.json
created: '2026-08-08'
description: '1lookup.dev is a data lookup API for developers, operations teams and AI agents, operated by VOLODS LTD (England and Wales). Phone, email, IP, company and B2B, public registry, website and SEO, social and media lookups share one API key, one credit balance and one JSON response envelope: every product is a POST to https://api.1lookup.dev/v1/{product-slug}, with phone validation, email validation and company firmographics among them. Test keys return sample responses without spending credits, bulk CSV jobs and webhooks cover large lists, and a remote MCP server at https://mcp.1lookup.dev/mcp exposes the catalog to AI assistants via OAuth or an API key.'
finops:
- has_sources: true
  method: derived
  name: 1lookup.dev Finops
  primary_unit: lookup credits
  service_category: ''
  slug: 1lookup-finops
  template: false
image: https://1lookup.dev/og?title=1lookup.dev%3A+one+API+for+phone%2C+email%2C+IP+and+company+lookups
json_schemas:
- name: Account
  property_count: 6
  slug: 1lookup-account
- name: EmailResult
  property_count: 6
  slug: 1lookup-email-result
- name: Envelope
  property_count: 3
  slug: 1lookup-envelope
- name: HlrResult
  property_count: 6
  slug: 1lookup-hlr-result
- name: IpResult
  property_count: 6
  slug: 1lookup-ip-result
- name: PhoneResult
  property_count: 6
  slug: 1lookup-phone-result
- name: PhoneSpamResult
  property_count: 6
  slug: 1lookup-phone-spam-result
jsonld:
- class_count: 3
  name: 1Lookup Context
  property_count: 11
  slug: 1lookup-context
layout: provider
mcp_servers:
- description: Remote MCP server at mcp.1lookup.dev over streamable HTTP requiring OAuth; 8 tools listed.
  name: 1lookup.dev MCP Server
  slug: 1lookup-dev-mcp-server
modified: '2026-12-06'
name: 1lookup.dev
nav: Providers
network: true
overview: '1lookup.dev publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 2 APIs. Tagged areas include Phone Validation, Email Verification, IP Intelligence, Data Enrichment, and Company Data.


  The 1lookup.dev catalog on APIs.io includes 1 event-driven AsyncAPI specification, 1 JSON-LD context, and 1 Spectral governance ruleset.


  1lookup.dev''s developer surface includes sandbox, authentication, documentation, API reference, pricing, signup flow, support, and 36 more developer resources.'
plans:
- name: 1lookup.dev Plans Pricing
  plan_count: 5
  slug: 1lookup-plans-pricing
- name: 1lookup.dev Price Estimates
  plan_count: 0
  slug: 1lookup-price-estimates
random_paper: 35
rate_limits:
- limit_count: 2
  name: 1lookup.dev Rate Limits
  slug: 1lookup-rate-limits
rules:
- authorship: generated
  effective_rule_count: 102
  extends:
  - spectral:oas
  name: 1lookup.dev API Rules
  rule_count: 61
  severity_counts:
    error: 59
    hint: 0
    info: 1
    warn: 1
  slug: 1lookup-rules
scopes:
- name: 1lookup.dev Scopes
  scope_count: 1
  slug: 1lookup-scopes
  summary_line: 1 scope · authorizationCode
score:
  band: strong
  composite: 59.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 3.77
      facet: regulatory
      mean: 15.1
      score: 40.2
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 56.12
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 59.18
  coverage:
    artifact_dirs: 47
    catalog_earned: 79.2
    catalog_earned_first_party: 20.0
    catalog_gap: 35.9
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 68.1
    contract_governance: 22.0
    contract_quality: 72.0
    developer_ergonomics: 43.6
    discoverability: 85.0
    operational_transparency: 35.7
  previous_composite: 59.2
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 1
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 40.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/1lookup/1lookup-2026-08-17T080542.png
security:
- kind: authentication
  name: 1lookup.dev Authentication
  slug: 1lookup-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: 1lookup.dev Domain Security
  slug: 1lookup-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: 1lookup.dev Vulnerability Disclosure
  slug: 1lookup-vulnerability-disclosure
  summary_line: security.txt · contact published
- kind: trust-center
  name: 1lookup.dev Trust Center
  slug: 1lookup-trust-center
  summary_line: PCI DSS, GDPR
skill_count: 6
skills:
- name: 1lookup-api
  slug: 1lookup-api
  url: https://artifacts.apis.io/1lookup/skills/1lookup-api.md
- name: clean-a-whole-contact-list-with-a-bulk-job
  slug: 1lookup-bulk-list-hygiene
  url: https://artifacts.apis.io/1lookup/skills/1lookup-bulk-list-hygiene.md
- name: enrich-a-company-domain-into-firmographics-and-reachable-contact
  slug: 1lookup-enrich-company-and-contact
  url: https://artifacts.apis.io/1lookup/skills/1lookup-enrich-company-and-contact.md
- name: 1lookup-mcp
  slug: 1lookup-mcp
  url: https://artifacts.apis.io/1lookup/skills/1lookup-mcp.md
- name: run-a-bulk-validation-job-safely-with-idempotent-retries-and-a-s
  slug: 1lookup-run-a-safe-bulk-job
  url: https://artifacts.apis.io/1lookup/skills/1lookup-run-a-safe-bulk-job.md
- name: validate-a-contact-before-you-dial-text-or-email-it
  slug: 1lookup-validate-contact-before-outreach
  url: https://artifacts.apis.io/1lookup/skills/1lookup-validate-contact-before-outreach.md
slug: 1lookup
tags:
- Phone Validation
- Email Verification
- IP Intelligence
- Data Enrichment
- Company Data
- Fraud and Risk
- Public Registries
- MCP / agent-native
- REST API
website: https://1lookup.dev
---
