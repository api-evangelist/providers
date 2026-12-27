---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - authentication
  - rate-limits
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-native
  dimensions:
    agent_card: false
    agent_skills: verified
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: true
    dynamic_client_registration: true
    error_semantics: documented
    event_surface_described: false
    idempotency: verified
    markdown_negotiation: true
    mcp_registry_listing: listed
    mcp_server: documented
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: partial
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: false
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: na
    usage_api: true
    well_known_catalog: true
  schema_version: '0.2'
  score: 60.1
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 30
  human_in_the_loop: 4
  name: doconda-com Agentic Access
  operation_count: 49
  slug: doconda-com-agentic-access
  summary_line: 49 operations · 30 acting · 4 human-in-the-loop
api_count: 1
apis:
- baseURL: https://api.eu.doconda.com/v1
  baseurl_source: declared
  description: Used by the Doconda dashboard with a signed-in user. Not available with API keys.
  name: doconda-com Dashboard API
  phrasing_intents:
  - id: getMe
    intent: Get my user and organization details
    question: Which organizations do I belong to and what projects does my current org have?
  - id: acceptTerms
    intent: Accept the terms of use
    question: How do I accept the current terms of use and privacy policy?
  - id: updateOrganization
    intent: Rename my organization
    question: Can I rename the organization I own?
  - id: listMembers
    intent: List members and pending invites
    question: Who are the members of my organization and who has a pending invitation?
  - id: inviteMember
    intent: Invite someone to my organization
    question: How do I invite a colleague to my organization by email?
  - id: updateMember
    intent: Change a member's role
    question: Can I change an existing member's role from member to owner?
  - id: removeMember
    intent: Remove a member or cancel an invitation
    question: How do I remove a member from my organization?
  - id: listProjects
    intent: List my organization's projects
    question: What projects exist under my current organization?
  phrasing_ops: 29
  slug: doconda-com-dashboard-api
- baseURL: https://api.eu.doconda.com/v1
  baseurl_source: declared
  description: Create and edit documents.
  name: doconda-com Documents API
  phrasing_intents:
  - id: createDocument
    intent: Create or edit a Office document from a prompt
    question: Can I turn a Markdown prompt into a Word document with a table of contents?
  - id: listDocuments
    intent: List my documents
    question: Which documents have I created?
  - id: getDocument
    intent: Get a document's status and links
    question: Has my document finished processing?
  - id: deleteDocument
    intent: Delete a document
    question: How do I delete a document I no longer need?
  - id: cancelDocument
    intent: Cancel a document
    question: Can I cancel a document that's still processing?
  - id: updateDocumentFile
    intent: Save an edited file over a document
    question: How do I save changes I made to a document by hand?
  - id: streamDocumentEvents
    intent: Follow a document's events in real time
    question: Can I watch a document's events as they happen?
  - id: listDocumentOutputs
    intent: Get download links for a document
    question: Where do I download the Word, PDF or page previews of a document?
  phrasing_ops: 11
  slug: doconda-com-documents-api
- baseURL: https://api.eu.doconda.com/v1
  baseurl_source: declared
  description: Calls your backend makes for the editor plugin.
  name: doconda-com Editor API
  phrasing_intents:
  - id: createEditorCollabToken
    intent: Get a real-time co-editing token
    question: How do I let several people edit a document together in real time?
  phrasing_ops: 1
  slug: doconda-com-editor-api
- baseURL: https://api.eu.doconda.com/v1
  baseurl_source: declared
  description: 'Your own files: convert them, or use them as a source or to edit.'
  name: doconda-com Files API
  phrasing_intents:
  - id: convertFile
    intent: Convert a file to another format
    question: How do I turn a scanned PDF into editable Word or Markdown?
  - id: getConversion
    intent: Pick up a long-running conversion
    question: My file conversion took over two minutes, how do I get the result?
  - id: uploadFile
    intent: Upload a document file
    question: How do I upload a Word document so an AI agent can edit it?
  - id: getFile
    intent: Get a file's metadata
    question: What format and size is one of my uploaded files?
  - id: deleteFile
    intent: Delete a file
    question: How do I remove a document I uploaded by mistake?
  phrasing_ops: 5
  slug: doconda-com-files-api
- baseURL: https://api.eu.doconda.com/v1
  baseurl_source: declared
  description: Be notified when a document is ready.
  name: doconda-com Webhooks API
  phrasing_intents:
  - id: createWebhookEndpoint
    intent: Register a webhook endpoint
    question: How do I get notified when a document is ready?
  - id: listWebhookEndpoints
    intent: List webhook endpoints
    question: Which webhook endpoints have I registered?
  - id: deleteWebhookEndpoint
    intent: Delete a webhook endpoint
    question: How do I stop receiving document events at a URL?
  phrasing_ops: 3
  slug: doconda-com-webhooks-api
artifact_total: 13
common:
- group: agent
  href: https://artifacts.apis.io/doconda-com/agentic-access/doconda-com-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/doconda-com-agentic-access.yml
- group: operate
  href: https://artifacts.apis.io/doconda-com/rate-limits/doconda-com-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/doconda-com-rate-limits.yml
- group: design
  href: https://artifacts.apis.io/doconda-com/rules/doconda-com-rules.yml
  title: ''
  type: Spectral
  url: rules/doconda-com-rules.yml
- group: design
  href: https://artifacts.apis.io/doconda-com/json-ld/doconda-com-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/doconda-com-context.jsonld
- group: design
  href: https://artifacts.apis.io/doconda-com/vocabulary/doconda-com-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/doconda-com-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/doconda-com/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/doconda-com/data-model/doconda-com-data-model.yml
  title: ''
  type: DataModel
  url: data-model/doconda-com-data-model.yml
- group: design
  href: https://artifacts.apis.io/doconda-com/conventions/doconda-com-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/doconda-com-conventions.yml
- group: design
  href: https://artifacts.apis.io/doconda-com/conventions/doconda-com-conventions.yml
  title: ''
  type: Conventions
  url: conventions/doconda-com-conventions.yml
- group: auth
  href: https://artifacts.apis.io/doconda-com/authentication/doconda-com-authentication.yml
  title: ''
  type: Authentication
  url: authentication/doconda-com-authentication.yml
- group: design
  href: https://artifacts.apis.io/doconda-com/lifecycle/doconda-com-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/doconda-com-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/doconda-com/errors/doconda-com-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/doconda-com-problem-types.yml
- group: design
  href: https://artifacts.apis.io/doconda-com/conformance/doconda-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/doconda-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/doconda-com/llms/doconda-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/doconda-com-llms.txt
- group: other
  href: https://artifacts.apis.io/doconda-com/a2a/doconda-com-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/doconda-com-a2a.yml
- group: build
  href: https://artifacts.apis.io/doconda-com/mcp/doconda-com-tool-crosswalk.yml
  title: ''
  type: ToolCrosswalk
  url: mcp/doconda-com-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/doconda-com/mcp/doconda-com-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/doconda-com-mcp.yml
- group: agent
  href: https://artifacts.apis.io/doconda-com/well-known/doconda-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/doconda-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/doconda-com/hosts/doconda-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/doconda-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/doconda-com/vendors/doconda-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/doconda-com-vendors.yml
- group: build
  href: https://artifacts.apis.io/doconda-com/packages/doconda-com-packages.yml
  title: ''
  type: Packages
  url: packages/doconda-com-packages.yml
- group: operate
  title: ''
  type: StatusPage
  url: https://doconda.com/status
- group: build
  title: ''
  type: SDKs
  url: https://www.npmjs.com/package/@doconda/sdk
- group: operate
  title: ''
  type: ChangeLog
  url: https://docs.doconda.com/changelog
- group: auth
  href: https://artifacts.apis.io/doconda-com/security/doconda-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/doconda-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://doconda.com/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.doconda.com/introduction
- group: docs
  title: ''
  type: APIReference
  url: https://docs.doconda.com/api-reference/introduction
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.doconda.com/quickstart
- group: operate
  title: ''
  type: Support
  url: https://doconda.com/contact
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/B-C-Software
- group: commercial
  title: ''
  type: Pricing
  url: https://docs.doconda.com/guides/account
- group: start
  title: ''
  type: SignUp
  url: https://doconda.com/app/login?mode=signup
- group: commercial
  title: ''
  type: TermsOfService
  url: https://doconda.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://doconda.com/privacy
- group: commercial
  href: https://artifacts.apis.io/doconda-com/terms/doconda-com-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/doconda-com-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/doconda-com/privacy/doconda-com-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/doconda-com-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/doconda-com/eligibility/doconda-com-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/doconda-com-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/doconda-com/ai-preferences/doconda-com-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/doconda-com-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/doconda-com/data-license/doconda-com-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/doconda-com-data-license.yml
- group: agent
  title: Agent Skills Index
  type: AgentSkills
  url: https://docs.doconda.com/.well-known/agent-skills/index.json
- group: agent
  title: Agent Skills Index
  type: AgentSkills
  url: https://docs.doconda.com/.well-known/skills/index.json
coverage:
  detail: the company serves an API surface but requires credentials before any description of it can be read
  evidence:
  - status: null
    url: https://docs.doconda.com/openapi.json
  - status: null
    url: https://docs.doconda.com/mcp
  - status: 401
    url: https://doconda.com/mcp
  - status: 401
    url: https://api.eu.doconda.com/mcp
  - status: 200
    url: https://doconda.com/
  reason: partner-login
  state: gated
created: '2026-10-30'
description: Doconda provides an API that generates, converts, and edits Word, PowerPoint, Excel, and PDF documents. Users can create documents from a single sentence or Markdown, convert between formats, and edit existing files via simple API calls. The service offers a free tier of up to 1,000 conversions per month and tiered pricing for higher volumes. It is hosted in the European Union, supports OAuth2 bearer token authentication, and includes webhook notifications for background processing.
image: https://doconda.com/og-en.png
jsonld:
- class_count: 65
  name: Doconda Com Context
  property_count: 120
  slug: doconda-com-context
layout: provider
mcp_servers:
- description: Remote MCP server at docs.doconda.com.
  name: doconda-com MCP Server
  slug: doconda-com-mcp-yml
modified: '2026-10-30'
name: doconda-com
nav: Providers
network: true
overview: 'doconda-com publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 5 APIs, including Dashboard API, Documents API, Editor API, and 2 more. Tagged areas include Document Generation, Conversion, Automation, and Artificial Intelligence.


  The doconda-com catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  doconda-com''s developer surface includes authentication, changelog, documentation, API reference, getting-started guide, support, pricing, and 35 more developer resources.'
random_paper: 12
rate_limits:
- limit_count: 1
  name: doconda-com Rate Limits
  slug: doconda-com-rate-limits
rules:
- authorship: generated
  effective_rule_count: 97
  extends:
  - spectral:oas
  name: doconda-com API Rules
  rule_count: 56
  severity_counts:
    error: 51
    hint: 0
    info: 1
    warn: 4
  slug: doconda-com-rules
score:
  band: strong
  composite: 54.8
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
    base: 55.14
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 54.78
  coverage:
    artifact_dirs: 42
    catalog_earned: 56.8
    catalog_earned_first_party: 8.0
    catalog_gap: 58.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 51.1
    contract_governance: 35.6
    contract_quality: 60.3
    developer_ergonomics: 57.4
    discoverability: 66.7
    operational_transparency: 57.1
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 54.8
  provenance:
    agentic_access: derived
    conformance: first-party
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 5
    mcp: first-party
    skills: unknown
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
screenshot: https://apis.io/screenshots/doconda-com/doconda-com-2026-11-03T130843.png
security:
- kind: authentication
  name: doconda-com Authentication
  slug: doconda-com-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: doconda-com Domain Security
  slug: doconda-com-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 1
skills:
- name: doconda-create-document
  slug: doconda-com-create-document
  url: https://artifacts.apis.io/doconda-com/skills/doconda-com-create-document.md
slug: doconda-com
tags:
- Document Generation
- Conversion
- Automation
- Artificial Intelligence
website: https://doconda.com/
---
