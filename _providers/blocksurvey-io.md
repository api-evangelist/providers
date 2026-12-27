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
    error_semantics: documented
    event_surface_described: verified
    idempotency: documented
    markdown_negotiation: true
    mcp_registry_listing: hosted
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
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 53.9
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 12
  human_in_the_loop: 0
  name: BlockSurvey Agentic Access
  operation_count: 24
  slug: blocksurvey-io-agentic-access
  summary_line: 24 operations · 12 acting
api_count: 11
apis:
- description: Remote Model Context Protocol server (streamable HTTP, OAuth 2.0 with dynamic client registration) that lets AI assistants such as Claude and ChatGPT create surveys, add, edit, delete and reorder ques
  name: BlockSurvey MCP Server
  slug: blocksurvey-mcp-server
- baseURL: https://api3.blocksurvey.io
  baseurl_source: declared
  description: The Contact API from BlockSurvey, for contact.
  name: BlockSurvey Contact API
  slug: blocksurvey-io-contact-api
- baseURL: https://mcp.blocksurvey.io/mcp
  baseurl_source: declared
  description: The Contacts API from BlockSurvey, for contacts.
  name: BlockSurvey Contacts API
  slug: blocksurvey-io-contacts-api
- baseURL: https://mcp.blocksurvey.io/mcp
  baseurl_source: declared
  description: The Hooks API from BlockSurvey, for hooks.
  name: BlockSurvey Hooks API
  slug: blocksurvey-io-hooks-api
- baseURL: https://mcp.blocksurvey.io/mcp
  baseurl_source: declared
  description: The Lists API from BlockSurvey, for lists.
  name: BlockSurvey Lists API
  slug: blocksurvey-io-lists-api
- baseURL: https://mcp.blocksurvey.io/mcp
  baseurl_source: declared
  description: The Me API from BlockSurvey, for me.
  name: BlockSurvey Me API
  slug: blocksurvey-io-me-api
- baseURL: https://mcp.blocksurvey.io/mcp
  baseurl_source: declared
  description: The Oauth API from BlockSurvey, for oauth.
  name: BlockSurvey OAuth API
  slug: blocksurvey-io-oauth-api
- baseURL: https://mcp.blocksurvey.io/mcp
  baseurl_source: declared
  description: The Responses API from BlockSurvey, for responses.
  name: BlockSurvey Responses API
  slug: blocksurvey-io-responses-api
- baseURL: https://api3.blocksurvey.io
  baseurl_source: declared
  description: The Survey API from BlockSurvey, for survey.
  name: BlockSurvey Survey API
  slug: blocksurvey-io-survey-api
- baseURL: https://mcp.blocksurvey.io/mcp
  baseurl_source: declared
  description: The Surveys API from BlockSurvey, for surveys.
  name: BlockSurvey Surveys API
  slug: blocksurvey-io-surveys-api
- baseURL: https://mcp.blocksurvey.io/mcp
  baseurl_source: declared
  description: The Workspaces API from BlockSurvey, for workspaces.
  name: BlockSurvey Workspaces API
  slug: blocksurvey-io-workspaces-api
artifact_total: 36
asyncapis:
- description: ''
  name: Blocksurvey Io Webhooks
  slug: blocksurvey-io-webhooks
common:
- group: auth
  href: https://artifacts.apis.io/blocksurvey-io/well-known/blocksurvey-io-help-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/blocksurvey-io-help-security.txt
- group: operate
  title: ''
  type: StatusPage
  url: https://blocksurvey.io/status
- group: design
  href: https://artifacts.apis.io/blocksurvey-io/asyncapi/blocksurvey-io-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/blocksurvey-io-webhooks.yml
- group: agent
  href: https://artifacts.apis.io/blocksurvey-io/agentic-access/blocksurvey-io-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/blocksurvey-io-agentic-access.yml
- group: operate
  href: https://artifacts.apis.io/blocksurvey-io/rate-limits/blocksurvey-io-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/blocksurvey-io-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/blocksurvey-io/plans/blocksurvey-io-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/blocksurvey-io-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/blocksurvey-io/rules/blocksurvey-io-rules.yml
  title: ''
  type: Spectral
  url: rules/blocksurvey-io-rules.yml
- group: design
  href: https://artifacts.apis.io/blocksurvey-io/json-ld/blocksurvey-io-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/blocksurvey-io-context.jsonld
- group: design
  href: https://artifacts.apis.io/blocksurvey-io/vocabulary/blocksurvey-io-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/blocksurvey-io-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/blocksurvey-io/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/blocksurvey-io/data-model/blocksurvey-io-data-model.yml
  title: ''
  type: DataModel
  url: data-model/blocksurvey-io-data-model.yml
- group: operate
  href: https://artifacts.apis.io/blocksurvey-io/changelog/blocksurvey-io-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/blocksurvey-io-changelog.yml
- group: design
  href: https://artifacts.apis.io/blocksurvey-io/conventions/blocksurvey-io-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/blocksurvey-io-conventions.yml
- group: design
  href: https://artifacts.apis.io/blocksurvey-io/conventions/blocksurvey-io-conventions.yml
  title: ''
  type: Conventions
  url: conventions/blocksurvey-io-conventions.yml
- group: auth
  title: ''
  type: Compliance
  url: https://blocksurvey.io/trust-center
- group: auth
  href: https://artifacts.apis.io/blocksurvey-io/security/blocksurvey-io-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/blocksurvey-io-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/blocksurvey-io/authentication/blocksurvey-io-authentication.yml
  title: ''
  type: Authentication
  url: authentication/blocksurvey-io-authentication.yml
- group: design
  href: https://artifacts.apis.io/blocksurvey-io/lifecycle/blocksurvey-io-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/blocksurvey-io-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/blocksurvey-io/errors/blocksurvey-io-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/blocksurvey-io-problem-types.yml
- group: design
  href: https://artifacts.apis.io/blocksurvey-io/conformance/blocksurvey-io-conformance.yml
  title: ''
  type: Conformance
  url: conformance/blocksurvey-io-conformance.yml
- group: agent
  href: https://artifacts.apis.io/blocksurvey-io/llms/blocksurvey-io-rest-api-docs-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/blocksurvey-io-rest-api-docs-llms.txt
- group: agent
  href: https://artifacts.apis.io/blocksurvey-io/llms/blocksurvey-io-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/blocksurvey-io-llms.txt
- group: agent
  href: https://artifacts.apis.io/blocksurvey-io/llms/blocksurvey-io-help-center-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/blocksurvey-io-help-center-llms.txt
- group: build
  href: https://artifacts.apis.io/blocksurvey-io/mcp/blocksurvey-io-tool-crosswalk.yml
  title: ''
  type: X-ToolCrosswalk
  url: mcp/blocksurvey-io-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/blocksurvey-io/mcp/blocksurvey-io-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/blocksurvey-io-mcp.yml
- group: agent
  href: https://artifacts.apis.io/blocksurvey-io/well-known/blocksurvey-io-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/blocksurvey-io-well-known.yml
- group: other
  href: https://artifacts.apis.io/blocksurvey-io/hosts/blocksurvey-io-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/blocksurvey-io-hosts.yml
- group: build
  href: https://artifacts.apis.io/blocksurvey-io/integrations/blocksurvey-io-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/blocksurvey-io-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/blocksurvey-io/vendors/blocksurvey-io-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/blocksurvey-io-vendors.yml
- group: build
  href: https://artifacts.apis.io/blocksurvey-io/packages/blocksurvey-io-packages.yml
  title: ''
  type: SDKs
  url: packages/blocksurvey-io-packages.yml
- group: build
  href: https://artifacts.apis.io/blocksurvey-io/packages/blocksurvey-io-packages.yml
  title: ''
  type: Packages
  url: packages/blocksurvey-io-packages.yml
- group: start
  title: ''
  type: GettingStarted
  url: https://blocksurvey.io/getting-started
- group: auth
  href: https://artifacts.apis.io/blocksurvey-io/security/blocksurvey-io-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/blocksurvey-io-domain-security.yml
- group: docs
  title: ''
  type: APIReference
  url: https://documents.blocksurvey.io/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://documents.blocksurvey.io/
- group: company
  title: ''
  type: Website
  url: https://blocksurvey.io/
- group: docs
  title: ''
  type: Documentation
  url: https://help.blocksurvey.io/en/
- group: operate
  title: ''
  type: Support
  url: https://help.blocksurvey.io/en/
- group: company
  title: ''
  type: Blog
  url: https://blocksurvey.io/blog
- group: operate
  title: ''
  type: ChangeLog
  url: https://blocksurvey.io/release-notes
- group: commercial
  title: ''
  type: Pricing
  url: https://blocksurvey.io/pricing
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://blocksurvey.io/privacy-policy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://blocksurvey.io/terms-conditions
- group: auth
  title: ''
  type: TrustCenter
  url: https://blocksurvey.io/trust-center
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/blocksurvey
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/blocksurvey/
- group: other
  title: ''
  type: X
  url: https://x.com/blocksurvey
- group: auth
  title: ''
  type: SecurityPolicy
  url: https://blocksurvey.io/security-policy
- group: build
  title: ''
  type: Integrations
  url: https://blocksurvey.io/integrations
- group: other
  title: ''
  type: Subprocessors
  url: https://blocksurvey.io/dpa
- group: other
  title: ''
  type: DataResidency
  url: https://blocksurvey.io/trust-center
- group: other
  title: ''
  type: DataSubjectRequest
  url: https://blocksurvey.io/privacy-policy
- group: operate
  title: ''
  type: IncidentNotification
  url: https://blocksurvey.io/dpa
created: '2026-12-24'
description: BlockSurvey is a privacy-first, end-to-end encrypted survey and form platform founded in 2019. Responses are encrypted in the respondent's browser with zero-knowledge keys, and the product adds AI survey creation, conversational AI surveys and AI analysis. For developers it runs a remote MCP server (https://mcp.blocksurvey.io/mcp, OAuth) that lets AI assistants create, edit and publish surveys, an OAuth 2.0 Integrations API used by its Zapier, Make and n8n connectors to list workspaces, surveys and contact lists, subscribe REST hooks for new survey responses and add or update contacts, and per-survey outbound webhooks.
image: https://blocksurvey.io/assets/images/logo/blocksurvey-apple-touch-icon-180.png
json_schemas:
- name: GetV1SurveyCutOffDateResponse
  property_count: 2
  slug: blocksurvey-io-get-v1-survey-cut-off-date-response
- name: GetV1SurveyLimitMaximumResponseCountResponse
  property_count: 2
  slug: blocksurvey-io-get-v1-survey-limit-maximum-response-count-response
- name: PostContactCreateContactRequest
  property_count: 6
  slug: blocksurvey-io-post-contact-create-contact-request
- name: PostContactGetContactRequest
  property_count: 5
  slug: blocksurvey-io-post-contact-get-contact-request
- name: PostContactGetContactResponse
  property_count: 7
  slug: blocksurvey-io-post-contact-get-contact-response
- name: PostContactsRequest
  property_count: 4
  slug: blocksurvey-io-post-contacts-request
- name: PostContactsResponse
  property_count: 4
  slug: blocksurvey-io-post-contacts-response
- name: PostHooksResponsesRequest
  property_count: 4
  slug: blocksurvey-io-post-hooks-responses-request
- name: PostHooksResponsesResponse
  property_count: 3
  slug: blocksurvey-io-post-hooks-responses-response
- name: PostPlatformOauthTokenRequest
  property_count: 7
  slug: blocksurvey-io-post-platform-oauth-token-request
- name: PostPlatformOauthTokenResponse
  property_count: 4
  slug: blocksurvey-io-post-platform-oauth-token-response
- name: PutContactUpdateContactRequest
  property_count: 7
  slug: blocksurvey-io-put-contact-update-contact-request
jsonld:
- class_count: 15
  name: Blocksurvey Io Context
  property_count: 15
  slug: blocksurvey-io-context
layout: provider
mcp_servers:
- description: Create, edit and publish surveys in your BlockSurvey team workspace.
  name: BlockSurvey MCP
  slug: io-blocksurvey-blocksurvey
modified: '2026-12-24'
name: BlockSurvey
nav: Providers
network: true
overview: 'BlockSurvey is listed with 11 APIs on the [APIs.io](https://apis.io/) network, including Contact API, Contacts API, Hooks API, and 8 more. Tagged areas include Company, Surveys, Forms, Encryption, and Privacy.


  The BlockSurvey catalog on APIs.io includes 1 event-driven AsyncAPI specification, 1 JSON-LD context, and 1 Spectral governance ruleset.


  BlockSurvey''s developer surface includes changelog, authentication, getting-started guide, API reference, documentation, support, engineering blog, and 46 more developer resources.'
plans:
- name: BlockSurvey Plans Pricing
  plan_count: 5
  slug: blocksurvey-io-plans-pricing
random_paper: 30
rate_limits:
- limit_count: 1
  name: BlockSurvey Rate Limits
  slug: blocksurvey-io-rate-limits
rules:
- authorship: generated
  effective_rule_count: 86
  extends:
  - spectral:oas
  name: BlockSurvey API Rules
  rule_count: 45
  severity_counts:
    error: 42
    hint: 0
    info: 2
    warn: 1
  slug: blocksurvey-io-rules
score:
  band: strong
  composite: 59.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 4.15
      facet: regulatory
      mean: 15.1
      score: 42.8
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 56.33
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 59.78
  coverage:
    artifact_dirs: 27
    catalog_earned: 85.8
    catalog_earned_first_party: 20.0
    catalog_gap: 29.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 63.8
    contract_governance: 35.6
    contract_quality: 33.7
    developer_ergonomics: 64.5
    discoverability: 90.0
    operational_transparency: 69.0
  provenance:
    agentic_access: derived
    conformance: first-party
    contracts:
      callable: 100.0
      derived: 12
      marker_coverage: 100.0
      total: 12
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    jurisdictions:
    - jurisdiction: EU
      standard: gdpr
    - jurisdiction: US
      standard: ccpa
    - jurisdiction: US
      standard: ferpa
    - jurisdiction: US
      standard: hipaa
    jurisdictions_satisfied: 2
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 42.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: true
    score: 0.0
security:
- kind: authentication
  name: BlockSurvey Authentication
  slug: blocksurvey-io-authentication
  summary_line: 3 schemes
- kind: domain-security
  name: BlockSurvey Domain Security
  slug: blocksurvey-io-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: trust-center
  name: BlockSurvey Trust Center
  slug: blocksurvey-io-trust-center
  summary_line: SOC 2 Type II, ISO/IEC 27001:2022, HIPAA (BAA on Team plan and up), GDPR, CCPA, FERPA (third-party audit)
skill_count: 3
skills:
- name: manage-audience-contacts
  slug: blocksurvey-io-manage-audience-contacts
  url: https://artifacts.apis.io/blocksurvey-io/skills/blocksurvey-io-manage-audience-contacts.md
- name: schedule-survey-window
  slug: blocksurvey-io-schedule-survey-window
  url: https://artifacts.apis.io/blocksurvey-io/skills/blocksurvey-io-schedule-survey-window.md
- name: subscribe-survey-responses
  slug: blocksurvey-io-subscribe-survey-responses
  url: https://artifacts.apis.io/blocksurvey-io/skills/blocksurvey-io-subscribe-survey-responses.md
slug: blocksurvey-io
tags:
- Company
- Surveys
- Forms
- Encryption
- Privacy
- Market Research
- MCP
- Webhook
- Artificial Intelligence
website: https://blocksurvey.io/
---
