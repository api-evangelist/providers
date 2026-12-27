---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - authentication
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-ready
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
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: mostly
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: partial
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: served
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 35.2
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 26
  human_in_the_loop: 0
  name: Rebolt Agentic Access
  operation_count: 63
  slug: rebolt-agentic-access
  summary_line: 63 operations · 26 acting
api_count: 2
apis:
- baseURL: https://api.rebolt.ai
  baseurl_source: declared
  description: The API Keys API from Rebolt, for api keys.
  name: Rebolt API Keys API
  slug: rebolt-api-keys-api
- baseURL: https://api.rebolt.ai
  baseurl_source: declared
  description: The attachments API from Rebolt, for attachments.
  name: Rebolt Attachments API
  slug: rebolt-attachments-api
- baseURL: https://api.rebolt.ai
  baseurl_source: declared
  description: The Conversations API from Rebolt, for conversations.
  name: Rebolt Conversations API
  slug: rebolt-conversations-api
- baseURL: https://api.rebolt.ai
  baseurl_source: declared
  description: The Deployments API from Rebolt, for deployments.
  name: Rebolt Deployments API
  slug: rebolt-deployments-api
- baseURL: https://api.rebolt.ai
  baseurl_source: declared
  description: The health API from Rebolt, for health.
  name: Rebolt Health API
  slug: rebolt-health-api
- baseURL: https://api.rebolt.ai
  baseurl_source: declared
  description: The Integration Credentials API from Rebolt, for integration credentials.
  name: Rebolt Integration Credentials API
  slug: rebolt-integration-credentials-api
- baseURL: https://api.rebolt.ai
  baseurl_source: declared
  description: The Integration Providers API from Rebolt, for integration providers.
  name: Rebolt Integration Providers API
  slug: rebolt-integration-providers-api
- baseURL: https://api.rebolt.ai
  baseurl_source: declared
  description: The LLM Proxy API from Rebolt, for llm proxy.
  name: Rebolt LLM Proxy API
  slug: rebolt-llm-proxy-api
- baseURL: https://api.rebolt.ai
  baseurl_source: declared
  description: The Project Databases API from Rebolt, for project databases.
  name: Rebolt Project Databases API
  slug: rebolt-project-databases-api
- baseURL: https://api.rebolt.ai
  baseurl_source: declared
  description: The Projects API from Rebolt, for projects.
  name: Rebolt Projects API
  slug: rebolt-projects-api
- baseURL: https://api.rebolt.ai
  baseurl_source: declared
  description: The SDK API from Rebolt, for sdk.
  name: Rebolt SDK API
  slug: rebolt-sdk-api
- baseURL: https://api.rebolt.ai
  baseurl_source: declared
  description: The Versions API from Rebolt, for versions.
  name: Rebolt Versions API
  slug: rebolt-versions-api
artifact_total: 32
common:
- group: agent
  href: https://artifacts.apis.io/rebolt/agentic-access/rebolt-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/rebolt-agentic-access.yml
- group: design
  href: https://artifacts.apis.io/rebolt/rules/rebolt-rules.yml
  title: ''
  type: Spectral
  url: rules/rebolt-rules.yml
- group: design
  href: https://artifacts.apis.io/rebolt/json-ld/rebolt-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/rebolt-context.jsonld
- group: design
  href: https://artifacts.apis.io/rebolt/vocabulary/rebolt-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/rebolt-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/rebolt/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/rebolt/data-model/rebolt-data-model.yml
  title: ''
  type: DataModel
  url: data-model/rebolt-data-model.yml
- group: design
  href: https://artifacts.apis.io/rebolt/conventions/rebolt-conventions.yml
  title: ''
  type: Conventions
  url: conventions/rebolt-conventions.yml
- group: auth
  title: ''
  type: Compliance
  url: https://trust.rebolt.ai/
- group: auth
  href: https://artifacts.apis.io/rebolt/security/rebolt-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/rebolt-trust-center.yml
- group: design
  href: https://artifacts.apis.io/rebolt/errors/rebolt-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/rebolt-problem-types.yml
- group: design
  href: https://artifacts.apis.io/rebolt/conformance/rebolt-conformance.yml
  title: ''
  type: Conformance
  url: conformance/rebolt-conformance.yml
- group: other
  href: https://artifacts.apis.io/rebolt/overlays/rebolt-openapi-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/rebolt-openapi-overlay.yaml
- group: agent
  href: https://artifacts.apis.io/rebolt/llms/rebolt-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/rebolt-llms.txt
- group: auth
  href: https://artifacts.apis.io/rebolt/well-known/rebolt-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/rebolt-security.txt
- group: auth
  href: https://artifacts.apis.io/rebolt/well-known/rebolt-rebolt-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/rebolt-rebolt-security.txt
- group: agent
  href: https://artifacts.apis.io/rebolt/well-known/rebolt-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/rebolt-well-known.yml
- group: other
  href: https://artifacts.apis.io/rebolt/hosts/rebolt-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/rebolt-hosts.yml
- group: build
  href: https://artifacts.apis.io/rebolt/integrations/rebolt-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/rebolt-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/rebolt/vendors/rebolt-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/rebolt-vendors.yml
- group: auth
  title: ''
  type: TrustCenter
  url: https://trust.rebolt.ai/
- group: auth
  title: ''
  type: Security
  url: https://www.rebolt.ai/security
- group: auth
  href: https://artifacts.apis.io/rebolt/authentication/rebolt-authentication.yml
  title: ''
  type: Authentication
  url: authentication/rebolt-authentication.yml
- group: auth
  href: https://artifacts.apis.io/rebolt/security/rebolt-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/rebolt-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/rebolt/security/rebolt-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/rebolt-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.rebolt.ai/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.rebolt.ai/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.rebolt.ai/privacy
- group: start
  title: ''
  type: Login
  url: https://www.rebolt.ai/auth/sign-in
- group: operate
  title: ''
  type: Support
  url: https://www.rebolt.ai/contact
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/reboltai
- group: other
  title: ''
  type: X
  url: https://x.com/rebolthq
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/rebolt-ai
- group: other
  title: ''
  type: Subprocessors
  url: https://trust.rebolt.ai/
- group: other
  title: ''
  type: DataResidency
  url: https://www.rebolt.ai/
- group: operate
  title: ''
  type: IncidentNotification
  url: https://www.rebolt.ai/dpa
- group: other
  title: ''
  type: ExitAssistance
  url: https://www.rebolt.ai/dpa
created: '2026-12-23'
description: Rebolt (Tieki Inc., Y Combinator W25) is an agentic AI operating platform for aircraft maintenance and MRO. Its engine, Holocron, joins ERP, maintenance and engineering systems, OEM technical data, techlogs and inventory into one operational model, and its agents draft work packages, disposition findings and process OEM documentation for engineers to review and sign. Rebolt publishes no public developer program; its backend at api.rebolt.ai serves an undocumented OpenAPI contract covering projects, conversations, deployments, integration credentials and an SDK/LLM proxy.
image: https://www.rebolt.ai/opengraph-image.png
json_schemas:
- name: ConversationCard
  property_count: 7
  slug: rebolt-conversation-card
- name: CreateCredential
  property_count: 6
  slug: rebolt-create-credential
- name: CreateReboltSalesforceProjectFromMessageRequest
  property_count: 9
  slug: rebolt-create-rebolt-salesforce-project-from-message-request
- name: IntegrationCredentialCard
  property_count: 10
  slug: rebolt-integration-credential-card
- name: ProjectCard
  property_count: 13
  slug: rebolt-project-card
- name: ProjectVersionCard
  property_count: 9
  slug: rebolt-project-version-card
jsonld:
- class_count: 108
  name: Rebolt Context
  property_count: 211
  slug: rebolt-context
layout: provider
modified: '2026-12-23'
name: Rebolt
nav: Providers
network: true
overview: 'Rebolt publishes 2 API contracts, indexed on the [APIs.io](https://apis.io/) network as 12 APIs, including API Keys API, Attachments API, Conversations API, and 9 more. Tagged areas include Company, Artificial Intelligence, Agents, Aviation, and Aircraft Maintenance.


  The Rebolt catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Rebolt''s developer surface includes authentication, support, and 34 more developer resources.'
plans:
- name: Rebolt Plans Pricing
  plan_count: 0
  slug: rebolt-plans-pricing
random_paper: 8
rate_limits:
- limit_count: 0
  name: Rebolt Rate Limits
  slug: rebolt-rate-limits
rules:
- authorship: generated
  effective_rule_count: 87
  extends:
  - spectral:oas
  name: Rebolt API Rules
  rule_count: 46
  severity_counts:
    error: 38
    hint: 0
    info: 1
    warn: 7
  slug: rebolt-rules
score:
  band: developing
  composite: 46.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 4.92
      facet: regulatory
      mean: 15.1
      score: 47.9
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 42.72
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 46.94
  coverage:
    artifact_dirs: 25
    catalog_earned: 62.8
    catalog_earned_first_party: 0.0
    catalog_gap: 52.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 40.4
    contract_governance: 22.0
    contract_quality: 76.9
    developer_ergonomics: 18.0
    discoverability: 73.2
    operational_transparency: 14.3
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 100.0
      total: 12
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 47.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: true
    score: 0.0
security:
- kind: authentication
  name: Rebolt Authentication
  slug: rebolt-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: Rebolt Domain Security
  slug: rebolt-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Rebolt Vulnerability Disclosure
  slug: rebolt-vulnerability-disclosure
  summary_line: security.txt · contact published
- kind: trust-center
  name: Rebolt Trust Center
  slug: rebolt-trust-center
  summary_line: SOC 2 Type II, ISO 27001
skill_count: 5
skills:
- name: rebolt-attachment-upload-and-download
  slug: rebolt-attachment-upload-and-download
  url: https://artifacts.apis.io/rebolt/skills/rebolt-attachment-upload-and-download.md
- name: rebolt-create-and-get-conversation
  slug: rebolt-create-and-get-conversation
  url: https://artifacts.apis.io/rebolt/skills/rebolt-create-and-get-conversation.md
- name: rebolt-create-and-init-project
  slug: rebolt-create-and-init-project
  url: https://artifacts.apis.io/rebolt/skills/rebolt-create-and-init-project.md
- name: rebolt-get-deployment-logs
  slug: rebolt-get-deployment-logs
  url: https://artifacts.apis.io/rebolt/skills/rebolt-get-deployment-logs.md
- name: rebolt-upload-and-retrieve-file
  slug: rebolt-upload-and-retrieve-file
  url: https://artifacts.apis.io/rebolt/skills/rebolt-upload-and-retrieve-file.md
slug: rebolt
tags:
- Company
- Artificial Intelligence
- Agents
- Aviation
- Aircraft Maintenance
- MRO
- Enterprise Operations
website: https://www.rebolt.ai/
---
