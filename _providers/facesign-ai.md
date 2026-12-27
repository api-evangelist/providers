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
  - sandbox
  trial: false
  try_now: false
agent_readiness:
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: bearer
    cli: na
    consent_identity: signal
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: false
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
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 27.6
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 1
  human_in_the_loop: 0
  name: FaceSign Agentic Access
  operation_count: 6
  slug: facesign-ai-agentic-access
  summary_line: 6 operations · 1 acting
api_count: 1
apis:
- baseURL: https://api.facesign.ai
  baseurl_source: declared
  description: The Avatars API from FaceSign — 1 operation(s) for avatars.
  name: FaceSign Avatars API
  slug: facesign-ai-avatars-api
- baseURL: https://api.facesign.ai
  baseurl_source: declared
  description: The Langs API from FaceSign — 1 operation(s) for langs.
  name: FaceSign Langs API
  slug: facesign-ai-langs-api
- baseURL: https://api.facesign.ai
  baseurl_source: declared
  description: The Sessions API from FaceSign — 3 operation(s) for sessions.
  name: FaceSign Sessions API
  slug: facesign-ai-sessions-api
artifact_total: 17
common:
- group: agent
  href: https://artifacts.apis.io/facesign-ai/agentic-access/facesign-ai-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/facesign-ai-agentic-access.yml
- group: design
  href: https://artifacts.apis.io/facesign-ai/rules/facesign-ai-rules.yml
  title: ''
  type: Spectral
  url: rules/facesign-ai-rules.yml
- group: design
  href: https://artifacts.apis.io/facesign-ai/json-ld/facesign-ai-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/facesign-ai-context.jsonld
- group: design
  href: https://artifacts.apis.io/facesign-ai/vocabulary/facesign-ai-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/facesign-ai-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/facesign-ai/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/facesign-ai/data-model/facesign-ai-data-model.yml
  title: ''
  type: DataModel
  url: data-model/facesign-ai-data-model.yml
- group: operate
  href: https://artifacts.apis.io/facesign-ai/changelog/facesign-ai-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/facesign-ai-changelog.yml
- group: auth
  title: ''
  type: Compliance
  url: https://www.facesign.ai/trust
- group: auth
  href: https://artifacts.apis.io/facesign-ai/authentication/facesign-ai-authentication.yml
  title: ''
  type: Authentication
  url: authentication/facesign-ai-authentication.yml
- group: design
  href: https://artifacts.apis.io/facesign-ai/conformance/facesign-ai-conformance.yml
  title: ''
  type: Conformance
  url: conformance/facesign-ai-conformance.yml
- group: agent
  href: https://artifacts.apis.io/facesign-ai/llms/facesign-ai-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/facesign-ai-llms.txt
- group: build
  href: https://artifacts.apis.io/facesign-ai/mcp/facesign-ai-tool-crosswalk.yml
  title: ''
  type: ToolCrosswalk
  url: mcp/facesign-ai-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/facesign-ai/mcp/facesign-ai-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/facesign-ai-mcp.yml
- group: other
  href: https://artifacts.apis.io/facesign-ai/hosts/facesign-ai-hosts.yml
  title: ''
  type: Hosts
  url: hosts/facesign-ai-hosts.yml
- group: other
  href: https://artifacts.apis.io/facesign-ai/vendors/facesign-ai-vendors.yml
  title: ''
  type: Vendors
  url: vendors/facesign-ai-vendors.yml
- group: build
  href: https://artifacts.apis.io/facesign-ai/packages/facesign-ai-packages.yml
  title: ''
  type: SDKs
  url: packages/facesign-ai-packages.yml
- group: build
  href: https://artifacts.apis.io/facesign-ai/packages/facesign-ai-packages.yml
  title: ''
  type: Packages
  url: packages/facesign-ai-packages.yml
- group: operate
  title: ''
  type: StatusPage
  url: https://status.facesign.ai/
- group: operate
  title: ''
  type: ChangeLog
  url: https://www.facesign.ai/changelog
- group: auth
  href: https://artifacts.apis.io/facesign-ai/security/facesign-ai-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/facesign-ai-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/facesign-ai/security/facesign-ai-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/facesign-ai-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.facesign.ai/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.facesign.ai/
- group: docs
  title: ''
  type: APIReference
  url: https://docs.facesign.ai/docs/mcp
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.facesign.ai/docs/mcp
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.facesign.ai/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.facesign.ai/privacy
- group: commercial
  href: https://artifacts.apis.io/facesign-ai/terms/facesign-ai-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/facesign-ai-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/facesign-ai/privacy/facesign-ai-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/facesign-ai-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/facesign-ai/compliance/facesign-ai-compliance.yml
  title: ''
  type: Attestations
  url: compliance/facesign-ai-compliance.yml
- group: other
  href: https://artifacts.apis.io/facesign-ai/eligibility/facesign-ai-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/facesign-ai-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/facesign-ai/ai-preferences/facesign-ai-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/facesign-ai-ai-preferences.yml
created: '2026-11-07'
description: FaceSign provides AI-powered real-time identity verification that goes beyond biometrics to detect deepfakes, confirm liveness, and authenticate the actual person. Founded by pioneers of two-factor authentication, FaceSign builds the future of identity verification.
json_schemas:
- name: GetAvatarsResponse
  property_count: 3
  slug: facesign-ai-get-avatars-response
- name: GetLangsResponse
  property_count: 2
  slug: facesign-ai-get-langs-response
- name: GetSessionsStringRefreshResponse
  property_count: 4
  slug: facesign-ai-get-sessions-string-refresh-response
- name: PostSessionsRequest
  property_count: 2
  slug: facesign-ai-post-sessions-request
jsonld:
- class_count: 4
  name: Facesign Ai Context
  property_count: 10
  slug: facesign-ai-context
layout: provider
mcp_servers:
- description: Remote MCP server at mcp.facesign.ai.
  name: FaceSign MCP Server
  slug: facesign-ai-mcp-yml
modified: '2026-11-07'
name: FaceSign
nav: Providers
network: true
overview: 'FaceSign publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 3 APIs: Avatars API, Langs API, and Sessions API. Tagged areas include Artificial Intelligence, Identity Verification, Deepfake Detection, Liveness Detection, and Biometrics.


  The FaceSign catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  FaceSign''s developer surface includes changelog, authentication, documentation, API reference, getting-started guide, and 27 more developer resources.'
plans:
- name: FaceSign Plans Pricing
  plan_count: 0
  slug: facesign-ai-plans-pricing
random_paper: 39
rate_limits:
- limit_count: 0
  name: FaceSign Rate Limits
  slug: facesign-ai-rate-limits
rules:
- authorship: generated
  effective_rule_count: 80
  extends:
  - spectral:oas
  name: FaceSign API Rules
  rule_count: 39
  severity_counts:
    error: 37
    hint: 0
    info: 1
    warn: 1
  slug: facesign-ai-rules
score:
  band: developing
  composite: 39.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.47
      facet: regulatory
      mean: 17.9
      score: 21.0
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 39.97
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 39.73
  coverage:
    artifact_dirs: 30
    catalog_earned: 57.8
    catalog_earned_first_party: 0.0
    catalog_gap: 57.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 46.8
    contract_governance: 22.0
    contract_quality: 26.1
    developer_ergonomics: 52.8
    discoverability: 71.7
    operational_transparency: 28.6
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 39.7
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 4
      marker_coverage: 100.0
      total: 4
    mcp: first-party
    skills: unknown
  regulatory:
    applies: true
    matched_via: residual_tags
    regime: AI & Biometrics
    regime_id: ai_biometrics
    score: 21.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
security:
- kind: authentication
  name: FaceSign Authentication
  slug: facesign-ai-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: FaceSign Domain Security
  slug: facesign-ai-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: trust-center
  name: FaceSign Trust Center
  slug: facesign-ai-trust-center
  summary_line: GDPR
skill_count: 1
skills:
- name: authentication
  slug: facesign-ai-authentication
  url: https://artifacts.apis.io/facesign-ai/skills/facesign-ai-authentication.md
slug: facesign-ai
tags:
- Artificial Intelligence
- Identity Verification
- Deepfake Detection
- Liveness Detection
- Biometrics
website: https://www.facesign.ai/
---
