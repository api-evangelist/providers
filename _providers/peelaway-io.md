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
  trial: false
  try_now: true
agent_readiness:
  band: agent-native
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: bearer
    cli: na
    consent_identity: signal
    delegated_identity: documented
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: documented
    error_semantics: documented
    event_surface_described: verified
    idempotency: verified
    markdown_negotiation: true
    mcp_registry_listing: na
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
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 52.2
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 27
  human_in_the_loop: 8
  name: Peelaway Agentic Access
  operation_count: 51
  slug: peelaway-io-agentic-access
  summary_line: 51 operations · 27 acting · 8 human-in-the-loop
api_count: 1
apis:
- description: Remote Streamable HTTP MCP server exposing Peelaway image editing to AI assistants (edit_image, get_job_status, get_job_result, share_image). OAuth 2.1 with discovery-driven protected-resource metadat
  name: Peelaway MCP Server
  slug: peelaway-mcp-server
- baseURL: https://api.peelaway.io
  baseurl_source: declared
  description: The Account API from Peelaway, for account.
  name: Peelaway Account API
  slug: peelaway-io-account-api
- baseURL: https://api.peelaway.io
  baseurl_source: declared
  description: The Auth API from Peelaway, for auth.
  name: Peelaway Auth API
  slug: peelaway-io-auth-api
- baseURL: https://api.peelaway.io
  baseurl_source: declared
  description: The Billing API from Peelaway, for billing.
  name: Peelaway Billing API
  slug: peelaway-io-billing-api
- baseURL: https://api.peelaway.io
  baseurl_source: declared
  description: The Dashboard API from Peelaway, for dashboard.
  name: Peelaway Dashboard API
  slug: peelaway-io-dashboard-api
- baseURL: https://api.peelaway.io
  baseurl_source: declared
  description: The Drafts API from Peelaway, for drafts.
  name: Peelaway Drafts API
  slug: peelaway-io-drafts-api
- baseURL: https://api.peelaway.io
  baseurl_source: declared
  description: The Keys API from Peelaway, for keys.
  name: Peelaway Keys API
  slug: peelaway-io-keys-api
- baseURL: https://api.peelaway.io
  baseurl_source: declared
  description: The Mcp API from Peelaway, for mcp.
  name: Peelaway MCP API
  slug: peelaway-io-mcp-api
- baseURL: https://api.peelaway.io
  baseurl_source: declared
  description: The Measurement API from Peelaway, for measurement.
  name: Peelaway Measurement API
  slug: peelaway-io-measurement-api
- baseURL: https://api.peelaway.io
  baseurl_source: declared
  description: The Process API from Peelaway, for process.
  name: Peelaway Process API
  slug: peelaway-io-process-api
- baseURL: https://api.peelaway.io
  baseurl_source: declared
  description: The Profile API from Peelaway, for profile.
  name: Peelaway Profile API
  slug: peelaway-io-profile-api
- baseURL: https://api.peelaway.io
  baseurl_source: declared
  description: The Profiles API from Peelaway, for profiles.
  name: Peelaway Profiles API
  slug: peelaway-io-profiles-api
- baseURL: https://api.peelaway.io
  baseurl_source: declared
  description: The Safety API from Peelaway, for safety.
  name: Peelaway Safety API
  slug: peelaway-io-safety-api
- baseURL: https://api.peelaway.io
  baseurl_source: declared
  description: The Shares API from Peelaway, for shares.
  name: Peelaway Shares API
  slug: peelaway-io-shares-api
- baseURL: https://api.peelaway.io
  baseurl_source: declared
  description: The Style Catalog API from Peelaway, for style catalog.
  name: Peelaway Style Catalog API
  slug: peelaway-io-style-catalog-api
- baseURL: https://api.peelaway.io
  baseurl_source: declared
  description: The Webhooks API from Peelaway, for webhooks.
  name: Peelaway Webhooks API
  slug: peelaway-io-webhooks-api
artifact_total: 34
asyncapis:
- description: ''
  name: Peelaway Io Webhooks
  slug: peelaway-io-webhooks
common:
- group: agent
  href: https://artifacts.apis.io/peelaway-io/agentic-access/peelaway-io-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/peelaway-io-agentic-access.yml
- group: operate
  href: https://artifacts.apis.io/peelaway-io/rate-limits/peelaway-io-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/peelaway-io-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/peelaway-io/plans/peelaway-io-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/peelaway-io-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/peelaway-io/rules/peelaway-io-rules.yml
  title: ''
  type: Spectral
  url: rules/peelaway-io-rules.yml
- group: design
  href: https://artifacts.apis.io/peelaway-io/json-ld/peelaway-io-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/peelaway-io-context.jsonld
- group: design
  href: https://artifacts.apis.io/peelaway-io/vocabulary/peelaway-io-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/peelaway-io-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/peelaway-io/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/peelaway-io/asyncapi/peelaway-io-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/peelaway-io-webhooks.yml
- group: design
  href: https://artifacts.apis.io/peelaway-io/data-model/peelaway-io-data-model.yml
  title: ''
  type: DataModel
  url: data-model/peelaway-io-data-model.yml
- group: operate
  href: https://artifacts.apis.io/peelaway-io/changelog/peelaway-io-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/peelaway-io-changelog.yml
- group: design
  href: https://artifacts.apis.io/peelaway-io/conventions/peelaway-io-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/peelaway-io-conventions.yml
- group: design
  href: https://artifacts.apis.io/peelaway-io/conventions/peelaway-io-conventions.yml
  title: ''
  type: Conventions
  url: conventions/peelaway-io-conventions.yml
- group: design
  href: https://artifacts.apis.io/peelaway-io/errors/peelaway-io-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/peelaway-io-problem-types.yml
- group: design
  href: https://artifacts.apis.io/peelaway-io/conformance/peelaway-io-conformance.yml
  title: ''
  type: Conformance
  url: conformance/peelaway-io-conformance.yml
- group: other
  href: https://artifacts.apis.io/peelaway-io/overlays/peelaway-io-openapi-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/peelaway-io-openapi-overlay.yaml
- group: agent
  href: https://artifacts.apis.io/peelaway-io/llms/peelaway-io-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/peelaway-io-llms.txt
- group: agent
  href: https://artifacts.apis.io/peelaway-io/llms/peelaway-io-api-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/peelaway-io-api-llms.txt
- group: build
  href: https://artifacts.apis.io/peelaway-io/mcp/peelaway-io-tool-crosswalk.yml
  title: ''
  type: X-ToolCrosswalk
  url: mcp/peelaway-io-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/peelaway-io/mcp/peelaway-io-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/peelaway-io-mcp.yml
- group: agent
  href: https://artifacts.apis.io/peelaway-io/well-known/peelaway-io-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/peelaway-io-well-known.yml
- group: other
  href: https://artifacts.apis.io/peelaway-io/hosts/peelaway-io-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/peelaway-io-hosts.yml
- group: build
  href: https://artifacts.apis.io/peelaway-io/integrations/peelaway-io-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/peelaway-io-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/peelaway-io/vendors/peelaway-io-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/peelaway-io-vendors.yml
- group: auth
  href: https://artifacts.apis.io/peelaway-io/scopes/peelaway-io-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/peelaway-io-scopes.yml
- group: auth
  href: https://artifacts.apis.io/peelaway-io/authentication/peelaway-io-authentication.yml
  title: ''
  type: Authentication
  url: authentication/peelaway-io-authentication.yml
- group: company
  title: ''
  type: Website
  url: https://peelaway.io/
- group: auth
  href: https://artifacts.apis.io/peelaway-io/security/peelaway-io-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/peelaway-io-domain-security.yml
- group: docs
  title: ''
  type: Documentation
  url: https://peelaway.io/docs
- group: start
  title: ''
  type: DeveloperPortal
  url: https://peelaway.io/solutions/developers
- group: docs
  title: ''
  type: APIReference
  url: https://api.peelaway.io/openapi.json
- group: start
  title: ''
  type: GettingStarted
  url: https://peelaway.io/guides/asynchronous-image-editing-api
- group: operate
  title: ''
  type: ChangeLog
  url: https://peelaway.io/changelog
- group: commercial
  title: ''
  type: Pricing
  url: https://peelaway.io/plans
- group: commercial
  title: ''
  type: TermsOfService
  url: https://peelaway.io/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://peelaway.io/privacy
- group: operate
  title: ''
  type: Contact
  url: mailto:contact@peelaway.io
- group: agent
  title: ''
  type: X-AgentSkillDocument
  url: https://api.peelaway.io/SKILL.md
- group: other
  title: ''
  type: Subprocessors
  url: https://peelaway.io/privacy
- group: other
  title: ''
  type: DataSubjectRequest
  url: https://peelaway.io/privacy
created: '2026-12-25'
description: Peelaway is an AI image generation and editing product that turns photos into paintings, illustrations and posters through a curated style gallery, and turns a photo or idea into short clips with ambient sound (Moments). For developers it publishes the Peelaway Image API, an asynchronous REST contract at api.peelaway.io for object removal, background removal and prompt-driven generative edits with polling or signed webhook delivery and Idempotency-Key retries, plus a remote Streamable HTTP MCP server at mcp.peelaway.io secured with OAuth 2.1 (or a pk_ API key) so AI assistants can edit images in conversation.
image: https://peelaway.io/og-image-photo-art-v6.png
json_schemas:
- name: AuthSessionResponse
  property_count: 2
  slug: peelaway-io-auth-session-response
- name: CreateApiKeyResponse
  property_count: 4
  slug: peelaway-io-create-api-key-response
- name: ProcessResponse
  property_count: 0
  slug: peelaway-io-process-response
- name: ResultResponse
  property_count: 10
  slug: peelaway-io-result-response
- name: SignUpRequest
  property_count: 3
  slug: peelaway-io-sign-up-request
- name: StatusResponse
  property_count: 0
  slug: peelaway-io-status-response
jsonld:
- class_count: 13
  name: Peelaway Io Context
  property_count: 31
  slug: peelaway-io-context
layout: provider
mcp_servers:
- description: Remote MCP server at mcp.peelaway.io requiring OAuth; 4 tools listed.
  name: Peelaway MCP Server
  slug: peelaway
- description: ''
  name: MCP manifest (provider-hosted)
  slug: mcp-manifest-provider-hosted
modified: '2026-12-25'
name: Peelaway
nav: Providers
network: true
overview: 'Peelaway publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 16 APIs, including Account API, Auth API, Billing API, and 13 more. Tagged areas include Company, Image Editing, Generative AI, Background Removal, and Object Removal.


  The Peelaway catalog on APIs.io includes 1 event-driven AsyncAPI specification, 1 JSON-LD context, and 1 Spectral governance ruleset.


  Peelaway''s developer surface includes changelog, authentication, documentation, API reference, getting-started guide, pricing, and 33 more developer resources.'
plans:
- name: Peelaway Plans Pricing
  plan_count: 3
  slug: peelaway-io-plans-pricing
random_paper: 37
rate_limits:
- limit_count: 12
  name: Peelaway Rate Limits
  slug: peelaway-io-rate-limits
rules:
- authorship: generated
  effective_rule_count: 89
  extends:
  - spectral:oas
  name: Peelaway API Rules
  rule_count: 48
  severity_counts:
    error: 37
    hint: 0
    info: 4
    warn: 7
  slug: peelaway-io-rules
scopes:
- name: Peelaway Scopes
  scope_count: 5
  slug: peelaway-io-scopes
  summary_line: 5 scopes · authorizationCode
score:
  band: strong
  composite: 58.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.25
      facet: regulatory
      mean: 17.9
      score: 32.9
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 56.44
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 57.99
  coverage:
    artifact_dirs: 27
    catalog_earned: 86.8
    catalog_earned_first_party: 24.0
    catalog_gap: 28.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 51.1
    contract_governance: 22.0
    contract_quality: 69.7
    developer_ergonomics: 55.8
    discoverability: 85.0
    operational_transparency: 50.0
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 15
    mcp: first-party
    skills: first-party
  regulatory:
    applies: true
    matched_via: residual_tags
    regime: AI & Biometrics
    regime_id: ai_biometrics
    score: 32.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: true
    score: 0.0
security:
- kind: authentication
  name: Peelaway Authentication
  slug: peelaway-io-authentication
  summary_line: apiKey/http/oauth2 · 3 schemes
- kind: domain-security
  name: Peelaway Domain Security
  slug: peelaway-io-domain-security
  summary_line: TLSv1.3 · DMARC
skill_count: 1
skills:
- name: peelaway
  slug: peelaway-io-image-api-skill
  url: https://artifacts.apis.io/peelaway-io/skills/peelaway-io-image-api-skill.md
slug: peelaway-io
tags:
- Company
- Image Editing
- Generative AI
- Background Removal
- Object Removal
- MCP
- Image Processing
- Webhook
website: https://peelaway.io/
---
