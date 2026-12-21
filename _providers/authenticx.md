---
access_model:
  confidence: medium
  label: Requires approval
  onboarding: approval
  pricing: unknown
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
    dynamic_client_registration: false
    error_semantics: verified
    event_surface_described: verified
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: false
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: partial
    protected_resource_metadata: false
    rate_limit_signal: verified
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 44.3
  scored_at: '2026-12-20'
agentic_access:
- acting_count: 20
  human_in_the_loop: 0
  name: Authenticx Agentic Access
  operation_count: 53
  slug: authenticx-agentic-access
  summary_line: 53 operations · 20 acting
api_count: 1
apis:
- baseURL: https://api.beauthenticx.com
  baseurl_source: declared
  description: The Agent API from Authenticx — 3 operation(s) for agent.
  name: Authenticx Agent API
  slug: authenticx-agent-api
- baseURL: https://api.beauthenticx.com
  baseurl_source: declared
  description: The Conversations API from Authenticx — 4 operation(s) for conversations.
  name: Authenticx Conversations API
  slug: authenticx-conversations-api
- baseURL: https://api.beauthenticx.com
  baseurl_source: declared
  description: The Evaluations API from Authenticx — 2 operation(s) for evaluations.
  name: Authenticx Evaluations API
  slug: authenticx-evaluations-api
- baseURL: https://api.beauthenticx.com
  baseurl_source: declared
  description: The Hierarchy API from Authenticx — 3 operation(s) for hierarchy.
  name: Authenticx Hierarchy API
  slug: authenticx-hierarchy-api
- baseURL: https://api.beauthenticx.com
  baseurl_source: declared
  description: The Interactions API from Authenticx — 2 operation(s) for interactions.
  name: Authenticx Interactions API
  slug: authenticx-interactions-api
- baseURL: https://api.beauthenticx.com
  baseurl_source: declared
  description: The Media API from Authenticx — 1 operation(s) for media.
  name: Authenticx Media API
  slug: authenticx-media-api
- baseURL: https://api.beauthenticx.com
  baseurl_source: declared
  description: The Metadata API from Authenticx — 2 operation(s) for metadata.
  name: Authenticx Metadata API
  slug: authenticx-metadata-api
- baseURL: https://api.beauthenticx.com
  baseurl_source: declared
  description: The ModelResults API from Authenticx — 2 operation(s) for modelresults.
  name: Authenticx Model Results API
  slug: authenticx-modelresults-api
- baseURL: https://api.beauthenticx.com
  baseurl_source: declared
  description: The Receipts API from Authenticx — 1 operation(s) for receipts.
  name: Authenticx Receipts API
  slug: authenticx-receipts-api
- baseURL: https://api.beauthenticx.com
  baseurl_source: declared
  description: The Roles API from Authenticx — 1 operation(s) for roles.
  name: Authenticx Roles API
  slug: authenticx-roles-api
- baseURL: https://api.beauthenticx.com
  baseurl_source: declared
  description: The (Scim) ResourceTypes API from Authenticx — 2 operation(s) for (scim) resourcetypes.
  name: Authenticx (Scim) ResourceTypes API
  slug: authenticx-scim-resourcetypes-api
- baseURL: https://api.beauthenticx.com
  baseurl_source: declared
  description: The (Scim) Schemas API from Authenticx — 2 operation(s) for (scim) schemas.
  name: Authenticx (Scim) Schemas API
  slug: authenticx-scim-schemas-api
- baseURL: https://api.beauthenticx.com
  baseurl_source: declared
  description: The (Scim) ServiceProviderConfig API from Authenticx — 1 operation(s) for (scim) serviceproviderconfig.
  name: Authenticx (Scim) ServiceProviderConfig API
  slug: authenticx-scim-serviceproviderconfig-api
- baseURL: https://api.beauthenticx.com
  baseurl_source: declared
  description: The (Scim) Users API from Authenticx — 2 operation(s) for (scim) users.
  name: Authenticx (Scim) Users API
  slug: authenticx-scim-users-api
- baseURL: https://api.beauthenticx.com
  baseurl_source: declared
  description: The TextMedia API from Authenticx — 1 operation(s) for textmedia.
  name: Authenticx Text Media API
  slug: authenticx-textmedia-api
- baseURL: https://api.beauthenticx.com
  baseurl_source: declared
  description: The User API from Authenticx — 3 operation(s) for user.
  name: Authenticx User API
  slug: authenticx-user-api
- baseURL: https://api.beauthenticx.com
  baseurl_source: declared
  description: The UserHierarchy API from Authenticx — 2 operation(s) for userhierarchy.
  name: Authenticx User Hierarchy API
  slug: authenticx-userhierarchy-api
- baseURL: https://api.beauthenticx.com
  baseurl_source: declared
  description: The Workflows API from Authenticx — 1 operation(s) for workflows.
  name: Authenticx Workflows API
  slug: authenticx-workflows-api
- baseURL: https://api.beauthenticx.com
  baseurl_source: declared
  description: The (Scim) Groups API from Authenticx — 2 operation(s) for (scim) groups.
  name: Authenticx (Scim) Groups API
  slug: authenticx-scim-groups-api
artifact_total: 50
asyncapis:
- description: ''
  name: Authenticx Emissions Webhooks
  slug: authenticx-emissions-webhooks
collections:
- collection_type: open
  name: AcxApi Production Agent API
  slug: open-authenticx-agent-api
- collection_type: open
  name: AcxApi Production Conversations API
  slug: open-authenticx-conversations-api
- collection_type: open
  name: AcxApi Production Evaluations API
  slug: open-authenticx-evaluations-api
- collection_type: open
  name: AcxApi Production Hierarchy API
  slug: open-authenticx-hierarchy-api
- collection_type: open
  name: AcxApi Production Interactions API
  slug: open-authenticx-interactions-api
- collection_type: open
  name: AcxApi Production Media API
  slug: open-authenticx-media-api
- collection_type: open
  name: AcxApi Production Metadata API
  slug: open-authenticx-metadata-api
- collection_type: open
  name: AcxApi Production Model Results API
  slug: open-authenticx-modelresults-api
- collection_type: open
  name: AcxApi Production Receipts API
  slug: open-authenticx-receipts-api
- collection_type: open
  name: AcxApi Production Roles API
  slug: open-authenticx-roles-api
- collection_type: open
  name: AcxApi Production (Scim) ResourceTypes (Scim) ResourceTypes API
  slug: open-authenticx-scim-resourcetypes-api
- collection_type: open
  name: AcxApi Production (Scim) Schemas (Scim) Schemas API
  slug: open-authenticx-scim-schemas-api
- collection_type: open
  name: AcxApi Production (Scim) ServiceProviderConfig (Scim) ServiceProviderConfig API
  slug: open-authenticx-scim-serviceproviderconfig-api
- collection_type: open
  name: AcxApi Production (Scim) Users (Scim) Users API
  slug: open-authenticx-scim-users-api
- collection_type: open
  name: AcxApi Production Text Media API
  slug: open-authenticx-textmedia-api
- collection_type: open
  name: AcxApi Production User API
  slug: open-authenticx-user-api
- collection_type: open
  name: AcxApi Production User Hierarchy API
  slug: open-authenticx-userhierarchy-api
- collection_type: open
  name: AcxApi Production Workflows API
  slug: open-authenticx-workflows-api
common:
- group: other
  href: https://artifacts.apis.io/authenticx/capabilities/authenticx-capability-edges.yml
  title: Authenticx Business Capability Map
  type: CapabilityMap
  url: capabilities/authenticx-capability-edges.yml
- group: company
  title: ''
  type: Website
  url: https://authenticx.com/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://authenticx.readme.io/
- group: docs
  title: ''
  type: Documentation
  url: https://authenticx.readme.io/docs/getting-started
- group: docs
  title: ''
  type: APIReference
  url: https://authenticx.readme.io/reference/acxapi
- group: start
  title: ''
  type: GettingStarted
  url: https://authenticx.readme.io/docs/getting-started
- group: company
  title: ''
  type: Blog
  url: https://authenticx.com/resources
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/beacx
- group: commercial
  title: ''
  type: TermsOfService
  url: https://authenticx.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://authenticx.com/privacy
- group: start
  title: ''
  type: Login
  url: https://app.beauthenticx.com/
- group: auth
  title: ''
  type: Compliance
  url: https://authenticx.com/privacy-security
- group: agent
  href: https://artifacts.apis.io/authenticx/llms/authenticx-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/authenticx-llms.txt
- group: agent
  href: https://artifacts.apis.io/authenticx/well-known/authenticx-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/authenticx-well-known.yml
- group: other
  title: ''
  type: OpenIDConnect
  url: https://api.beauthenticx.com/.well-known/openid-configuration
- group: auth
  href: https://artifacts.apis.io/authenticx/authentication/authenticx-authentication.yml
  title: ''
  type: Authentication
  url: authentication/authenticx-authentication.yml
- group: auth
  href: https://artifacts.apis.io/authenticx/scopes/authenticx-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/authenticx-scopes.yml
- group: design
  href: https://artifacts.apis.io/authenticx/conventions/authenticx-conventions.yml
  title: ''
  type: Conventions
  url: conventions/authenticx-conventions.yml
- group: design
  href: https://artifacts.apis.io/authenticx/errors/authenticx-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/authenticx-problem-types.yml
- group: design
  href: https://artifacts.apis.io/authenticx/lifecycle/authenticx-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/authenticx-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/authenticx/conformance/authenticx-conformance.yml
  title: ''
  type: Conformance
  url: conformance/authenticx-conformance.yml
- group: design
  href: https://artifacts.apis.io/authenticx/data-model/authenticx-data-model.yml
  title: ''
  type: DataModel
  url: data-model/authenticx-data-model.yml
- group: start
  href: https://artifacts.apis.io/authenticx/sandbox/authenticx-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/authenticx-sandbox.yml
- group: build
  href: https://artifacts.apis.io/authenticx/packages/authenticx-packages.yml
  title: ''
  type: Packages
  url: packages/authenticx-packages.yml
- group: other
  href: https://artifacts.apis.io/authenticx/overlays/authenticx-acxapi-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/authenticx-acxapi-overlay.yaml
- group: agent
  href: https://artifacts.apis.io/authenticx/mcp/authenticx-mcp.yml
  title: ''
  type: X-MCPServerCandidate
  url: mcp/authenticx-mcp.yml
- group: agent
  href: https://artifacts.apis.io/authenticx/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: agent
  href: https://artifacts.apis.io/authenticx/agentic-access/authenticx-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/authenticx-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/authenticx/security/authenticx-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/authenticx-domain-security.yml
- group: auth
  title: ''
  type: TrustCenter
  url: https://authenticx.com/privacy-security
- group: commercial
  href: https://artifacts.apis.io/authenticx/plans/authenticx-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/authenticx-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/authenticx/rate-limits/authenticx-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/authenticx-rate-limits.yml
- group: design
  href: https://artifacts.apis.io/authenticx/asyncapi/authenticx-emissions-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/authenticx-emissions-webhooks.yml
- group: commercial
  href: https://artifacts.apis.io/authenticx/terms/authenticx-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/authenticx-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/authenticx/eligibility/authenticx-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/authenticx-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/authenticx/data-license/authenticx-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/authenticx-data-license.yml
- group: other
  href: https://artifacts.apis.io/authenticx/privacy/authenticx-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/authenticx-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/authenticx/compliance/authenticx-compliance.yml
  title: ''
  type: Attestations
  url: compliance/authenticx-compliance.yml
created: '2026-08-06'
description: Authenticx is a healthcare conversation intelligence platform that ingests contact-center interactions — call audio, chat transcripts, and email — and applies speech analytics and machine-learning classifiers to surface patient and member experience signals, quality-assurance scoring, and pharmacovigilance / adverse-event detection. Its AcxAPI is a REST API described by a live OpenAPI 3.0.1 definition covering conversation insights, transcriptions, model results, evaluations, metadata, workflows, audio and text media upload, agent, hierarchy and role administration, and SCIM 2.0 user provisioning. Interaction ingestion also runs through out-of-the-box connectors for Genesys Cloud, Amazon Connect, NICE CXone, Five9, Vonage Contact Center and Talkdesk, plus Salesforce/MuleSoft conversation enrichment and SFTP batch delivery. Authentication is OAuth 2.0 client credentials against an OpenID Connect provider, with separate production and experimental (staging) hosts.
finops:
- has_sources: true
  method: derived
  name: Authenticx Finops
  primary_unit: ''
  service_category: ''
  slug: authenticx-finops
  template: true
image: https://files.readme.io/e7477e0-small-authenticx-logo-black.png
layout: provider
modified: '2026-08-14'
name: Authenticx
nav: Providers
network: true
overview: 'Authenticx publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 19 APIs, including Agent API, Conversations API, Evaluations API, and 16 more. Tagged areas include Conversation Intelligence, Healthcare, Speech Analytics, Contact Center, and Customer Experience.


  The Authenticx catalog on APIs.io includes 1 event-driven AsyncAPI specification and 1 Spectral governance ruleset.


  Authenticx''s developer surface includes documentation, API reference, getting-started guide, engineering blog, authentication, sandbox, and 32 more developer resources.'
plans:
- name: Authenticx Plans Pricing
  plan_count: 0
  slug: authenticx-plans-pricing
random_paper: 5
rate_limits:
- limit_count: 0
  name: Authenticx Rate Limits
  slug: authenticx-rate-limits
rules:
- authorship: generated
  effective_rule_count: 93
  extends:
  - spectral:oas
  name: Authenticx API Rules
  rule_count: 52
  severity_counts:
    error: 42
    hint: 0
    info: 5
    warn: 5
  slug: authenticx-rules
scopes:
- name: Authenticx Scopes
  scope_count: 1
  slug: authenticx-scopes
  summary_line: 1 scope · clientCredentials
score:
  band: developing
  composite: 52.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.82
      facet: regulatory
      mean: 12.1
      score: 30.9
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 50.79
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 52.91
  coverage:
    artifact_dirs: 40
    catalog_earned: 41.5
    catalog_earned_first_party: 0.0
    catalog_gap: 73.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: -2.7
  facets:
    access_clarity: 57.4
    contract_governance: 31.8
    contract_quality: 69.8
    developer_ergonomics: 45.9
    discoverability: 73.2
    operational_transparency: 11.9
  previous_composite: 55.6
  provenance:
    agentic_access: derived
    conformance: first-party
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 100.0
      total: 19
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 30.9
  schema_version: 0.42.1
  scored_at: '2026-12-20'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/authenticx/authenticx-2026-08-07T161942.png
security:
- kind: authentication
  name: Authenticx Authentication
  slug: authenticx-authentication
  summary_line: oauth2/openIdConnect · 1 scheme
- kind: domain-security
  name: Authenticx Domain Security
  slug: authenticx-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: trust-center
  name: Authenticx Trust Center
  slug: authenticx-trust-center
  summary_line: SOC 2 Type I & II, HIPAA, GDPR, CCPA
skill_count: 3
skills:
- name: Reconcile Authenticx pharmacovigilance and model results with a downstream safety system
  slug: authenticx-pharmacovigilance-reconciliation
- name: Provision Authenticx users, agents, roles and hierarchy
  slug: authenticx-provision-users-and-hierarchy
- name: Upload a conversation to Authenticx and retrieve its insights
  slug: authenticx-upload-and-retrieve-insights
slug: authenticx
tags:
- Conversation Intelligence
- Healthcare
- Speech Analytics
- Contact Center
- Customer Experience
- Quality Assurance
- Pharmacovigilance
- Patient Experience
- Transcription
- Life Sciences
- SCIM
- OAuth
- Authentication
website: https://authenticx.com/
---
