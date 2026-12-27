---
access_model:
  confidence: high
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
  - scopes
  - rate-limits
  - security
  - sandbox
  trial: false
  try_now: true
agent_readiness:
  band: agent-native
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
    error_semantics: verified
    event_surface_described: verified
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
    pagination_ratio: partial
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: verified
    spec_presence: true
    unattended_agent_grants: na
    usage_api: true
    well_known_catalog: true
  schema_version: '0.2'
  score: 63.0
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 21
  human_in_the_loop: 0
  name: Matlack Agentic Access
  operation_count: 40
  slug: matlack-io-agentic-access
  summary_line: 40 operations · 21 acting
api_count: 2
apis:
- description: Remote Streamable HTTP MCP server that lets AI apps draft proposals and PDF signature requests, list them and read their status, and ask the user to confirm each send in Matlack; sign in with OAuth or
  name: Matlack MCP Server
  slug: matlack-mcp
- baseURL: https://matlack.io/api/v1
  baseurl_source: declared
  description: The Account API from Matlack, for account.
  name: Matlack Account API
  slug: matlack-io-account-api
- baseURL: https://matlack.io/api/v1
  baseurl_source: declared
  description: The Customers API from Matlack, for customers.
  name: Matlack Customers API
  slug: matlack-io-customers-api
- baseURL: https://matlack.io/api/v1
  baseurl_source: declared
  description: The Envelopes API from Matlack, for envelopes.
  name: Matlack Envelopes API
  slug: matlack-io-envelopes-api
- baseURL: https://matlack.io/api/v1
  baseurl_source: declared
  description: The Me API from Matlack, for me.
  name: Matlack Me API
  slug: matlack-io-me-api
- baseURL: https://matlack.io/api/v1
  baseurl_source: declared
  description: The Openapi.json API from Matlack, for openapi.json.
  name: Matlack Openapi.json API
  slug: matlack-io-openapi-json-api
- baseURL: https://matlack.io/api/v1
  baseurl_source: declared
  description: The Proposals API from Matlack, for proposals.
  name: Matlack Proposals API
  slug: matlack-io-proposals-api
- baseURL: https://matlack.io/api/v1
  baseurl_source: declared
  description: The Templates API from Matlack, for templates.
  name: Matlack Templates API
  slug: matlack-io-templates-api
- baseURL: https://matlack.io/api/v1
  baseurl_source: declared
  description: The Uploads API from Matlack, for uploads.
  name: Matlack Uploads API
  slug: matlack-io-uploads-api
- baseURL: https://matlack.io/api/v1
  baseurl_source: declared
  description: The Usage API from Matlack, for usage.
  name: Matlack Usage API
  slug: matlack-io-usage-api
- baseURL: https://matlack.io/api/v1
  baseurl_source: declared
  description: The Webhook Deliveries API from Matlack, for webhook deliveries.
  name: Matlack Webhook Deliveries API
  slug: matlack-io-webhook-deliveries-api
- baseURL: https://matlack.io/api/v1
  baseurl_source: declared
  description: The Webhooks API from Matlack, for webhooks.
  name: Matlack Webhooks API
  slug: matlack-io-webhooks-api
artifact_total: 32
asyncapis:
- description: ''
  name: Matlack Io Webhooks
  slug: matlack-io-webhooks
common:
- group: agent
  href: https://artifacts.apis.io/matlack-io/agentic-access/matlack-io-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/matlack-io-agentic-access.yml
- group: operate
  href: https://artifacts.apis.io/matlack-io/rate-limits/matlack-io-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/matlack-io-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/matlack-io/plans/matlack-io-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/matlack-io-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/matlack-io/rules/matlack-io-rules.yml
  title: ''
  type: Spectral
  url: rules/matlack-io-rules.yml
- group: design
  href: https://artifacts.apis.io/matlack-io/json-ld/matlack-io-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/matlack-io-context.jsonld
- group: design
  href: https://artifacts.apis.io/matlack-io/vocabulary/matlack-io-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/matlack-io-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/matlack-io/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/matlack-io/asyncapi/matlack-io-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/matlack-io-webhooks.yml
- group: design
  href: https://artifacts.apis.io/matlack-io/data-model/matlack-io-data-model.yml
  title: ''
  type: DataModel
  url: data-model/matlack-io-data-model.yml
- group: design
  href: https://artifacts.apis.io/matlack-io/components/matlack-io-components.yml
  title: ''
  type: Components
  url: components/matlack-io-components.yml
- group: operate
  href: https://artifacts.apis.io/matlack-io/changelog/matlack-io-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/matlack-io-changelog.yml
- group: design
  href: https://artifacts.apis.io/matlack-io/conventions/matlack-io-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/matlack-io-conventions.yml
- group: design
  href: https://artifacts.apis.io/matlack-io/conventions/matlack-io-conventions.yml
  title: ''
  type: Conventions
  url: conventions/matlack-io-conventions.yml
- group: start
  href: https://artifacts.apis.io/matlack-io/sandbox/matlack-io-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/matlack-io-sandbox.yml
- group: auth
  href: https://artifacts.apis.io/matlack-io/security/matlack-io-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/matlack-io-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/matlack-io/scopes/matlack-io-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/matlack-io-scopes.yml
- group: design
  href: https://artifacts.apis.io/matlack-io/lifecycle/matlack-io-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/matlack-io-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/matlack-io/errors/matlack-io-error-codes.yml
  title: ''
  type: ErrorCatalog
  url: errors/matlack-io-error-codes.yml
- group: design
  href: https://artifacts.apis.io/matlack-io/errors/matlack-io-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/matlack-io-problem-types.yml
- group: design
  href: https://artifacts.apis.io/matlack-io/conformance/matlack-io-conformance.yml
  title: ''
  type: Conformance
  url: conformance/matlack-io-conformance.yml
- group: other
  href: https://artifacts.apis.io/matlack-io/overlays/matlack-io-openapi-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/matlack-io-openapi-overlay.yaml
- group: agent
  href: https://artifacts.apis.io/matlack-io/llms/matlack-io-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/matlack-io-llms.txt
- group: build
  href: https://artifacts.apis.io/matlack-io/mcp/matlack-io-tool-crosswalk.yml
  title: ''
  type: X-ToolCrosswalk
  url: mcp/matlack-io-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/matlack-io/mcp/matlack-io-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/matlack-io-mcp.yml
- group: agent
  href: https://artifacts.apis.io/matlack-io/well-known/matlack-io-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/matlack-io-well-known.yml
- group: other
  href: https://artifacts.apis.io/matlack-io/hosts/matlack-io-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/matlack-io-hosts.yml
- group: build
  href: https://artifacts.apis.io/matlack-io/integrations/matlack-io-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/matlack-io-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/matlack-io/vendors/matlack-io-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/matlack-io-vendors.yml
- group: build
  href: https://artifacts.apis.io/matlack-io/packages/matlack-io-packages.yml
  title: ''
  type: SDKs
  url: packages/matlack-io-packages.yml
- group: build
  href: https://artifacts.apis.io/matlack-io/packages/matlack-io-packages.yml
  title: ''
  type: Packages
  url: packages/matlack-io-packages.yml
- group: auth
  href: https://artifacts.apis.io/matlack-io/authentication/matlack-io-authentication.yml
  title: ''
  type: Authentication
  url: authentication/matlack-io-authentication.yml
- group: auth
  href: https://artifacts.apis.io/matlack-io/security/matlack-io-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/matlack-io-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://matlack.io/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://matlack.io/developers
- group: docs
  title: ''
  type: Documentation
  url: https://matlack.io/developers
- group: docs
  title: ''
  type: APIReference
  url: https://matlack.io/api
- group: start
  title: ''
  type: GettingStarted
  url: https://matlack.io/developers/quickstart
- group: operate
  title: ''
  type: Support
  url: https://matlack.io/help
- group: commercial
  title: ''
  type: Pricing
  url: https://matlack.io/pricing
- group: start
  title: ''
  type: SignUp
  url: https://matlack.io/signup
- group: start
  title: ''
  type: Login
  url: https://matlack.io/login
- group: commercial
  title: ''
  type: TermsOfService
  url: https://matlack.io/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://matlack.io/privacy
- group: operate
  title: ''
  type: ChangeLog
  url: https://matlack.io/changelog
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/NYLLON-SOFTWARE
- group: build
  title: ''
  type: SourceCode
  url: https://github.com/NYLLON-SOFTWARE/SignuDoc
- group: operate
  title: ''
  type: StatusPage
  url: https://status.matlack.io
- group: design
  title: ''
  type: Webhooks
  url: https://matlack.io/developers/webhooks
- group: auth
  title: ''
  type: Security
  url: https://matlack.io/security
- group: other
  title: ''
  type: DataSubjectRequest
  url: https://matlack.io/privacy
- group: other
  title: ''
  type: Subprocessors
  url: https://matlack.io/privacy
coverage:
  detail: the company serves an API surface but requires credentials before any description of it can be read
  evidence:
  - status: 401
    url: https://matlack.io/api/mcp
  - status: 200
    url: https://matlack.io/
  reason: partner-login
  state: gated
created: '2026-12-25'
description: Matlack is a web app for creating proposals and quotes, collecting electronic signatures and sending existing PDFs for signature, with free browser-based PDF and signature tools. Developers call its REST API at matlack.io/api/v1 to create, send and track envelopes, proposals and quotes, embed proposals in their own apps, and receive Standard Webhooks events; AI agents draft proposals and signature requests through its remote MCP server. Matlack runs on SignuDoc, the open-source software behind it.
image: https://kinlane-productions.s3.amazonaws.com/apis-json/apis-json-logo.jpg
json_schemas:
- name: CreateEnvelope
  property_count: 8
  slug: matlack-io-create-envelope
- name: CreateProposal
  property_count: 5
  slug: matlack-io-create-proposal
- name: Proposal
  property_count: 17
  slug: matlack-io-proposal
- name: SendOptions
  property_count: 6
  slug: matlack-io-send-options
- name: SendProposal
  property_count: 6
  slug: matlack-io-send-proposal
- name: WebhookDelivery
  property_count: 12
  slug: matlack-io-webhook-delivery
jsonld:
- class_count: 16
  name: Matlack Io Context
  property_count: 87
  slug: matlack-io-context
layout: provider
mcp_servers:
- description: Remote MCP server at matlack.io over streamable HTTP requiring OAuth; 8 tools listed.
  name: Matlack MCP Server
  slug: com-matlacksign-matlack
modified: '2026-12-25'
name: Matlack
nav: Providers
network: true
overview: 'Matlack publishes 2 API contracts, indexed on the [APIs.io](https://apis.io/) network as 12 APIs, including Account API, Customers API, Envelopes API, and 9 more. Tagged areas include Company, E-Signature, Proposals, Quotes, and PDF.


  The Matlack catalog on APIs.io includes 1 event-driven AsyncAPI specification, 1 JSON-LD context, and 1 Spectral governance ruleset.


  Matlack''s developer surface includes changelog, sandbox, authentication, documentation, API reference, getting-started guide, support, and 44 more developer resources.'
plans:
- name: Matlack Plans Pricing
  plan_count: 7
  slug: matlack-io-plans-pricing
random_paper: 34
rate_limits:
- limit_count: 1
  name: Matlack Rate Limits
  slug: matlack-io-rate-limits
rules:
- authorship: generated
  effective_rule_count: 94
  extends:
  - spectral:oas
  name: Matlack API Rules
  rule_count: 53
  severity_counts:
    error: 40
    hint: 0
    info: 2
    warn: 11
  slug: matlack-io-rules
scopes:
- name: Matlack Scopes
  scope_count: 2
  slug: matlack-io-scopes
  summary_line: 2 scopes
score:
  band: exemplar
  composite: 67.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 4.88
      facet: regulatory
      mean: 15.1
      score: 47.6
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 63.62
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 67.78
  coverage:
    artifact_dirs: 31
    catalog_earned: 82.8
    catalog_earned_first_party: 20.0
    catalog_gap: 32.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 61.7
    contract_governance: 22.0
    contract_quality: 73.3
    developer_ergonomics: 69.2
    discoverability: 75.0
    operational_transparency: 69.0
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 2
      marker_coverage: 100.0
      total: 11
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 47.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: true
    score: 0.0
security:
- kind: authentication
  name: Matlack Authentication
  slug: matlack-io-authentication
  summary_line: http/oauth2 · 3 schemes
- kind: domain-security
  name: Matlack Domain Security
  slug: matlack-io-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Matlack Vulnerability Disclosure
  slug: matlack-io-vulnerability-disclosure
  summary_line: contact published
skill_count: 3
skills:
- name: matlack-embed-proposal
  slug: matlack-io-embed-proposal
  url: https://artifacts.apis.io/matlack-io/skills/matlack-io-embed-proposal.md
- name: matlack-pdf-signature-request
  slug: matlack-io-pdf-signature-request
  url: https://artifacts.apis.io/matlack-io/skills/matlack-io-pdf-signature-request.md
- name: matlack-send-proposal
  slug: matlack-io-send-proposal
  url: https://artifacts.apis.io/matlack-io/skills/matlack-io-send-proposal.md
slug: matlack-io
tags:
- Company
- E-Signature
- Proposals
- Quotes
- PDF
- Documents
- MCP
- Webhook
website: https://matlack.io/
---
