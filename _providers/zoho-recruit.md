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
  band: agent-aware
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
    error_semantics: documented
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: documented
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: na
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
  score: 25.6
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 3
  human_in_the_loop: 0
  name: Zoho Recruit Agentic Access
  operation_count: 3
  slug: zoho-recruit-agentic-access
  summary_line: 3 operations · 3 acting
api_count: 1
apis:
- description: REST API for managing candidates, contacts, clients, job openings, interviews, attachments, notes, and custom modules in Zoho Recruit. Requests are authenticated with OAuth 2.0 tokens issued by the do
  name: Zoho Recruit REST API v2
  slug: rest-api-v2
- baseURL: https://recruit.zoho.com/recruit/v2
  baseurl_source: declared
  description: The Candidates API from Zoho Recruit — 1 operation(s) for candidates.
  name: Zoho Recruit Candidates API
  slug: zoho-recruit-candidates-api
- baseURL: https://recruit.zoho.com/recruit/v2
  baseurl_source: declared
  description: The Job Openings API from Zoho Recruit — 1 operation(s) for job openings.
  name: Zoho Recruit Job Openings API
  slug: zoho-recruit-job-openings-api
- baseURL: https://recruit.zoho.com/recruit/v2
  baseurl_source: declared
  description: The Zoho Recruit API API from Zoho Recruit — 1 operation(s) for zoho recruit api.
  name: Zoho Recruit Zoho Recruit API
  slug: zoho-recruit-zoho-recruit-api-api
- description: Remote Model Context Protocol server that connects AI tools (Claude, Cursor, VS Code, Windsurf) to Zoho Recruit candidates, job openings and pipelines, configured through Zoho MCP, which issues each u
  name: Zoho Recruit MCP
  slug: zoho-recruit-mcp
artifact_total: 17
collections:
- collection_type: open
  name: Zoho Recruit Candidates API
  slug: open-zoho-recruit-candidates-api
- collection_type: open
  name: Zoho Recruit Job Openings API
  slug: open-zoho-recruit-job-openings-api
- collection_type: open
  name: Zoho Recruit Zoho Recruit API API
  slug: open-zoho-recruit-zoho-recruit-api-api
common:
- group: start
  title: ''
  type: DeveloperPortal
  url: https://www.zoho.com/zia/developers/
- group: agent
  href: https://artifacts.apis.io/zoho-recruit/agentic-access/zoho-recruit-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/zoho-recruit-agentic-access.yml
- group: operate
  href: https://artifacts.apis.io/zoho-recruit/rate-limits/zoho-recruit-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/zoho-recruit-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/zoho-recruit/plans/zoho-recruit-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/zoho-recruit-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/zoho-recruit/rules/zoho-recruit-rules.yml
  title: ''
  type: Spectral
  url: rules/zoho-recruit-rules.yml
- group: design
  href: https://artifacts.apis.io/zoho-recruit/vocabulary/zoho-recruit-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/zoho-recruit-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/zoho-recruit/conventions/zoho-recruit-conventions.yml
  title: ''
  type: Conventions
  url: conventions/zoho-recruit-conventions.yml
- group: auth
  title: ''
  type: Security
  url: https://bugbounty.zohocorp.com/bb/info
- group: auth
  href: https://artifacts.apis.io/zoho-recruit/scopes/zoho-recruit-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/zoho-recruit-scopes.yml
- group: design
  href: https://artifacts.apis.io/zoho-recruit/lifecycle/zoho-recruit-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/zoho-recruit-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/zoho-recruit/errors/zoho-recruit-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/zoho-recruit-problem-types.yml
- group: design
  href: https://artifacts.apis.io/zoho-recruit/conformance/zoho-recruit-conformance.yml
  title: ''
  type: Conformance
  url: conformance/zoho-recruit-conformance.yml
- group: agent
  href: https://artifacts.apis.io/zoho-recruit/llms/zoho-recruit-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/zoho-recruit-llms.txt
- group: agent
  href: https://artifacts.apis.io/zoho-recruit/mcp/zoho-recruit-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/zoho-recruit-mcp.yml
- group: auth
  href: https://artifacts.apis.io/zoho-recruit/well-known/zoho-recruit-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/zoho-recruit-security.txt
- group: agent
  href: https://artifacts.apis.io/zoho-recruit/well-known/zoho-recruit-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/zoho-recruit-well-known.yml
- group: other
  href: https://artifacts.apis.io/zoho-recruit/hosts/zoho-recruit-hosts.yml
  title: ''
  type: Hosts
  url: hosts/zoho-recruit-hosts.yml
- group: build
  href: https://artifacts.apis.io/zoho-recruit/integrations/zoho-recruit-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/zoho-recruit-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/zoho-recruit/vendors/zoho-recruit-vendors.yml
  title: ''
  type: Vendors
  url: vendors/zoho-recruit-vendors.yml
- group: start
  title: ''
  type: SignUp
  url: https://www.zoho.com/signup.html
- group: auth
  href: https://artifacts.apis.io/zoho-recruit/authentication/zoho-recruit-authentication.yml
  title: ''
  type: Authentication
  url: authentication/zoho-recruit-authentication.yml
- group: other
  href: https://artifacts.apis.io/zoho-recruit/capabilities/zoho-recruit-capability-edges.yml
  title: Zoho Recruit Business Capability Map
  type: CapabilityMap
  url: capabilities/zoho-recruit-capability-edges.yml
- group: auth
  href: https://artifacts.apis.io/zoho-recruit/security/zoho-recruit-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/zoho-recruit-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/zoho-recruit/security/zoho-recruit-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/zoho-recruit-domain-security.yml
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/zoho
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/zohorecruit
- group: company
  title: ''
  type: Website
  url: https://www.zoho.com/recruit/
- group: docs
  title: ''
  type: Documentation
  url: https://www.zoho.com/recruit/developer-guide/apiv2/
- group: commercial
  title: ''
  type: Pricing
  url: https://www.zoho.com/recruit/pricing.html
- group: start
  title: ''
  type: Signup
  url: https://www.zoho.com/recruit/signup.html
- group: company
  title: ''
  type: Blog
  url: https://www.zoho.com/recruit/blog/feed/
- group: operate
  title: ''
  type: Support
  url: https://help.zoho.com/portal/en/home
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.zoho.com/terms.html
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.zoho.com/privacy.html
created: '2026-05-11'
description: Zoho Recruit is an end-to-end applicant tracking system (ATS) and recruitment CRM for staffing agencies, corporate HR teams, and recruiters, covering job posting, candidate sourcing, interview scheduling, and hiring workflows. The Zoho Recruit v2 REST API exposes candidates, contacts, clients, jobs, interviews, and custom modules for full programmatic recruiting integrations. Authentication uses Zoho OAuth 2.0 with domain-specific endpoints (.com, .eu, .in, .com.au, .com.cn, .jp).
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/zoho-recruit.png
layout: provider
mcp_servers:
- description: Zoho Recruit MCP is a standard integration layer that connects AI tools directly to your hiring workflows using the Model Context Protocol (MCP). It is configured through Zoho MCP (mcp.zoho.com), whic
  name: Zoho Recruit MCP
  slug: zoho-recruit-mcp
modified: '2026-11-25'
name: Zoho Recruit
nav: Providers
network: true
overview: 'Zoho Recruit publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 5 APIs, including Candidates API, Job Openings API, Zoho Recruit API, and 2 more. Tagged areas include Applicant Tracking, Recruiting, Recruitment CRM, Human Resources, and Zoho.


  The Zoho Recruit catalog on APIs.io includes 1 Spectral governance ruleset.


  Zoho Recruit''s developer surface includes signup flow, authentication, documentation, pricing, engineering blog, support, and 28 more developer resources.'
plans:
- name: Zoho Recruit Plans Pricing
  plan_count: 3
  slug: zoho-recruit-plans-pricing
random_paper: 19
rate_limits:
- limit_count: 5
  name: Zoho Recruit Rate Limits
  slug: zoho-recruit-rate-limits
rules:
- authorship: generated
  effective_rule_count: 74
  extends:
  - spectral:oas
  name: Zoho Recruit API Rules
  rule_count: 33
  severity_counts:
    error: 31
    hint: 0
    info: 1
    warn: 1
  slug: zoho-recruit-rules
scopes:
- name: Zoho Recruit Scopes
  scope_count: 28
  slug: zoho-recruit-scopes
  summary_line: 28 scopes
score:
  band: developing
  composite: 54.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 3.37
      facet: regulatory
      mean: 18.8
      score: 41.3
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 51.52
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 54.19
  coverage:
    artifact_dirs: 27
    catalog_earned: 66.8
    catalog_earned_first_party: 24.0
    catalog_gap: 48.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 61.7
    contract_governance: 22.0
    contract_quality: 52.7
    developer_ergonomics: 37.2
    discoverability: 85.0
    operational_transparency: 57.1
  previous_composite: 54.2
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 3
    mcp: first-party
  regulatory:
    applies: true
    matched_via: weak_tags
    regime: Employment & Payroll
    regime_id: employment_payroll
    score: 41.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/zoho-recruit/zoho-recruit-2026-06-20T201945.png
security:
- kind: authentication
  name: Zoho Recruit Authentication
  slug: zoho-recruit-authentication
  summary_line: apiKey · 2 schemes
- kind: domain-security
  name: Zoho Recruit Domain Security
  slug: zoho-recruit-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Zoho Recruit Vulnerability Disclosure
  slug: zoho-recruit-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: zoho-recruit
tags:
- Applicant Tracking
- Recruiting
- Recruitment CRM
- Human Resources
- Zoho
website: https://www.zoho.com/recruit/
---
