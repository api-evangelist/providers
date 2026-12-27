---
access_model:
  confidence: high
  gated: none
  gated_source:
  - onboarding
  label: Freemium (free trial) · Self-serve signup
  onboarding: self-serve
  pricing: freemium
  public: false
  source:
  - plans
  - authentication
  - rate-limits
  - security
  trial: true
  try_now: true
agent_readiness:
  band: agent-ready
  band_gated_from: agent-native
  dimensions:
    agent_card: conformant
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: deployed
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: verified
    event_surface_described: false
    idempotency: false
    markdown_negotiation: true
    mcp_registry_listing: na
    mcp_server: documented
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: verified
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
  score: 57.1
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 2
  human_in_the_loop: 0
  name: Pangram Agentic Access
  operation_count: 3
  slug: pangram-agentic-access
  summary_line: 3 operations · 2 acting
api_count: 2
apis:
- description: Asynchronous REST API for detecting AI-generated text (POST /task, GET /task/{task_id}), bulk detection jobs (/bulk), plus read-only /models, /balance, /usage and /limits endpoints, authenticated with
  name: Pangram AI Detection API
  slug: text-ai-detection-api
- description: Asynchronous image AI-detection API (POST /v1/tasks, GET /v1/tasks/{task_id}). Documented at docs.pangram.com; no published OpenAPI document.
  name: Pangram Image API
  slug: image-api
- description: Plagiarism detection endpoint served from a separate base URL (POST to the root). Documented at docs.pangram.com; no published OpenAPI document.
  name: Pangram Plagiarism Detection API
  slug: plagiarism-api
- baseURL: https://file-external.api.pangram.com
  baseurl_source: declared
  description: The Pangram File Upload API API from Pangram, for pangram file upload api.
  name: Pangram Pangram File Upload API
  slug: pangram-pangram-file-upload-api-api
- baseURL: https://video.external-api.pangram.com
  baseurl_source: declared
  description: The Video tasks API from Pangram, for video tasks.
  name: Pangram Video tasks API
  slug: pangram-video-tasks-api
artifact_total: 23
common:
- group: agent
  href: https://artifacts.apis.io/pangram/agentic-access/pangram-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/pangram-agentic-access.yml
- group: operate
  href: https://artifacts.apis.io/pangram/rate-limits/pangram-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/pangram-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/pangram/plans/pangram-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/pangram-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/pangram/rules/pangram-rules.yml
  title: ''
  type: Spectral
  url: rules/pangram-rules.yml
- group: design
  href: https://artifacts.apis.io/pangram/json-ld/pangram-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/pangram-context.jsonld
- group: design
  href: https://artifacts.apis.io/pangram/vocabulary/pangram-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/pangram-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/pangram/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/pangram/data-model/pangram-data-model.yml
  title: ''
  type: DataModel
  url: data-model/pangram-data-model.yml
- group: design
  href: https://artifacts.apis.io/pangram/conventions/pangram-conventions.yml
  title: ''
  type: Conventions
  url: conventions/pangram-conventions.yml
- group: auth
  title: ''
  type: Compliance
  url: https://trust.pangram.com/
- group: operate
  href: https://artifacts.apis.io/pangram/lifecycle/pangram-lifecycle.yml
  title: ''
  type: Deprecation
  url: lifecycle/pangram-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/pangram/lifecycle/pangram-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/pangram-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/pangram/errors/pangram-error-codes.yml
  title: ''
  type: ErrorCatalog
  url: errors/pangram-error-codes.yml
- group: design
  href: https://artifacts.apis.io/pangram/errors/pangram-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/pangram-problem-types.yml
- group: design
  href: https://artifacts.apis.io/pangram/conformance/pangram-conformance.yml
  title: ''
  type: Conformance
  url: conformance/pangram-conformance.yml
- group: other
  href: https://artifacts.apis.io/pangram/overlays/pangram-file-upload-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/pangram-file-upload-overlay.yaml
- group: agent
  href: https://artifacts.apis.io/pangram/llms/pangram-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/pangram-llms.txt
- group: other
  href: https://artifacts.apis.io/pangram/a2a/pangram-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/pangram-a2a.yml
- group: build
  href: https://artifacts.apis.io/pangram/mcp/pangram-tool-crosswalk.yml
  title: ''
  type: X-ToolCrosswalk
  url: mcp/pangram-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/pangram/mcp/pangram-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/pangram-mcp.yml
- group: agent
  href: https://artifacts.apis.io/pangram/well-known/pangram-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/pangram-well-known.yml
- group: other
  href: https://artifacts.apis.io/pangram/hosts/pangram-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/pangram-hosts.yml
- group: build
  href: https://artifacts.apis.io/pangram/integrations/pangram-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/pangram-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/pangram/vendors/pangram-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/pangram-vendors.yml
- group: build
  href: https://artifacts.apis.io/pangram/packages/pangram-packages.yml
  title: ''
  type: SDKs
  url: packages/pangram-packages.yml
- group: build
  href: https://artifacts.apis.io/pangram/packages/pangram-packages.yml
  title: ''
  type: Packages
  url: packages/pangram-packages.yml
- group: auth
  href: https://artifacts.apis.io/pangram/authentication/pangram-authentication.yml
  title: ''
  type: Authentication
  url: authentication/pangram-authentication.yml
- group: company
  title: ''
  type: Website
  url: https://www.pangram.com/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://www.pangram.com/solutions/api
- group: docs
  title: ''
  type: Documentation
  url: https://docs.pangram.com/
- group: docs
  title: ''
  type: APIReference
  url: https://docs.pangram.com/api-reference/introduction
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.pangram.com/quickstart
- group: operate
  title: ''
  type: Support
  url: https://www.pangram.com/contact-us
- group: company
  title: ''
  type: Blog
  url: https://www.pangram.com/research
- group: company
  title: ''
  type: Newsroom
  url: https://www.pangram.com/press
- group: company
  title: ''
  type: About
  url: https://www.pangram.com/about-us
- group: commercial
  title: ''
  type: Pricing
  url: https://www.pangram.com/pricing
- group: start
  title: ''
  type: SignUp
  url: https://www.pangram.com/signup
- group: start
  title: ''
  type: Login
  url: https://www.pangram.com/login
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.pangram.com/terms-of-service
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.pangram.com/privacy-policy
- group: operate
  title: ''
  type: StatusPage
  url: https://status.pangram.com
- group: auth
  title: ''
  type: TrustCenterPage
  url: https://trust.pangram.com/
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/pangramlabs/
- group: other
  title: ''
  type: X
  url: https://x.com/pangram
- group: auth
  href: https://artifacts.apis.io/pangram/security/pangram-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/pangram-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/pangram/security/pangram-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/pangram-domain-security.yml
created: '2026-12-20'
description: 'Pangram (Pangram Labs) builds AI-generated content detection: its detector identifies text written by large language models such as ChatGPT, Claude and Gemini in essays, articles and documents, with third-party verified results. Developers can add AI detection to products, review queues and high-volume content workflows through the Pangram AI detection REST API, documented at docs.pangram.com. Backed by Menlo Ventures.'
image: https://pangram-public.s3.us-east-1.amazonaws.com/web/Home+Page/og-pangram.png
json_schemas:
- name: FileUploadResult
  property_count: 1
  slug: pangram-file-upload-result
- name: VideoTaskFailedResponse
  property_count: 3
  slug: pangram-video-task-failed-response
- name: VideoTaskProcessingResponse
  property_count: 2
  slug: pangram-video-task-processing-response
- name: VideoTaskPublicFailedResponse
  property_count: 5
  slug: pangram-video-task-public-failed-response
- name: VideoTaskPublicProcessingResponse
  property_count: 4
  slug: pangram-video-task-public-processing-response
- name: VideoTaskPublicSucceededResponse
  property_count: 26
  slug: pangram-video-task-public-succeeded-response
- name: VideoTaskSucceededResponse
  property_count: 23
  slug: pangram-video-task-succeeded-response
jsonld:
- class_count: 40
  name: Pangram Context
  property_count: 91
  slug: pangram-context
layout: provider
mcp_servers:
- description: Hosted Model Context Protocol server that connects Pangram AI-writing detection and similarity checking to MCP-compatible assistants (Claude, ChatGPT) and agent platforms. Sign-in uses OAuth; usage is
  name: Pangram MCP Server
  slug: pangram-mcp-server
modified: '2026-12-20'
name: Pangram
nav: Providers
network: true
overview: 'Pangram publishes 2 API contracts, indexed on the [APIs.io](https://apis.io/) network as 5 APIs, including Pangram File Upload API, Video tasks API, and 3 more. Tagged areas include Company, AI Detection, Artificial Intelligence, Content Authenticity, and Education.


  The Pangram catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Pangram''s developer surface includes authentication, documentation, API reference, getting-started guide, support, engineering blog, pricing, and 40 more developer resources.'
plans:
- name: Pangram Plans Pricing
  plan_count: 4
  slug: pangram-plans-pricing
random_paper: 22
rate_limits:
- limit_count: 2
  name: Pangram Rate Limits
  slug: pangram-rate-limits
rules:
- authorship: generated
  effective_rule_count: 84
  extends:
  - spectral:oas
  name: Pangram API Rules
  rule_count: 43
  severity_counts:
    error: 41
    hint: 0
    info: 1
    warn: 1
  slug: pangram-rules
score:
  band: strong
  composite: 65.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.66
      facet: regulatory
      mean: 18.4
      score: 22.8
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 65.18
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 65.14
  coverage:
    artifact_dirs: 28
    catalog_earned: 82.8
    catalog_earned_first_party: 20.0
    catalog_gap: 32.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 74.5
    contract_governance: 35.6
    contract_quality: 76.7
    developer_ergonomics: 64.5
    discoverability: 86.7
    operational_transparency: 40.5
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
      marker_coverage: 100.0
      total: 2
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Education & Research
    regime_id: education
    score: 22.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: true
    score: 0.0
security:
- kind: authentication
  name: Pangram Authentication
  slug: pangram-authentication
  summary_line: apiKey · 1 scheme
- kind: domain-security
  name: Pangram Domain Security
  slug: pangram-domain-security
  summary_line: TLSv1.3 · DMARC
- kind: trust-center
  name: Pangram Trust Center
  slug: pangram-trust-center
  summary_line: SOC 2, HIPAA, GDPR
skill_count: 2
skills:
- name: pangram-detect-ai-in-video
  slug: pangram-detect-ai-in-video
  url: https://artifacts.apis.io/pangram/skills/pangram-detect-ai-in-video.md
- name: pangram-upload-files-for-detection
  slug: pangram-upload-files-for-detection
  url: https://artifacts.apis.io/pangram/skills/pangram-upload-files-for-detection.md
slug: pangram
tags:
- Company
- AI Detection
- Artificial Intelligence
- Content Authenticity
- Education
- Machine Learning
- REST API
website: https://www.pangram.com/
---
