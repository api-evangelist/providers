---
access_model:
  confidence: high
  label: Freemium platform · API gated behind a Public API license
  onboarding: unknown
  pricing: freemium
  public: false
  source:
  - plans
  - authentication
  - https://seamless.ai/pricing
  - https://docs.seamless.ai/api-http-status-codes
  trial: true
  try_now: false
agent_readiness:
  band: agent-ready
  band_gated_from: agent-native
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: documented
    event_surface_described: verified
    idempotency: false
    markdown_negotiation: true
    mcp_registry_listing: na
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
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 52.3
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 4
  human_in_the_loop: 0
  name: Seamless.AI Agentic Access
  operation_count: 10
  slug: seamless-ai-agentic-access
  summary_line: 10 operations · 4 acting
api_count: 2
apis:
- baseURL: https://api.seamless.ai/api/client/v1
  baseurl_source: declared
  description: The Seamless.AI Public API v1 — nine operations covering contact and company search, asynchronous enrichment (research), result polling, org-data retrieval and the OAuth token exchange. Search and org
  name: Seamless.AI Public API
  slug: seamless-ai-public-api
- baseURL: https://mcp.seamless.ai
  baseurl_source: contract
  description: The Mcp API from Seamless.AI — 1 operation(s) for mcp.
  name: Seamless.AI MCP API
  phrasing_intents:
  - id: mcp_transport
    intent: Send a JSON-RPC message to the MCP server
    question: How do I connect my AI assistant to the Seamless.AI MCP server?
  phrasing_ops: 1
  slug: seamless-ai-mcp-api
- baseURL: https://api.seamless.ai/api/client/v1
  baseurl_source: declared
  description: The OAuth API from Seamless.AI — 1 operation(s) for oauth.
  name: Seamless.AI O Auth API
  phrasing_intents:
  - id: getAccessToken
    intent: Exchange credentials for an OAuth access token
    question: How do I turn an authorization code into an access token?
  phrasing_ops: 1
  slug: seamless-ai-oauth-api
artifact_total: 32
asyncapis:
- description: ''
  name: Seamless Ai Webhooks
  slug: seamless-ai-webhooks
common:
- group: other
  href: https://artifacts.apis.io/seamless-ai/capabilities/seamless-ai-capability-edges.yml
  title: Seamless.AI Business Capability Map
  type: CapabilityMap
  url: capabilities/seamless-ai-capability-edges.yml
- group: commercial
  href: https://artifacts.apis.io/seamless-ai/finops/seamless-ai-finops.yml
  title: ''
  type: FinOps
  url: finops/seamless-ai-finops.yml
- group: agent
  href: https://artifacts.apis.io/seamless-ai/mcp/seamless-ai-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/seamless-ai-mcp.yml
- group: company
  title: Website
  type: Website
  url: https://seamless.ai
- group: start
  title: Developer Portal
  type: DeveloperPortal
  url: https://docs.seamless.ai/
- group: docs
  title: API Documentation
  type: Documentation
  url: https://docs.seamless.ai/
- group: docs
  title: API Reference
  type: APIReference
  url: https://docs.seamless.ai/searchcontacts
- group: start
  title: Getting Started
  type: GettingStarted
  url: https://docs.seamless.ai/authenticate-and-make-your-first-request
- group: other
  title: API Overview
  type: Overview
  url: https://seamless.ai/products/api
- group: operate
  title: Support
  type: Support
  url: https://seamless.ai/customers/education
- group: company
  title: Blog
  type: Blog
  url: https://seamless.ai/customers/blog
- group: commercial
  title: Pricing
  type: Pricing
  url: https://seamless.ai/pricing
- group: start
  title: Sign Up
  type: SignUp
  url: https://login.seamless.ai/register
- group: start
  title: Login
  type: Login
  url: https://login.seamless.ai/login
- group: commercial
  title: Terms of Use
  type: TermsOfService
  url: https://seamless.ai/policies/terms-of-use
- group: commercial
  title: Privacy Policy
  type: PrivacyPolicy
  url: https://seamless.ai/policies/privacy-policy
- group: build
  title: GitHub Organization
  type: GitHubOrganization
  url: https://github.com/SeamlessAI
- group: other
  title: API Terms Glossary
  type: Glossary
  url: https://seamless.ai/customers/education/articles/api-terms-glossary
- group: other
  title: API Launch Announcement
  type: Announcement
  url: https://seamless.ai/news/releases/api
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/seamlessai
- group: other
  href: https://artifacts.apis.io/seamless-ai/a2a/seamless-ai-a2a.yml
  title: A2A Agent Card
  type: AgentCard
  url: a2a/seamless-ai-a2a.yml
- group: agent
  href: https://artifacts.apis.io/seamless-ai/skills/_index.yml
  title: Agent Skills
  type: AgentSkill
  url: skills/_index.yml
- group: agent
  href: https://artifacts.apis.io/seamless-ai/llms/seamless-ai-llms.txt
  title: llms.txt
  type: LLMsTxt
  url: llms/seamless-ai-llms.txt
- group: agent
  title: ''
  type: LlmsText
  url: https://docs.seamless.ai/llms.txt
- group: agent
  href: https://artifacts.apis.io/seamless-ai/agentic-access/seamless-ai-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/seamless-ai-agentic-access.yml
- group: agent
  href: https://artifacts.apis.io/seamless-ai/well-known/seamless-ai-well-known.yml
  title: Well-Known Discovery
  type: WellKnown
  url: well-known/seamless-ai-well-known.yml
- group: auth
  href: https://artifacts.apis.io/seamless-ai/authentication/seamless-ai-authentication.yml
  title: ''
  type: Authentication
  url: authentication/seamless-ai-authentication.yml
- group: auth
  href: https://artifacts.apis.io/seamless-ai/scopes/seamless-ai-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/seamless-ai-scopes.yml
- group: design
  href: https://artifacts.apis.io/seamless-ai/conventions/seamless-ai-conventions.yml
  title: ''
  type: Conventions
  url: conventions/seamless-ai-conventions.yml
- group: design
  href: https://artifacts.apis.io/seamless-ai/errors/seamless-ai-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/seamless-ai-problem-types.yml
- group: operate
  href: https://artifacts.apis.io/seamless-ai/rate-limits/seamless-ai-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/seamless-ai-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/seamless-ai/plans/seamless-ai-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/seamless-ai-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/seamless-ai/lifecycle/seamless-ai-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/seamless-ai-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/seamless-ai/conformance/seamless-ai-conformance.yml
  title: ''
  type: Conformance
  url: conformance/seamless-ai-conformance.yml
- group: design
  href: https://artifacts.apis.io/seamless-ai/data-model/seamless-ai-data-model.yml
  title: ''
  type: DataModel
  url: data-model/seamless-ai-data-model.yml
- group: build
  href: https://artifacts.apis.io/seamless-ai/packages/seamless-ai-packages.yml
  title: ''
  type: Packages
  url: packages/seamless-ai-packages.yml
- group: design
  href: https://artifacts.apis.io/seamless-ai/asyncapi/seamless-ai-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/seamless-ai-webhooks.yml
- group: auth
  href: https://artifacts.apis.io/seamless-ai/security/seamless-ai-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/seamless-ai-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/seamless-ai/security/seamless-ai-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/seamless-ai-trust-center.yml
- group: auth
  title: Trust Center
  type: Compliance
  url: https://trust.seamless.ai/
- group: other
  href: https://artifacts.apis.io/seamless-ai/overlays/seamless-ai-contact-search-overlay.yaml
  title: Contact Search Overlay
  type: Overlay
  url: overlays/seamless-ai-contact-search-overlay.yaml
- group: other
  href: https://artifacts.apis.io/seamless-ai/overlays/seamless-ai-company-search-overlay.yaml
  title: Company Search Overlay
  type: Overlay
  url: overlays/seamless-ai-company-search-overlay.yaml
- group: other
  href: https://artifacts.apis.io/seamless-ai/overlays/seamless-ai-contact-research-overlay.yaml
  title: Contact Research Overlay
  type: Overlay
  url: overlays/seamless-ai-contact-research-overlay.yaml
- group: other
  href: https://artifacts.apis.io/seamless-ai/overlays/seamless-ai-company-research-overlay.yaml
  title: Company Research Overlay
  type: Overlay
  url: overlays/seamless-ai-company-research-overlay.yaml
- group: other
  href: https://artifacts.apis.io/seamless-ai/overlays/seamless-ai-org-contacts-overlay.yaml
  title: Org Contacts Overlay
  type: Overlay
  url: overlays/seamless-ai-org-contacts-overlay.yaml
- group: other
  href: https://artifacts.apis.io/seamless-ai/overlays/seamless-ai-org-companies-overlay.yaml
  title: Org Companies Overlay
  type: Overlay
  url: overlays/seamless-ai-org-companies-overlay.yaml
- group: other
  href: https://artifacts.apis.io/seamless-ai/overlays/seamless-ai-oauth-overlay.yaml
  title: OAuth Overlay
  type: Overlay
  url: overlays/seamless-ai-oauth-overlay.yaml
- group: docs
  href: https://artifacts.apis.io/seamless-ai/json-schema/seamless-ai-contact-schema.json
  title: ''
  type: JSONSchema
  url: json-schema/seamless-ai-contact-schema.json
- group: docs
  href: https://artifacts.apis.io/seamless-ai/json-schema/seamless-ai-company-schema.json
  title: ''
  type: JSONSchema
  url: json-schema/seamless-ai-company-schema.json
- group: design
  href: https://artifacts.apis.io/seamless-ai/json-structure/seamless-ai-contact-structure.json
  title: ''
  type: JSONStructure
  url: json-structure/seamless-ai-contact-structure.json
- group: design
  href: https://artifacts.apis.io/seamless-ai/json-structure/seamless-ai-company-structure.json
  title: ''
  type: JSONStructure
  url: json-structure/seamless-ai-company-structure.json
- group: design
  href: https://artifacts.apis.io/seamless-ai/json-ld/seamless-ai-context.jsonld
  title: ''
  type: JSONLDContext
  url: json-ld/seamless-ai-context.jsonld
- group: build
  href: https://artifacts.apis.io/seamless-ai/examples/seamless-ai-search-contacts-example.json
  title: ''
  type: Examples
  url: examples/seamless-ai-search-contacts-example.json
- group: build
  href: https://artifacts.apis.io/seamless-ai/examples/seamless-ai-research-contacts-example.json
  title: ''
  type: Examples
  url: examples/seamless-ai-research-contacts-example.json
- group: build
  href: https://artifacts.apis.io/seamless-ai/examples/seamless-ai-poll-contacts-research-results-example.json
  title: ''
  type: Examples
  url: examples/seamless-ai-poll-contacts-research-results-example.json
- group: design
  href: https://artifacts.apis.io/seamless-ai/rules/seamless-ai-rules.yml
  title: ''
  type: SpectralRuleset
  url: rules/seamless-ai-rules.yml
- group: design
  href: https://artifacts.apis.io/seamless-ai/vocabulary/seamless-ai-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/seamless-ai-vocabulary.yml
- group: build
  href: https://artifacts.apis.io/seamless-ai/collections/seamless-ai-contact-search-api.postman_collection.json
  title: Contact Search Postman Collection
  type: PostmanCollection
  url: collections/seamless-ai-contact-search-api.postman_collection.json
- group: build
  href: https://artifacts.apis.io/seamless-ai/collections/seamless-ai-company-search-api.postman_collection.json
  title: Company Search Postman Collection
  type: PostmanCollection
  url: collections/seamless-ai-company-search-api.postman_collection.json
- group: commercial
  href: https://artifacts.apis.io/seamless-ai/terms/seamless-ai-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/seamless-ai-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/seamless-ai/privacy/seamless-ai-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/seamless-ai-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/seamless-ai/compliance/seamless-ai-compliance.yml
  title: ''
  type: Attestations
  url: compliance/seamless-ai-compliance.yml
- group: other
  href: https://artifacts.apis.io/seamless-ai/eligibility/seamless-ai-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/seamless-ai-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/seamless-ai/ai-preferences/seamless-ai-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/seamless-ai-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/seamless-ai/data-license/seamless-ai-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/seamless-ai-data-license.yml
created: '2026-05-02'
description: Seamless.AI is a B2B sales intelligence platform that provides real-time contact and company data to help sales teams find and connect with their ideal customers. The platform uses artificial intelligence to continuously verify and update contact information including emails, direct dials and mobile numbers. Its Public API v1 is a three-hop enrichment pipeline — search, research, then collect by polling or webhook — secured with an API key in a Token header or OAuth 2.0, and metered in research credits rather than API calls. Alongside the nine-operation REST API, Seamless.AI operates a hosted Model Context Protocol server exposing 54 tools across search, research, lists, saved searches, campaigns, templates, email, calls, tasks and activity, secured with OAuth 2.1, dynamic client registration and published per-tool risk tiers.
examples:
- key_count: 8
  name: Seamless.AI Get Access Token Example
  slug: seamless-ai-get-access-token-example
- key_count: 8
  name: Seamless.AI Get Companies Example
  slug: seamless-ai-get-companies-example
- key_count: 8
  name: Seamless.AI Get Contacts Example
  slug: seamless-ai-get-contacts-example
- key_count: 8
  name: Seamless.AI Poll Company Research Results Example
  slug: seamless-ai-poll-company-research-results-example
- key_count: 8
  name: Seamless.AI Poll Contacts Research Results Example
  slug: seamless-ai-poll-contacts-research-results-example
- key_count: 8
  name: Seamless.AI Research Companies Example
  slug: seamless-ai-research-companies-example
- key_count: 8
  name: Seamless.AI Research Contacts Example
  slug: seamless-ai-research-contacts-example
- key_count: 8
  name: Seamless.AI Search Companies Example
  slug: seamless-ai-search-companies-example
- key_count: 8
  name: Seamless.AI Search Contacts Example
  slug: seamless-ai-search-contacts-example
finops:
- has_sources: true
  method: derived
  name: Seamless.AI Finops
  primary_unit: ''
  service_category: ''
  slug: seamless-ai-finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/seamless-ai.png
json_schemas:
- name: Seamless.AI Company
  property_count: 51
  slug: seamless-ai-company
- name: Seamless.AI Contact
  property_count: 101
  slug: seamless-ai-contact
json_structures:
- name: Seamless.AI Company Structure
  property_count: 51
  slug: seamless-ai-company-structure
- name: Seamless.AI Contact Structure
  property_count: 101
  slug: seamless-ai-contact-structure
jsonld:
- class_count: 147
  name: Seamless Ai Context
  property_count: 0
  slug: seamless-ai-context
layout: provider
mcp_servers:
- description: Remote MCP server at mcp.seamless.ai over HTTP requiring OAuth; 54 tools listed.
  name: Seamless.AI MCP Server
  slug: seamless
modified: '2026-08-14'
name: Seamless.AI
nav: Providers
network: true
overview: 'Seamless.AI publishes 2 API contracts, indexed on the [APIs.io](https://apis.io/) network as 3 APIs: Public API, MCP API, and O Auth API. Tagged areas include B2B, Contact Data, Sales Intelligence, Prospecting, and Lead Generation.


  The Seamless.AI catalog on APIs.io includes 1 event-driven AsyncAPI specification, 1 JSON-LD context, and 2 Spectral governance rulesets.


  Seamless.AI''s developer surface includes documentation, API reference, getting-started guide, support, engineering blog, pricing, signup flow, and 58 more developer resources.'
plans:
- name: Seamless.AI Plans Pricing
  plan_count: 3
  slug: seamless-ai-plans-pricing
random_paper: 28
rate_limits:
- limit_count: 1
  name: Seamless.AI Rate Limits
  slug: seamless-ai-rate-limits
rules:
- authorship: generated
  effective_rule_count: 5
  extends: []
  name: Seamless.AI — jsonschema rules
  rule_count: 5
  severity_counts:
    error: 0
    hint: 0
    info: 2
    warn: 3
  slug: seamless-ai-jsonschema-spectral-rules
- authorship: unmarked
  effective_rule_count: 49
  extends:
  - spectral:oas
  name: Seamless.AI API Rules
  rule_count: 8
  severity_counts:
    error: 3
    hint: 0
    info: 1
    warn: 4
  slug: seamless-ai-rules
scopes:
- name: Seamless.AI Scopes
  scope_count: 2
  slug: seamless-ai-scopes
  summary_line: 2 scopes · authorizationCode
score:
  band: strong
  composite: 65.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.95
      facet: regulatory
      mean: 15.1
      score: 34.8
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 63.47
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 65.72
  coverage:
    artifact_dirs: 45
    catalog_earned: 74.0
    catalog_earned_first_party: 20.0
    catalog_gap: 41.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 93.6
    contract_governance: 31.8
    contract_quality: 66.4
    developer_ergonomics: 64.0
    discoverability: 75.0
    operational_transparency: 31.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 65.7
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 100.0
      total: 8
    mcp: first-party
    skills: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 34.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/seamless-ai/seamless-ai-2026-06-20T193614.png
security:
- kind: authentication
  name: Seamless.AI Authentication
  slug: seamless-ai-authentication
  summary_line: apiKey/oauth2 · 3 schemes
- kind: domain-security
  name: Seamless.AI Domain Security
  slug: seamless-ai-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: trust-center
  name: Seamless.AI Trust Center
  slug: seamless-ai-trust-center
  summary_line: trust center published
skill_count: 3
skills:
- name: Enrich companies with Seamless.AI
  slug: seamless-ai-enrich-companies
  url: https://artifacts.apis.io/seamless-ai/skills/seamless-ai-enrich-companies.md
- name: Enrich contacts with Seamless.AI
  slug: seamless-ai-enrich-contacts
  url: https://artifacts.apis.io/seamless-ai/skills/seamless-ai-enrich-contacts.md
- name: Seamless
  slug: seamless-ai-provider-published-skill
  url: https://artifacts.apis.io/seamless-ai/skills/seamless-ai-provider-published-skill.md
slug: seamless-ai
tags:
- B2B
- Contact Data
- Sales Intelligence
- Prospecting
- Lead Generation
- CRM Enrichment
- Data Enrichment
- MCP
- Agents
- Sales Automation
- A2A
website: https://seamless.ai
---
