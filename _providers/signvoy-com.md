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
  - rate-limits
  - security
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
    event_surface_described: verified
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: partial
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: false
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 40.9
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 59
  human_in_the_loop: 3
  name: Signvoy Agentic Access
  operation_count: 100
  slug: signvoy-com-agentic-access
  summary_line: 100 operations · 59 acting · 3 human-in-the-loop
api_count: 1
apis:
- baseURL: https://api.signvoy.com
  baseurl_source: declared
  description: AI agent sessions for template generation, field detection, and conversational editing
  name: Signvoy Agent API
  slug: signvoy-com-agent-api
- baseURL: https://api.signvoy.com
  baseurl_source: declared
  description: Create and revoke workspace-scoped API keys for programmatic access
  name: Signvoy API Keys API
  slug: signvoy-com-api-keys-api
- baseURL: https://api.signvoy.com
  baseurl_source: declared
  description: Plan, seats, and usage — read entitlements, start a checkout, open the customer portal
  name: Signvoy Billing API
  slug: signvoy-com-billing-api
- baseURL: https://api.signvoy.com
  baseurl_source: declared
  description: The workspace address book — shared by every member, filled automatically from the recipients of each document sent, and readable as a recipient picker
  name: Signvoy Contacts API
  slug: signvoy-com-contacts-api
- baseURL: https://api.signvoy.com
  baseurl_source: declared
  description: Document creation and lifecycle management
  name: Signvoy Documents API
  slug: signvoy-com-documents-api
- baseURL: https://api.signvoy.com
  baseurl_source: declared
  description: Mint scoped signing-session URLs for embedding the signing experience in your own UI
  name: Signvoy Embed API
  slug: signvoy-com-embed-api
- baseURL: https://api.signvoy.com
  baseurl_source: declared
  description: Health check endpoints
  name: Signvoy Health API
  slug: signvoy-com-health-api
- baseURL: https://api.signvoy.com
  baseurl_source: declared
  description: Model Context Protocol grants — authorise and revoke AI agent access per workspace
  name: Signvoy MCP API
  slug: signvoy-com-mcp-api
- baseURL: https://api.signvoy.com
  baseurl_source: declared
  description: In-app notifications — list, unread counts, and read-state management
  name: Signvoy Notifications API
  slug: signvoy-com-notifications-api
- baseURL: https://api.signvoy.com
  baseurl_source: declared
  description: The signed-in user's reusable signature library — scoped to the user, not a workspace, so the same signatures are available wherever they sign
  name: Signvoy Signatures API
  slug: signvoy-com-signatures-api
- baseURL: https://api.signvoy.com
  baseurl_source: declared
  description: Public signing endpoints for recipients
  name: Signvoy Signing API
  slug: signvoy-com-signing-api
- baseURL: https://api.signvoy.com
  baseurl_source: declared
  description: Document submission and completion tracking
  name: Signvoy Submissions API
  slug: signvoy-com-submissions-api
- baseURL: https://api.signvoy.com
  baseurl_source: declared
  description: Curated starter templates
  name: Signvoy Template Gallery API
  slug: signvoy-com-template-gallery-api
- baseURL: https://api.signvoy.com
  baseurl_source: declared
  description: Draft and published template version management
  name: Signvoy Template Versions API
  slug: signvoy-com-template-versions-api
- baseURL: https://api.signvoy.com
  baseurl_source: declared
  description: PDF template management
  name: Signvoy Templates API
  slug: signvoy-com-templates-api
- baseURL: https://api.signvoy.com
  baseurl_source: declared
  description: The signed-in user's own profile and onboarding progress — scoped to the user, not a workspace
  name: Signvoy Users API
  slug: signvoy-com-users-api
- baseURL: https://api.signvoy.com
  baseurl_source: declared
  description: Webhook endpoint management — register URLs, manage subscriptions, view delivery history
  name: Signvoy Webhooks API
  slug: signvoy-com-webhooks-api
- baseURL: https://api.signvoy.com
  baseurl_source: declared
  description: Workspace management and member operations
  name: Signvoy Workspaces API
  slug: signvoy-com-workspaces-api
artifact_total: 36
asyncapis:
- description: ''
  name: Signvoy Com Webhooks
  slug: signvoy-com-webhooks
common:
- group: other
  href: https://artifacts.apis.io/signvoy-com/capabilities/signvoy-com-capability-edges.yml
  title: Signvoy Business Capability Map
  type: CapabilityMap
  url: capabilities/signvoy-com-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/signvoy-com/agentic-access/signvoy-com-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/signvoy-com-agentic-access.yml
- group: operate
  href: https://artifacts.apis.io/signvoy-com/rate-limits/signvoy-com-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/signvoy-com-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/signvoy-com/plans/signvoy-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/signvoy-com-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/signvoy-com/rules/signvoy-com-rules.yml
  title: ''
  type: Spectral
  url: rules/signvoy-com-rules.yml
- group: design
  href: https://artifacts.apis.io/signvoy-com/json-ld/signvoy-com-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/signvoy-com-context.jsonld
- group: design
  href: https://artifacts.apis.io/signvoy-com/vocabulary/signvoy-com-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/signvoy-com-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/signvoy-com/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/signvoy-com/asyncapi/signvoy-com-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/signvoy-com-webhooks.yml
- group: design
  href: https://artifacts.apis.io/signvoy-com/data-model/signvoy-com-data-model.yml
  title: ''
  type: DataModel
  url: data-model/signvoy-com-data-model.yml
- group: design
  href: https://artifacts.apis.io/signvoy-com/errors/signvoy-com-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/signvoy-com-problem-types.yml
- group: design
  href: https://artifacts.apis.io/signvoy-com/conformance/signvoy-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/signvoy-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/signvoy-com/llms/signvoy-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/signvoy-com-llms.txt
- group: agent
  href: https://artifacts.apis.io/signvoy-com/well-known/signvoy-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/signvoy-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/signvoy-com/hosts/signvoy-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/signvoy-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/signvoy-com/vendors/signvoy-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/signvoy-com-vendors.yml
- group: auth
  title: ''
  type: Security
  url: https://www.signvoy.com/blog/tag/security
- group: auth
  href: https://artifacts.apis.io/signvoy-com/authentication/signvoy-com-authentication.yml
  title: ''
  type: Authentication
  url: authentication/signvoy-com-authentication.yml
- group: auth
  href: https://artifacts.apis.io/signvoy-com/security/signvoy-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/signvoy-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.signvoy.com/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://www.signvoy.com/developers
- group: docs
  title: ''
  type: Documentation
  url: https://www.signvoy.com/developers
- group: docs
  title: ''
  type: APIReference
  url: https://www.signvoy.com/developers/reference
- group: start
  title: ''
  type: GettingStarted
  url: https://www.signvoy.com/developers/quickstart
- group: operate
  title: ''
  type: Support
  url: https://www.signvoy.com/contact
- group: company
  title: ''
  type: Blog
  url: https://www.signvoy.com/blog
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/signvoy
- group: commercial
  title: ''
  type: Pricing
  url: https://www.signvoy.com/pricing
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.signvoy.com/privacy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.signvoy.com/terms
created: '2026-11-24'
description: Signvoy provides a modern e‑signature platform that lets businesses create, send, and manage legally‑binding documents online. Users can build reusable signing templates, embed fields into PDFs, and collect signatures via a REST API or embedded signing flow. The service offers features like audit‑trail tamper evidence, multi‑signer routing, AI‑assisted document generation, and compliance with ESIGN, UETA, and eIDAS across 40+ countries. Plans include a free forever tier and paid options for higher volume and advanced controls.
image: https://www.signvoy.com/opengraph-image
json_schemas:
- name: BillingSummaryDto
  property_count: 14
  slug: signvoy-com-billing-summary-dto
- name: ContactDto
  property_count: 14
  slug: signvoy-com-contact-dto
- name: CreateDocumentDto
  property_count: 8
  slug: signvoy-com-create-document-dto
- name: DocumentDto
  property_count: 25
  slug: signvoy-com-document-dto
- name: GalleryTemplateDto
  property_count: 15
  slug: signvoy-com-gallery-template-dto
- name: UpdateDocumentDto
  property_count: 7
  slug: signvoy-com-update-document-dto
jsonld:
- class_count: 61
  name: Signvoy Com Context
  property_count: 173
  slug: signvoy-com-context
layout: provider
modified: '2026-11-24'
name: Signvoy
nav: Providers
network: true
overview: 'Signvoy publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 18 APIs, including Agent API, API Keys API, Billing API, and 15 more. Tagged areas include E-Signature, Document Automation, Software-as-a-Service, and Productivity.


  The Signvoy catalog on APIs.io includes 1 event-driven AsyncAPI specification, 1 JSON-LD context, and 1 Spectral governance ruleset.


  Signvoy''s developer surface includes authentication, documentation, API reference, getting-started guide, support, engineering blog, pricing, and 23 more developer resources.'
plans:
- name: Signvoy Plans Pricing
  plan_count: 4
  slug: signvoy-com-plans-pricing
random_paper: 27
rate_limits:
- limit_count: 1
  name: Signvoy Rate Limits
  slug: signvoy-com-rate-limits
rules:
- authorship: generated
  effective_rule_count: 93
  extends:
  - spectral:oas
  name: Signvoy API Rules
  rule_count: 52
  severity_counts:
    error: 47
    hint: 0
    info: 3
    warn: 2
  slug: signvoy-com-rules
score:
  band: strong
  composite: 56.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.54
      facet: regulatory
      mean: 15.1
      score: 25.4
      weight: 0.15
    - against: peer mean
      contribution: 1.51
      facet: upsert
      mean: 7.06
      score: 22.2
      weight: 0.1
    base: 53.75
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 56.81
  coverage:
    artifact_dirs: 25
    catalog_earned: 77.8
    catalog_earned_first_party: 20.0
    catalog_gap: 37.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 51.1
    contract_governance: 22.0
    contract_quality: 70.7
    developer_ergonomics: 57.6
    discoverability: 64.3
    operational_transparency: 40.5
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 56.8
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 18
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 25.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 22.2
security:
- kind: authentication
  name: Signvoy Authentication
  slug: signvoy-com-authentication
  summary_line: apiKey/http · 2 schemes
- kind: domain-security
  name: Signvoy Domain Security
  slug: signvoy-com-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 4
skills:
- name: signvoy-com-create-send-get-signed-pdf
  slug: signvoy-com-create-send-get-signed-pdf
  url: https://artifacts.apis.io/signvoy-com/skills/signvoy-com-create-send-get-signed-pdf.md
- name: signvoy-com-create-template-get-pdf
  slug: signvoy-com-create-template-get-pdf
  url: https://artifacts.apis.io/signvoy-com/skills/signvoy-com-create-template-get-pdf.md
- name: signvoy-com-publish-template-draft
  slug: signvoy-com-publish-template-draft
  url: https://artifacts.apis.io/signvoy-com/skills/signvoy-com-publish-template-draft.md
- name: signvoy-com-signing-workflow
  slug: signvoy-com-signing-workflow
  url: https://artifacts.apis.io/signvoy-com/skills/signvoy-com-signing-workflow.md
slug: signvoy-com
tags:
- E-Signature
- Document Automation
- Software-as-a-Service
- Productivity
website: https://www.signvoy.com/
---
