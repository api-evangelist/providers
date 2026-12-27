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
    auth_clarity: bearer
    cli: full
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: true
    dynamic_client_registration: false
    error_semantics: verified
    event_surface_described: verified
    idempotency: documented
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: documented
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: partial
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: partial
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 50.4
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 23
  human_in_the_loop: 0
  name: Sign API Agentic Access
  operation_count: 43
  slug: signapi-dev-agentic-access
  summary_line: 43 operations · 23 acting
api_count: 1
apis:
- baseURL: https://api.signapi.dev/v1
  baseurl_source: declared
  description: Prepaid credit balance (Lumin extension).
  name: Sign API Balance API
  slug: signapi-dev-balance-api
- baseURL: https://api.signapi.dev/v1
  baseurl_source: declared
  description: Send one envelope per row from a single request (Lumin extension).
  name: Sign API Bulk Sends API
  slug: signapi-dev-bulk-sends-api
- baseURL: https://api.signapi.dev/v1
  baseurl_source: declared
  description: The Deliverables API from Sign API, for deliverables.
  name: Sign API Deliverables API
  slug: signapi-dev-deliverables-api
- baseURL: https://api.signapi.dev/v1
  baseurl_source: declared
  description: The Envelopes API from Sign API, for envelopes.
  name: Sign API Envelopes API
  slug: signapi-dev-envelopes-api
- baseURL: https://api.signapi.dev/v1
  baseurl_source: declared
  description: The Events API from Sign API, for events.
  name: Sign API Events API
  slug: signapi-dev-events-api
- baseURL: https://api.signapi.dev/v1
  baseurl_source: declared
  description: The Recipients API from Sign API, for recipients.
  name: Sign API Recipients API
  slug: signapi-dev-recipients-api
- baseURL: https://api.signapi.dev/v1
  baseurl_source: declared
  description: The Senders API from Sign API, for senders.
  name: Sign API Senders API
  slug: signapi-dev-senders-api
- baseURL: https://api.signapi.dev/v1
  baseurl_source: declared
  description: Reusable groups of people any one of whom may sign for the group (Lumin extension).
  name: Sign API Signing Groups API
  slug: signapi-dev-signing-groups-api
- baseURL: https://api.signapi.dev/v1
  baseurl_source: declared
  description: Stored Markdown and HTML templates (Lumin extension).
  name: Sign API Templates API
  slug: signapi-dev-templates-api
- baseURL: https://api.signapi.dev/v1
  baseurl_source: declared
  description: The Uploads API from Sign API, for uploads.
  name: Sign API Uploads API
  slug: signapi-dev-uploads-api
- baseURL: https://api.signapi.dev/v1
  baseurl_source: declared
  description: The Webhooks API from Sign API, for webhooks.
  name: Sign API Webhooks API
  slug: signapi-dev-webhooks-api
artifact_total: 30
asyncapis:
- description: ''
  name: Signapi Dev Webhooks
  slug: signapi-dev-webhooks
common:
- group: agent
  href: https://artifacts.apis.io/signapi-dev/agentic-access/signapi-dev-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/signapi-dev-agentic-access.yml
- group: commercial
  href: https://artifacts.apis.io/signapi-dev/plans/signapi-dev-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/signapi-dev-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/signapi-dev/rules/signapi-dev-rules.yml
  title: ''
  type: Spectral
  url: rules/signapi-dev-rules.yml
- group: design
  href: https://artifacts.apis.io/signapi-dev/json-ld/signapi-dev-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/signapi-dev-context.jsonld
- group: design
  href: https://artifacts.apis.io/signapi-dev/vocabulary/signapi-dev-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/signapi-dev-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/signapi-dev/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/signapi-dev/asyncapi/signapi-dev-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/signapi-dev-webhooks.yml
- group: design
  href: https://artifacts.apis.io/signapi-dev/data-model/signapi-dev-data-model.yml
  title: ''
  type: DataModel
  url: data-model/signapi-dev-data-model.yml
- group: build
  href: https://artifacts.apis.io/signapi-dev/cli/signapi-dev-cli.yml
  title: ''
  type: CLI
  url: cli/signapi-dev-cli.yml
- group: operate
  href: https://artifacts.apis.io/signapi-dev/changelog/signapi-dev-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/signapi-dev-changelog.yml
- group: design
  href: https://artifacts.apis.io/signapi-dev/conventions/signapi-dev-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/signapi-dev-conventions.yml
- group: design
  href: https://artifacts.apis.io/signapi-dev/conventions/signapi-dev-conventions.yml
  title: ''
  type: Conventions
  url: conventions/signapi-dev-conventions.yml
- group: start
  href: https://artifacts.apis.io/signapi-dev/sandbox/signapi-dev-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/signapi-dev-sandbox.yml
- group: auth
  href: https://artifacts.apis.io/signapi-dev/authentication/signapi-dev-authentication.yml
  title: ''
  type: Authentication
  url: authentication/signapi-dev-authentication.yml
- group: operate
  href: https://artifacts.apis.io/signapi-dev/lifecycle/signapi-dev-lifecycle.yml
  title: ''
  type: Deprecation
  url: lifecycle/signapi-dev-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/signapi-dev/lifecycle/signapi-dev-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/signapi-dev-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/signapi-dev/errors/signapi-dev-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/signapi-dev-problem-types.yml
- group: design
  href: https://artifacts.apis.io/signapi-dev/conformance/signapi-dev-conformance.yml
  title: ''
  type: Conformance
  url: conformance/signapi-dev-conformance.yml
- group: other
  href: https://artifacts.apis.io/signapi-dev/overlays/signapi-dev-openapi-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/signapi-dev-openapi-overlay.yaml
- group: agent
  href: https://artifacts.apis.io/signapi-dev/llms/signapi-dev-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/signapi-dev-llms.txt
- group: build
  href: https://artifacts.apis.io/signapi-dev/mcp/signapi-dev-tool-crosswalk.yml
  title: ''
  type: X-ToolCrosswalk
  url: mcp/signapi-dev-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/signapi-dev/mcp/signapi-dev-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/signapi-dev-mcp.yml
- group: agent
  href: https://artifacts.apis.io/signapi-dev/well-known/signapi-dev-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/signapi-dev-well-known.yml
- group: other
  href: https://artifacts.apis.io/signapi-dev/hosts/signapi-dev-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/signapi-dev-hosts.yml
- group: other
  href: https://artifacts.apis.io/signapi-dev/vendors/signapi-dev-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/signapi-dev-vendors.yml
- group: build
  href: https://artifacts.apis.io/signapi-dev/packages/signapi-dev-packages.yml
  title: ''
  type: SDKs
  url: packages/signapi-dev-packages.yml
- group: build
  href: https://artifacts.apis.io/signapi-dev/packages/signapi-dev-packages.yml
  title: ''
  type: Packages
  url: packages/signapi-dev-packages.yml
- group: auth
  href: https://artifacts.apis.io/signapi-dev/security/signapi-dev-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/signapi-dev-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://signapi.dev
- group: docs
  title: ''
  type: Documentation
  url: https://signapi.dev/docs
- group: docs
  title: ''
  type: APIReference
  url: https://signapi.dev/docs/api
- group: start
  title: ''
  type: GettingStarted
  url: https://signapi.dev/docs/quickstart
- group: commercial
  title: ''
  type: Pricing
  url: https://signapi.dev/pricing
- group: start
  title: ''
  type: SignUp
  url: https://app.signapi.dev/sign-up
- group: start
  title: ''
  type: Login
  url: https://app.signapi.dev/sign-in?lang=en
- group: operate
  title: ''
  type: ChangeLog
  url: https://signapi.dev/changelog
- group: operate
  title: ''
  type: StatusPage
  url: https://signapi.dev/status
- group: auth
  title: ''
  type: Security
  url: https://signapi.dev/security
- group: auth
  title: ''
  type: Compliance
  url: https://signapi.dev/e-signature-laws
- group: company
  title: ''
  type: Newsroom
  url: https://signapi.dev/news
- group: build
  title: ''
  type: Integrations
  url: https://signapi.dev/integrations
- group: commercial
  title: ''
  type: TermsOfService
  url: https://signapi.dev/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://signapi.dev/privacy
created: '2026-12-24'
description: Sign API is an electronic signature REST API for developers, served from signapi.dev. A single request creates an envelope from PDF, DOCX, Markdown or HTML documents and names its recipients. Signers sign by an emailed link or by embedded signing inside the caller's application. Webhooks report recipient and envelope completion, and the sealed, time-stamped PDF can be downloaded with its audit log. The service has a free test mode, data residency in the US, EU or Australia, and pay-per-envelope prepaid credits. It also accepts requests written for SignatureAPI, Docusign and Dropbox Sign, and it publishes a CLI, an MCP server and an llms.txt documentation index.
image: https://signapi.dev/og.jpg
json_schemas:
- name: Balance
  property_count: 8
  slug: signapi-dev-balance-balance
- name: Envelope
  property_count: 20
  slug: signapi-dev-envelope-envelope-input
- name: Envelope
  property_count: 27
  slug: signapi-dev-envelope-envelope
- name: Envelope Event
  property_count: 0
  slug: signapi-dev-event-envelope-context-event
- name: Event
  property_count: 0
  slug: signapi-dev-event-event
- name: Event.RecipientEvent
  property_count: 0
  slug: signapi-dev-event-recipient-event
jsonld:
- class_count: 120
  name: Signapi Dev Context
  property_count: 119
  slug: signapi-dev-context
layout: provider
mcp_servers:
- description: Hosted remote MCP server from Sign API. AI assistants use it to create and track envelopes. Clients connect over streamable HTTP and authorize with OAuth through the Sign API dashboard.
  name: Sign API MCP server
  slug: sign-api-mcp-server
modified: '2026-12-24'
name: Sign API
nav: Providers
network: true
overview: 'Sign API publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 11 APIs, including Balance API, Bulk Sends API, Deliverables API, and 8 more. Tagged areas include Company, E-Signature, Documents, PDF, and Webhook.


  The Sign API catalog on APIs.io includes 1 event-driven AsyncAPI specification, 1 JSON-LD context, and 1 Spectral governance ruleset.


  Sign API''s developer surface includes CLI, changelog, sandbox, authentication, documentation, API reference, getting-started guide, and 36 more developer resources.'
plans:
- name: Sign API Plans Pricing
  plan_count: 12
  slug: signapi-dev-plans-pricing
random_paper: 31
rate_limits:
- limit_count: 0
  name: Sign API Rate Limits
  slug: signapi-dev-rate-limits
rules:
- authorship: generated
  effective_rule_count: 87
  extends:
  - spectral:oas
  name: Sign API API Rules
  rule_count: 46
  severity_counts:
    error: 37
    hint: 0
    info: 3
    warn: 6
  slug: signapi-dev-rules
score:
  band: strong
  composite: 66.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.07
      facet: regulatory
      mean: 15.1
      score: 28.9
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 64.85
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 66.21
  coverage:
    artifact_dirs: 30
    catalog_earned: 74.8
    catalog_earned_first_party: 12.0
    catalog_gap: 40.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 68.1
    contract_governance: 35.6
    contract_quality: 78.3
    developer_ergonomics: 64.5
    discoverability: 76.7
    operational_transparency: 52.4
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  provenance:
    agentic_access: derived
    conformance: first-party
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 90.9
      total: 11
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 28.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: true
    score: 0.0
security:
- kind: authentication
  name: Sign API Authentication
  slug: signapi-dev-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: Sign API Domain Security
  slug: signapi-dev-domain-security
  summary_line: TLSv1.3 · HSTS
skill_count: 4
skills:
- name: signapi-dev-bulk-send
  slug: signapi-dev-bulk-send
  url: https://artifacts.apis.io/signapi-dev/skills/signapi-dev-bulk-send.md
- name: signapi-dev-embedded-signing
  slug: signapi-dev-embedded-signing
  url: https://artifacts.apis.io/signapi-dev/skills/signapi-dev-embedded-signing.md
- name: signapi-dev-send-envelope
  slug: signapi-dev-send-envelope
  url: https://artifacts.apis.io/signapi-dev/skills/signapi-dev-send-envelope.md
- name: signapi-dev-template-send
  slug: signapi-dev-template-send
  url: https://artifacts.apis.io/signapi-dev/skills/signapi-dev-template-send.md
slug: signapi-dev
tags:
- Company
- E-Signature
- Documents
- PDF
- Webhook
- Embedded Signing
website: https://signapi.dev
---
