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
    consent_identity: signal
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: verified
    event_surface_described: verified
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: hosted
    mcp_server: verified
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
    rate_limit_signal: verified
    ratelimit_headers_declared: partial
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 63.2
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 26
  human_in_the_loop: 1
  name: Clipform Agentic Access
  operation_count: 41
  slug: clipform-io-agentic-access
  summary_line: 41 operations · 26 acting · 1 human-in-the-loop
api_count: 2
apis:
- baseURL: https://api.clipform.io/v1
  baseurl_source: declared
  description: Read funnel analytics, submissions, and results for a form.
  name: Clipform Analytics API
  slug: clipform-io-analytics-api
- baseURL: https://api.clipform.io/v1
  baseurl_source: declared
  conformant_ops: 1
  description: Verify the caller identity, workspace, and plan.
  name: Clipform Authentication API
  slug: clipform-io-authentication-api
- baseURL: https://api.clipform.io/v1
  baseurl_source: declared
  description: Create and manage re-pointable links whose target form can be swapped without changing the printed or embedded URL.
  name: Clipform Dynamic Links API
  slug: clipform-io-dynamic-links-api
- baseURL: https://api.clipform.io/v1
  baseurl_source: declared
  description: Create, read, update, and delete forms.
  name: Clipform Forms API
  slug: clipform-io-forms-api
- baseURL: https://api.clipform.io/v1
  baseurl_source: declared
  description: The connect lane an installed app uses on a user's behalf - identify the workspace, list its forms, and subscribe to form completions. Used by the Clipform apps for Zapier, Make and n8n.
  name: Clipform Integrations API
  slug: clipform-io-integrations-api
- baseURL: https://api.clipform.io/v1
  baseurl_source: declared
  description: Attach and manage the video or image media on a node.
  name: Clipform Node Media API
  slug: clipform-io-node-media-api
- baseURL: https://api.clipform.io/v1
  baseurl_source: declared
  description: Add, edit, and remove the nodes inside a form, including routing logic.
  name: Clipform Nodes API
  slug: clipform-io-nodes-api
- baseURL: https://api.clipform.io/v1
  baseurl_source: declared
  description: Organise forms with workspace tags.
  name: Clipform Tags API
  slug: clipform-io-tags-api
- baseURL: https://api.clipform.io/v1
  baseurl_source: declared
  description: Create and manage tracked share links with click-through analytics.
  name: Clipform Tracked Links API
  slug: clipform-io-tracked-links-api
- baseURL: https://api.clipform.io/v1
  baseurl_source: declared
  description: The form.completed event Clipform POSTs to your endpoint when a respondent completes a form.
  name: Clipform Webhooks API
  slug: clipform-io-webhooks-api
artifact_total: 33
asyncapis:
- description: ''
  name: Clipform Io Webhooks
  slug: clipform-io-webhooks
common:
- group: other
  href: https://artifacts.apis.io/clipform-io/capabilities/clipform-io-capability-edges.yml
  title: Clipform Business Capability Map
  type: CapabilityMap
  url: capabilities/clipform-io-capability-edges.yml
- group: agent
  title: ''
  type: MCPServer
  url: https://mcp.clipform.io
- group: agent
  href: https://artifacts.apis.io/clipform-io/agentic-access/clipform-io-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/clipform-io-agentic-access.yml
- group: operate
  href: https://artifacts.apis.io/clipform-io/rate-limits/clipform-io-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/clipform-io-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/clipform-io/plans/clipform-io-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/clipform-io-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/clipform-io/rules/clipform-io-rules.yml
  title: ''
  type: Spectral
  url: rules/clipform-io-rules.yml
- group: design
  href: https://artifacts.apis.io/clipform-io/json-ld/clipform-io-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/clipform-io-context.jsonld
- group: design
  href: https://artifacts.apis.io/clipform-io/vocabulary/clipform-io-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/clipform-io-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/clipform-io/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/clipform-io/asyncapi/clipform-io-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/clipform-io-webhooks.yml
- group: design
  href: https://artifacts.apis.io/clipform-io/data-model/clipform-io-data-model.yml
  title: ''
  type: DataModel
  url: data-model/clipform-io-data-model.yml
- group: design
  href: https://artifacts.apis.io/clipform-io/components/clipform-io-components.yml
  title: ''
  type: Components
  url: components/clipform-io-components.yml
- group: operate
  href: https://artifacts.apis.io/clipform-io/changelog/clipform-io-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/clipform-io-changelog.yml
- group: design
  href: https://artifacts.apis.io/clipform-io/conventions/clipform-io-conventions.yml
  title: ''
  type: Conventions
  url: conventions/clipform-io-conventions.yml
- group: auth
  title: ''
  type: Security
  url: https://clipform.io/docs/security/disclosure
- group: operate
  href: https://artifacts.apis.io/clipform-io/lifecycle/clipform-io-lifecycle.yml
  title: ''
  type: Deprecation
  url: lifecycle/clipform-io-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/clipform-io/lifecycle/clipform-io-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/clipform-io-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/clipform-io/errors/clipform-io-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/clipform-io-problem-types.yml
- group: design
  href: https://artifacts.apis.io/clipform-io/conformance/clipform-io-conformance.yml
  title: ''
  type: Conformance
  url: conformance/clipform-io-conformance.yml
- group: other
  href: https://artifacts.apis.io/clipform-io/overlays/clipform-io-openapi-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/clipform-io-openapi-overlay.yaml
- group: agent
  href: https://artifacts.apis.io/clipform-io/llms/clipform-io-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/clipform-io-llms.txt
- group: build
  href: https://artifacts.apis.io/clipform-io/mcp/clipform-io-tool-crosswalk.yml
  title: ''
  type: ToolCrosswalk
  url: mcp/clipform-io-tool-crosswalk.yml
- group: auth
  href: https://artifacts.apis.io/clipform-io/well-known/clipform-io-mcp-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/clipform-io-mcp-security.txt
- group: auth
  href: https://artifacts.apis.io/clipform-io/well-known/clipform-io-clipform-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/clipform-io-clipform-security.txt
- group: auth
  href: https://artifacts.apis.io/clipform-io/well-known/clipform-io-api-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/clipform-io-api-security.txt
- group: agent
  href: https://artifacts.apis.io/clipform-io/well-known/clipform-io-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/clipform-io-well-known.yml
- group: other
  href: https://artifacts.apis.io/clipform-io/hosts/clipform-io-hosts.yml
  title: ''
  type: Hosts
  url: hosts/clipform-io-hosts.yml
- group: build
  href: https://artifacts.apis.io/clipform-io/integrations/clipform-io-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/clipform-io-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/clipform-io/vendors/clipform-io-vendors.yml
  title: ''
  type: Vendors
  url: vendors/clipform-io-vendors.yml
- group: build
  href: https://artifacts.apis.io/clipform-io/packages/clipform-io-packages.yml
  title: ''
  type: SDKs
  url: packages/clipform-io-packages.yml
- group: build
  href: https://artifacts.apis.io/clipform-io/packages/clipform-io-packages.yml
  title: ''
  type: Packages
  url: packages/clipform-io-packages.yml
- group: docs
  title: ''
  type: APIReference
  url: https://www.clipform.io/llms.txt
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/Clipform
- group: auth
  href: https://artifacts.apis.io/clipform-io/scopes/clipform-io-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/clipform-io-scopes.yml
- group: auth
  href: https://artifacts.apis.io/clipform-io/authentication/clipform-io-authentication.yml
  title: ''
  type: Authentication
  url: authentication/clipform-io-authentication.yml
- group: auth
  href: https://artifacts.apis.io/clipform-io/security/clipform-io-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/clipform-io-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/clipform-io/security/clipform-io-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/clipform-io-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://clipform.io/
- group: docs
  title: ''
  type: Documentation
  url: https://www.clipform.io/docs/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://www.clipform.io/docs/api/
- group: start
  title: ''
  type: GettingStarted
  url: https://www.clipform.io/docs/help/getting-started
- group: operate
  title: ''
  type: HelpCenter
  url: https://www.clipform.io/docs/help/
- group: operate
  title: ''
  type: Support
  url: https://www.clipform.io/contact/
- group: company
  title: ''
  type: Blog
  url: https://www.clipform.io/blog/
- group: commercial
  title: ''
  type: Pricing
  url: https://www.clipform.io/pricing/
- group: operate
  title: ''
  type: ChangeLog
  url: https://www.clipform.io/docs/help/whats-new
- group: design
  title: ''
  type: Webhooks
  url: https://www.clipform.io/docs/api/webhooks/
- group: build
  title: ''
  type: Integrations
  url: https://www.clipform.io/integrations/
- group: company
  title: ''
  type: About
  url: https://www.clipform.io/about/
- group: start
  title: ''
  type: SignUp
  url: https://app.clipform.io/try
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.clipform.io/terms/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.clipform.io/privacy/
- group: commercial
  href: https://artifacts.apis.io/clipform-io/terms/clipform-io-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/clipform-io-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/clipform-io/privacy/clipform-io-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/clipform-io-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/clipform-io/eligibility/clipform-io-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/clipform-io-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/clipform-io/data-license/clipform-io-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/clipform-io-data-license.yml
created: '2026-11-04'
description: 'Clipform is a video-first form builder: forms where each step can lead with a short video and respondents reply with text, audio, or their own video recording, used for surveys, quizzes, signups, applications, lead capture and feedback. Forms are shared by link or embedded, with built-in analytics and transcripts. Developers get a REST API (base URL https://api.clipform.io/v1, Bearer API keys, available on every plan including free), form-completed webhooks with signature verification, and a documented MCP server.'
image: https://www.clipform.io/apple-touch-icon.png
json_schemas:
- name: DynamicLink
  property_count: 8
  slug: clipform-io-dynamic-link
- name: FormLink
  property_count: 9
  slug: clipform-io-form-link
- name: FormSummary
  property_count: 11
  slug: clipform-io-form-summary
- name: FormVariable
  property_count: 5
  slug: clipform-io-form-variable
- name: FormWithNodes
  property_count: 8
  slug: clipform-io-form-with-nodes
- name: NodeInput
  property_count: 7
  slug: clipform-io-node-input
- name: NodeMedia
  property_count: 14
  slug: clipform-io-node-media
- name: TagList
  property_count: 1
  slug: clipform-io-tag-list
jsonld:
- class_count: 21
  name: Clipform Io Context
  property_count: 83
  slug: clipform-io-context
layout: provider
mcp_servers:
- description: ''
  name: Clipform MCP Server
  slug: https-mcp-clipform-io
modified: '2026-11-04'
name: Clipform
nav: Providers
network: true
overview: 'Clipform publishes 2 API contracts, indexed on the [APIs.io](https://apis.io/) network as 10 APIs, including Analytics API, Authentication API, Dynamic Links API, and 7 more. Tagged areas include Company, Forms, Form Builder, Video, and Surveys.


  The Clipform catalog on APIs.io includes 1 event-driven AsyncAPI specification, 1 JSON-LD context, and 1 Spectral governance ruleset.


  Clipform''s developer surface includes changelog, API reference, authentication, documentation, getting-started guide, support, engineering blog, and 49 more developer resources.'
plans:
- name: Clipform Plans Pricing
  plan_count: 2
  slug: clipform-io-plans-pricing
random_paper: 1
rate_limits:
- limit_count: 1
  name: Clipform Rate Limits
  slug: clipform-io-rate-limits
rules:
- authorship: generated
  effective_rule_count: 109
  extends:
  - spectral:oas
  name: Clipform API Rules
  rule_count: 68
  severity_counts:
    error: 56
    hint: 0
    info: 4
    warn: 8
  slug: clipform-io-rules
scopes:
- name: Clipform Scopes
  scope_count: 3
  slug: clipform-io-scopes
  summary_line: 3 scopes · authorizationCode
score:
  band: exemplar
  composite: 69.2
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
    base: 66.12
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 69.18
  coverage:
    artifact_dirs: 38
    catalog_earned: 78.8
    catalog_earned_first_party: 16.0
    catalog_gap: 36.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 66.0
    contract_governance: 35.6
    contract_quality: 76.8
    developer_ergonomics: 64.5
    discoverability: 85.0
    operational_transparency: 61.9
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 69.2
  provenance:
    agentic_access: derived
    conformance: first-party
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 10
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
security:
- kind: authentication
  name: Clipform Authentication
  slug: clipform-io-authentication
  summary_line: http/oauth2 · 2 schemes
- kind: domain-security
  name: Clipform Domain Security
  slug: clipform-io-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Clipform Vulnerability Disclosure
  slug: clipform-io-vulnerability-disclosure
  summary_line: security.txt · contact published
skill_count: 4
skills:
- name: build-a-video-form
  slug: clipform-io-build-a-video-form
  url: https://artifacts.apis.io/clipform-io/skills/clipform-io-build-a-video-form.md
- name: read-form-responses
  slug: clipform-io-read-form-responses
  url: https://artifacts.apis.io/clipform-io/skills/clipform-io-read-form-responses.md
- name: share-a-form-with-tracked-links
  slug: clipform-io-share-a-form-with-tracked-links
  url: https://artifacts.apis.io/clipform-io/skills/clipform-io-share-a-form-with-tracked-links.md
- name: subscribe-to-form-completions
  slug: clipform-io-subscribe-to-form-completions
  url: https://artifacts.apis.io/clipform-io/skills/clipform-io-subscribe-to-form-completions.md
slug: clipform-io
tags:
- Company
- Forms
- Form Builder
- Video
- Surveys
- Webhook
- MCP
- Lead Capture
website: https://clipform.io/
---
