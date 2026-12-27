---
access_model:
  confidence: high
  gated: none
  gated_source:
  - onboarding
  label: Free · Self-serve signup
  onboarding: self-serve
  pricing: free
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
  band: agent-ready
  band_gated_from: agent-native
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: self
    auth_clarity: served
    cli: na
    consent_identity: signal
    delegated_identity: served
    dns_aid_index: true
    dry_run_mode: true
    dynamic_client_registration: true
    error_semantics: verified
    event_surface_described: false
    idempotency: false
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
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 59.8
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 45
  human_in_the_loop: 0
  name: Youth4work Agentic Access
  operation_count: 73
  slug: youth4work-com-agentic-access
  summary_line: 73 operations · 45 acting
api_count: 1
apis:
- description: Remote Model Context Protocol server (Streamable HTTP) that lets an AI agent act on the signed-in user's Youth4work account with OAuth 2.1 (authorization code + PKCE, dynamic client registration), plu
  name: Youth4work MCP Server
  slug: youth4work-mcp-server
- baseURL: https://mcp.youth4work.com
  baseurl_source: declared
  description: Employer / recruiter accounts
  name: Youth4work Employer API
  slug: youth4work-com-employer-api
- baseURL: https://mcp.youth4work.com
  baseurl_source: declared
  description: Public read-only data, no sign-in
  name: Youth4work Public API
  slug: youth4work-com-public-api
- baseURL: https://mcp.youth4work.com
  baseurl_source: declared
  description: Job seeker accounts
  name: Youth4work Seeker API
  slug: youth4work-com-seeker-api
artifact_total: 16
common:
- group: agent
  href: https://artifacts.apis.io/youth4work-com/agentic-access/youth4work-com-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/youth4work-com-agentic-access.yml
- group: operate
  href: https://artifacts.apis.io/youth4work-com/rate-limits/youth4work-com-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/youth4work-com-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/youth4work-com/plans/youth4work-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/youth4work-com-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/youth4work-com/rules/youth4work-com-rules.yml
  title: ''
  type: Spectral
  url: rules/youth4work-com-rules.yml
- group: design
  href: https://artifacts.apis.io/youth4work-com/json-ld/youth4work-com-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/youth4work-com-context.jsonld
- group: design
  href: https://artifacts.apis.io/youth4work-com/vocabulary/youth4work-com-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/youth4work-com-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/youth4work-com/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/youth4work-com/data-model/youth4work-com-data-model.yml
  title: ''
  type: DataModel
  url: data-model/youth4work-com-data-model.yml
- group: design
  href: https://artifacts.apis.io/youth4work-com/conventions/youth4work-com-conventions.yml
  title: ''
  type: Conventions
  url: conventions/youth4work-com-conventions.yml
- group: operate
  title: ''
  type: StatusPage
  url: https://mcp.youth4work.com/health
- group: design
  href: https://artifacts.apis.io/youth4work-com/lifecycle/youth4work-com-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/youth4work-com-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/youth4work-com/errors/youth4work-com-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/youth4work-com-problem-types.yml
- group: design
  href: https://artifacts.apis.io/youth4work-com/conformance/youth4work-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/youth4work-com-conformance.yml
- group: other
  href: https://artifacts.apis.io/youth4work-com/overlays/youth4work-com-agent-api-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/youth4work-com-agent-api-overlay.yaml
- group: agent
  href: https://artifacts.apis.io/youth4work-com/llms/youth4work-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/youth4work-com-llms.txt
- group: build
  href: https://artifacts.apis.io/youth4work-com/mcp/youth4work-com-tool-crosswalk.yml
  title: ''
  type: X-ToolCrosswalk
  url: mcp/youth4work-com-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/youth4work-com/mcp/youth4work-com-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/youth4work-com-mcp.yml
- group: agent
  href: https://artifacts.apis.io/youth4work-com/well-known/youth4work-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/youth4work-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/youth4work-com/hosts/youth4work-com-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/youth4work-com-hosts.yml
- group: build
  href: https://artifacts.apis.io/youth4work-com/integrations/youth4work-com-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/youth4work-com-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/youth4work-com/vendors/youth4work-com-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/youth4work-com-vendors.yml
- group: auth
  href: https://artifacts.apis.io/youth4work-com/scopes/youth4work-com-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/youth4work-com-scopes.yml
- group: auth
  href: https://artifacts.apis.io/youth4work-com/authentication/youth4work-com-authentication.yml
  title: ''
  type: Authentication
  url: authentication/youth4work-com-authentication.yml
- group: company
  title: ''
  type: Website
  url: https://www.youth4work.com/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://mcp.youth4work.com/
- group: docs
  title: ''
  type: Documentation
  url: https://mcp.youth4work.com/docs
- group: docs
  title: ''
  type: APIReference
  url: https://mcp.youth4work.com/openapi.json
- group: start
  title: ''
  type: GettingStarted
  url: https://blogs.youth4work.com/ai-agents/
- group: company
  title: ''
  type: Blog
  url: https://blogs.youth4work.com/
- group: operate
  title: ''
  type: Support
  url: https://mcp.youth4work.com/docs#support
- group: commercial
  title: ''
  type: Pricing
  url: https://mcp.youth4work.com/commerce.md
- group: commercial
  title: ''
  type: TermsOfService
  url: https://mcp.youth4work.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://mcp.youth4work.com/privacy
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/youth4work-com/
- group: other
  title: ''
  type: X
  url: https://x.com/Youth4work
- group: learn
  title: ''
  type: YouTube
  url: https://www.youtube.com/@youth4work
- group: company
  title: ''
  type: Instagram
  url: https://www.instagram.com/youth4work/
- group: auth
  href: https://artifacts.apis.io/youth4work-com/security/youth4work-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/youth4work-com-domain-security.yml
- group: other
  title: ''
  type: DataSubjectRequest
  url: https://mcp.youth4work.com/privacy
created: '2026-12-24'
description: 'Youth4work is an Indian skills-assessment and careers network: job seekers and students take free online talent tests (yTests) and exam mock tests, publish assessed public profiles and find jobs and internships, while employers search assessed talent, post jobs and run custom assessments. For AI agents it runs an OAuth 2.1 MCP server and the same tools as a REST API described by a published OpenAPI 3.1 contract, an anonymous read-only public MCP server, agent sign-up via auth.md, and agentic checkout for employer plans over UCP and ACP.'
image: https://mcp.youth4work.com/icon-512.png
jsonld:
- class_count: 1
  name: Youth4Work Com Context
  property_count: 1
  slug: youth4work-com-context
layout: provider
mcp_servers:
- description: Remote MCP server at mcp.youth4work.com requiring OAuth; 73 tools listed.
  name: Youth4work MCP server
  slug: youth4work
modified: '2026-12-24'
name: Youth4work
nav: Providers
network: true
overview: 'Youth4work publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 4 APIs, including Employer API, Public API, Seeker API, and 1 more. Tagged areas include Company, Careers, Job, Recruiting, and Skills Assessment.


  The Youth4work catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Youth4work''s developer surface includes authentication, documentation, API reference, getting-started guide, engineering blog, support, pricing, and 32 more developer resources.'
plans:
- name: Youth4work Plans Pricing
  plan_count: 2
  slug: youth4work-com-plans-pricing
random_paper: 36
rate_limits:
- limit_count: 16
  name: Youth4work Rate Limits
  slug: youth4work-com-rate-limits
rules:
- authorship: generated
  effective_rule_count: 102
  extends:
  - spectral:oas
  name: Youth4work API Rules
  rule_count: 61
  severity_counts:
    error: 59
    hint: 0
    info: 1
    warn: 1
  slug: youth4work-com-rules
scopes:
- name: Youth4work Scopes
  scope_count: 2
  slug: youth4work-com-scopes
  summary_line: 2 scopes · authorizationCode
score:
  band: strong
  composite: 58.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.32
      facet: regulatory
      mean: 18.4
      score: 33.9
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 56.45
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 58.07
  coverage:
    artifact_dirs: 26
    catalog_earned: 67.8
    catalog_earned_first_party: 20.0
    catalog_gap: 47.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 42.6
    contract_governance: 35.6
    contract_quality: 68.1
    developer_ergonomics: 62.8
    discoverability: 85.0
    operational_transparency: 42.9
  provenance:
    agentic_access: derived
    conformance: first-party
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 100.0
      total: 3
    mcp: first-party
    skills: first-party
  regulatory:
    applies: true
    matched_via: tags
    regime: Education & Research
    regime_id: education
    score: 33.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: true
    score: 0.0
security:
- kind: authentication
  name: Youth4work Authentication
  slug: youth4work-com-authentication
  summary_line: oauth2 · 1 scheme
- kind: domain-security
  name: Youth4work Domain Security
  slug: youth4work-com-domain-security
  summary_line: TLSv1.3 · DNSSEC · DMARC
skill_count: 3
skills:
- name: youth4work-agent-signup
  slug: youth4work-agent-signup
  url: https://artifacts.apis.io/youth4work-com/skills/youth4work-agent-signup.md
- name: youth4work-employer
  slug: youth4work-employer
  url: https://artifacts.apis.io/youth4work-com/skills/youth4work-employer.md
- name: youth4work-job-seeker
  slug: youth4work-job-seeker
  url: https://artifacts.apis.io/youth4work-com/skills/youth4work-job-seeker.md
slug: youth4work-com
tags:
- Company
- Careers
- Job
- Recruiting
- Skills Assessment
- Talent
- Education
- India
- MCP
- AI Agents
website: https://www.youth4work.com/
---
