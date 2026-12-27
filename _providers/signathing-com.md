---
access_model:
  confidence: high
  gated: none
  gated_source:
  - onboarding
  label: Freemium · Open access
  onboarding: open
  pricing: freemium
  public: true
  source:
  - plans
  - authentication
  - rate-limits
  - security
  - sandbox
  trial: false
  try_now: true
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
    error_semantics: derived
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: hosted
    mcp_server: documented
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: paginated
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: na
    usage_api: true
    well_known_catalog: false
  schema_version: '0.2'
  score: 45.9
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 10
  human_in_the_loop: 0
  name: Signathing Agentic Access
  operation_count: 18
  slug: signathing-com-agentic-access
  summary_line: 18 operations · 10 acting
api_count: 1
apis:
- description: Signathing REST API (base https://signathing.com/api/v1) for sending PDFs for e-signature, tracking signers and retrieving certified PDFs and evidence, with HMAC-signed webhooks and a test mode. First
  name: Signathing API
  slug: signathing-api
- description: Remote MCP server (Streamable HTTP) exposing Signathing sending, document status, evidence and signature-code verification as tools; sign in with OAuth or send an API key as a bearer header.
  name: Signathing MCP Server
  slug: signathing-mcp
- baseURL: https://signathing.com/api/v1
  baseurl_source: declared
  description: The Account API from Signathing, for account.
  name: Signathing Account API
  slug: signathing-com-account-api
- baseURL: https://signathing.com/api/v1
  baseurl_source: declared
  description: The Documents API from Signathing, for documents.
  name: Signathing Documents API
  slug: signathing-com-documents-api
- baseURL: https://signathing.com/api/v1
  baseurl_source: declared
  description: The Templates API from Signathing, for templates.
  name: Signathing Templates API
  slug: signathing-com-templates-api
- baseURL: https://signathing.com/api/v1
  baseurl_source: declared
  description: The Usage API from Signathing, for usage.
  name: Signathing Usage API
  slug: signathing-com-usage-api
artifact_total: 19
common:
- group: agent
  href: https://artifacts.apis.io/signathing-com/agentic-access/signathing-com-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/signathing-com-agentic-access.yml
- group: agent
  href: https://artifacts.apis.io/signathing-com/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: auth
  href: https://artifacts.apis.io/signathing-com/authentication/signathing-com-authentication.yml
  title: ''
  type: Authentication
  url: authentication/signathing-com-authentication.yml
- group: operate
  href: https://artifacts.apis.io/signathing-com/rate-limits/signathing-com-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/signathing-com-rate-limits.yml
- group: build
  href: https://artifacts.apis.io/signathing-com/integrations/signathing-com-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/signathing-com-integration-edges.yml
- group: design
  href: https://artifacts.apis.io/signathing-com/rules/signathing-com-rules.yml
  title: ''
  type: Spectral
  url: rules/signathing-com-rules.yml
- group: design
  href: https://artifacts.apis.io/signathing-com/json-ld/signathing-com-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/signathing-com-context.jsonld
- group: design
  href: https://artifacts.apis.io/signathing-com/vocabulary/signathing-com-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/signathing-com-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/signathing-com/data-model/signathing-com-data-model.yml
  title: ''
  type: DataModel
  url: data-model/signathing-com-data-model.yml
- group: design
  href: https://artifacts.apis.io/signathing-com/errors/signathing-com-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/signathing-com-problem-types.yml
- group: design
  href: https://artifacts.apis.io/signathing-com/conformance/signathing-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/signathing-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/signathing-com/mcp/signathing-com-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/signathing-com-mcp.yml
- group: commercial
  href: https://artifacts.apis.io/signathing-com/plans/signathing-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/signathing-com-plans-pricing.yml
- group: agent
  href: https://artifacts.apis.io/signathing-com/llms/signathing-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/signathing-com-llms.txt
- group: auth
  href: https://artifacts.apis.io/signathing-com/well-known/signathing-com-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/signathing-com-security.txt
- group: agent
  href: https://artifacts.apis.io/signathing-com/well-known/signathing-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/signathing-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/signathing-com/hosts/signathing-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/signathing-com-hosts.yml
- group: auth
  title: ''
  type: Security
  url: https://signathing.com/security
- group: start
  title: ''
  type: Login
  url: https://signathing.com/dashboard/sign-in
- group: auth
  href: https://artifacts.apis.io/signathing-com/security/signathing-com-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/signathing-com-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/signathing-com/security/signathing-com-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/signathing-com-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/signathing-com/security/signathing-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/signathing-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://signathing.com
- group: docs
  title: ''
  type: Documentation
  url: https://signathing.com/developers
- group: commercial
  title: ''
  type: Pricing
  url: https://signathing.com/pricing
- group: commercial
  title: ''
  type: TermsOfService
  url: https://signathing.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://signathing.com/privacy
- group: company
  title: ''
  type: Blog
  url: https://signathing.com/blog
- group: operate
  title: ''
  type: Support
  url: https://signathing.com/support
created: '2026-11-24'
description: Signathing is a free e-signature service. Upload a PDF, place the fields, and send private signing links by email or text; signers need no account. Each signed document comes back as a certified PDF with an audit trail, and every signing event is entered in a public hash-chained evidence log. Sending and signing in the web app is free with no document cap, up to 25 signers on each document. The REST API, webhooks and a remote MCP server are free for the first 100 documents a month and metered from a prepaid balance after that.
image: https://signathing.com/opengraph-image
json_schemas:
- name: Billing
  property_count: 3
  slug: signathing-com-billing
- name: Document
  property_count: 21
  slug: signathing-com-document
jsonld:
- class_count: 4
  name: Signathing Com Context
  property_count: 47
  slug: signathing-com-context
layout: provider
mcp_servers:
- description: Remote MCP server at signathing.com requiring OAuth.
  name: Signathing MCP Server
  slug: signathing-com-mcp-yml
modified: '2026-12-06'
name: Signathing
nav: Providers
network: true
overview: 'Signathing publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 6 APIs, including Account API, Documents API, Templates API, and 3 more. Tagged areas include Company, E-Signature, Free, Document Management, and Webhook.


  The Signathing catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Signathing''s developer surface includes authentication, documentation, pricing, engineering blog, support, and 24 more developer resources.'
plans:
- name: Signathing Plans Pricing
  plan_count: 6
  slug: signathing-com-plans-pricing
random_paper: 32
rate_limits:
- limit_count: 1
  name: Signathing Rate Limits
  slug: signathing-com-rate-limits
rules:
- authorship: generated
  effective_rule_count: 89
  extends:
  - spectral:oas
  name: Signathing API Rules
  rule_count: 48
  severity_counts:
    error: 44
    hint: 0
    info: 1
    warn: 3
  slug: signathing-com-rules
score:
  band: strong
  composite: 54.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 3.08
      facet: regulatory
      mean: 15.1
      score: 35.6
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 52.34
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 54.71
  coverage:
    artifact_dirs: 27
    catalog_earned: 79.8
    catalog_earned_first_party: 20.0
    catalog_gap: 35.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 68.1
    contract_governance: 22.0
    contract_quality: 69.0
    developer_ergonomics: 29.7
    discoverability: 91.7
    operational_transparency: 28.6
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 54.7
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 4
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 35.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
security:
- kind: authentication
  name: Signathing Authentication
  slug: signathing-com-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: Signathing Domain Security
  slug: signathing-com-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Signathing Vulnerability Disclosure
  slug: signathing-com-vulnerability-disclosure
  summary_line: security.txt · contact published
- kind: trust-center
  name: Signathing Trust Center
  slug: signathing-com-trust-center
  summary_line: trust center published
skill_count: 1
skills:
- name: signathing-com-send-document
  slug: signathing-com-send-document
  url: https://artifacts.apis.io/signathing-com/skills/signathing-com-send-document.md
slug: signathing-com
tags:
- Company
- E-Signature
- Free
- Document Management
- Webhook
- MCP
website: https://signathing.com
---
