---
access_model:
  confidence: medium
  label: Enterprise
  onboarding: unknown
  pricing: enterprise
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
    agent_skills: false
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: bearer
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: verified
    event_surface_described: false
    idempotency: verified
    markdown_negotiation: na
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
    protected_resource_metadata: false
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 38.8
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 2
  human_in_the_loop: 0
  name: Loti AI Agentic Access
  operation_count: 4
  slug: goloti-agentic-access
  summary_line: 4 operations · 2 acting
api_count: 1
apis:
- baseURL: https://api.interchange.lotiai.com/v1
  baseurl_source: declared
  description: The Interchange API from Loti AI, for interchange.
  name: Loti AI Interchange API
  slug: goloti-interchange-api
artifact_total: 15
common:
- group: agent
  href: https://artifacts.apis.io/goloti/agentic-access/goloti-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/goloti-agentic-access.yml
- group: operate
  href: https://artifacts.apis.io/goloti/rate-limits/goloti-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/goloti-rate-limits.yml
- group: design
  href: https://artifacts.apis.io/goloti/rules/goloti-rules.yml
  title: ''
  type: Spectral
  url: rules/goloti-rules.yml
- group: design
  href: https://artifacts.apis.io/goloti/json-ld/goloti-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/goloti-context.jsonld
- group: design
  href: https://artifacts.apis.io/goloti/vocabulary/goloti-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/goloti-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/goloti/data-model/goloti-data-model.yml
  title: ''
  type: DataModel
  url: data-model/goloti-data-model.yml
- group: design
  href: https://artifacts.apis.io/goloti/conventions/goloti-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/goloti-conventions.yml
- group: design
  href: https://artifacts.apis.io/goloti/conventions/goloti-conventions.yml
  title: ''
  type: Conventions
  url: conventions/goloti-conventions.yml
- group: design
  href: https://artifacts.apis.io/goloti/lifecycle/goloti-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/goloti-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/goloti/errors/goloti-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/goloti-problem-types.yml
- group: design
  href: https://artifacts.apis.io/goloti/conformance/goloti-conformance.yml
  title: ''
  type: Conformance
  url: conformance/goloti-conformance.yml
- group: other
  href: https://artifacts.apis.io/goloti/overlays/goloti-interchange-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/goloti-interchange-overlay.yaml
- group: agent
  href: https://artifacts.apis.io/goloti/llms/goloti-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/goloti-llms.txt
- group: other
  href: https://artifacts.apis.io/goloti/a2a/goloti-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/goloti-a2a.yml
- group: build
  href: https://artifacts.apis.io/goloti/mcp/goloti-tool-crosswalk.yml
  title: ''
  type: ToolCrosswalk
  url: mcp/goloti-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/goloti/mcp/goloti-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/goloti-mcp.yml
- group: agent
  href: https://artifacts.apis.io/goloti/well-known/goloti-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/goloti-well-known.yml
- group: other
  href: https://artifacts.apis.io/goloti/hosts/goloti-hosts.yml
  title: ''
  type: Hosts
  url: hosts/goloti-hosts.yml
- group: other
  href: https://artifacts.apis.io/goloti/vendors/goloti-vendors.yml
  title: ''
  type: Vendors
  url: vendors/goloti-vendors.yml
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/lotillc
- group: docs
  title: ''
  type: APIReference
  url: https://docs.lotiai.com/api-reference/interchange/get-a-prompt-by-id
- group: auth
  href: https://artifacts.apis.io/goloti/authentication/goloti-authentication.yml
  title: ''
  type: Authentication
  url: authentication/goloti-authentication.yml
- group: auth
  href: https://artifacts.apis.io/goloti/security/goloti-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/goloti-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.lotiai.com/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.lotiai.com/
- group: other
  title: ''
  type: DeveloperSolutions
  url: https://www.lotiai.com/solutions/for-developers
- group: company
  title: ''
  type: Blog
  url: https://www.lotiai.com/blog
- group: operate
  title: ''
  type: HelpCenter
  url: https://www.lotiai.com/faqs
- group: operate
  title: ''
  type: Contact
  url: https://www.lotiai.com/contact-us
- group: start
  title: ''
  type: SignUp
  url: https://app.lotiai.com/get-started
- group: start
  title: ''
  type: Login
  url: https://app.lotiai.com/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.lotiai.com/terms-of-service
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.lotiai.com/privacy-policy
- group: other
  title: ''
  type: AcceptableUsePolicy
  url: https://www.lotiai.com/acceptable-use-policy
- group: company
  title: ''
  type: Careers
  url: https://www.lotiai.com/careers
- group: company
  title: ''
  type: Press
  url: https://www.lotiai.com/in-the-press
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/goloti/
- group: other
  title: ''
  type: X
  url: https://x.com/lotiapp
- group: company
  title: ''
  type: Instagram
  url: https://www.instagram.com/lotiapp/
created: '2026-12-16'
description: Loti AI (formerly Loti, goloti.com, which now redirects to lotiai.com) is a Khosla Ventures-backed digital identity protection company. It monitors the internet for AI impersonation, deepfakes, unauthorized likeness and voice use and fraud, and issues automated takedowns for individuals and public figures. For GenAI platforms it offers Interchange, an API that lets developers check prompts against rules set by talent and brand rights holders. A call returns clearance status, price and licensing terms, and Loti AI enforces removal of unlicensed use. The Interchange API is documented publicly at docs.lotiai.com with an OpenAPI contract; API keys are issued by Loti on request.
image: https://cdn.prod.website-files.com/67869d6cda2764c1d1def126/6786acc7d7b4b262adc85fbb_Loti.jpg
json_schemas:
- name: GeneratedContentAcceptedResponse
  property_count: 1
  slug: goloti-generated-content-accepted-response
- name: GeneratedContentStatusResponse
  property_count: 0
  slug: goloti-generated-content-status-response
- name: GetPromptResponse
  property_count: 19
  slug: goloti-get-prompt-response
- name: PostGeneratedContentBody
  property_count: 4
  slug: goloti-post-generated-content-body
- name: PostPromptResponse
  property_count: 19
  slug: goloti-post-prompt-response
- name: PromptAsyncJobId
  property_count: 0
  slug: goloti-prompt-async-job-id
jsonld:
- class_count: 31
  name: Goloti Context
  property_count: 39
  slug: goloti-context
layout: provider
mcp_servers:
- description: Hosted MCP server for the Loti Interchange documentation (Mintlify-hosted docs at docs.lotiai.com). It is advertised by the docs site's contextual menu ("mcp" option) and exposes documentation search,
  name: Loti Interchange Docs MCP Server
  slug: loti-interchange-docs-mcp-server
modified: '2026-12-16'
name: Loti AI
nav: Providers
network: true
overview: 'Loti AI publishes 1 API contract indexed on the [APIs.io](https://apis.io/) network: Interchange API. Tagged areas include Company, Artificial Intelligence, Deepfake Detection, Digital Identity, and Identity Protection.


  The Loti AI catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Loti AI''s developer surface includes API reference, authentication, documentation, engineering blog, signup flow, and 34 more developer resources.'
plans:
- name: Loti AI Plans Pricing
  plan_count: 0
  slug: goloti-plans-pricing
random_paper: 14
rate_limits:
- limit_count: 2
  name: Loti AI Rate Limits
  slug: goloti-rate-limits
rules:
- authorship: generated
  effective_rule_count: 87
  extends:
  - spectral:oas
  name: Loti AI API Rules
  rule_count: 46
  severity_counts:
    error: 44
    hint: 0
    info: 1
    warn: 1
  slug: goloti-rules
score:
  band: developing
  composite: 42.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.06
      facet: regulatory
      mean: 17.9
      score: 18.3
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 43.52
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 42.88
  coverage:
    artifact_dirs: 27
    catalog_earned: 70.8
    catalog_earned_first_party: 8.0
    catalog_gap: 44.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 3.0
  facets:
    access_clarity: 27.7
    contract_governance: 22.0
    contract_quality: 70.4
    developer_ergonomics: 34.9
    discoverability: 76.7
    operational_transparency: 23.8
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 39.9
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 100.0
      total: 1
    mcp: first-party
  regulatory:
    applies: true
    matched_via: residual_tags
    regime: AI & Biometrics
    regime_id: ai_biometrics
    score: 18.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
security:
- kind: authentication
  name: Loti AI Authentication
  slug: goloti-authentication
  summary_line: apiKey · 1 scheme
- kind: domain-security
  name: Loti AI Domain Security
  slug: goloti-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: goloti
tags:
- Company
- Artificial Intelligence
- Deepfake Detection
- Digital Identity
- Identity Protection
- Likeness Licensing
- Content Takedown
- Privacy
website: https://www.lotiai.com/
---
