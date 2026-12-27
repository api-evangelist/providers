---
access_model:
  confidence: high
  label: Paid
  onboarding: unknown
  pricing: paid
  public: false
  source:
  - finops
  - authentication
  - rate-limits
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: false
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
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
    protected_resource_metadata: verified
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 27.0
  scored_at: '2026-12-26'
api_count: 2
apis:
- description: 'The CloudEagle API is an enterprise REST surface that exposes the same SaaS-management primitives as the web app: discovered applications, licenses and usage, identity and access state, onboarding/off'
  name: CloudEagle API
  slug: cloudeagle-api
- description: A live, OAuth-protected Model Context Protocol server CloudEagle serves from its own hostname mcp.cloudeagle.ai, letting IT, security, finance and procurement teams query their live SaaS, AI-applicati
  name: CloudEagle.ai MCP Server
  slug: cloudeagle-mcp
artifact_total: 8
common:
- group: commercial
  href: https://artifacts.apis.io/cloudeagle/finops/cloudeagle-finops.yml
  title: ''
  type: FinOps
  url: finops/cloudeagle-finops.yml
- group: company
  title: ''
  type: BlogRSS
  url: https://www.cloudeagle.ai/blogs/rss.xml
- group: auth
  href: https://artifacts.apis.io/cloudeagle/security/cloudeagle-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/cloudeagle-domain-security.yml
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/cloudeagle
- group: company
  title: ''
  type: Website
  url: https://www.cloudeagle.ai/
- group: build
  title: ''
  type: Integrations
  url: https://www.cloudeagle.ai/integrations
- group: other
  title: ''
  type: Resources
  url: https://www.cloudeagle.ai/resources/guides-and-reports
- group: other
  title: ''
  type: SaaSManagement
  url: https://www.cloudeagle.ai/product/saas-management
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.cloudeagle.ai/privacy-policy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.cloudeagle.ai/terms-and-conditions
- group: commercial
  title: ''
  type: Pricing
  url: https://www.cloudeagle.ai/pricing
- group: company
  title: ''
  type: Blog
  url: https://www.cloudeagle.ai/blogs
- group: operate
  title: ''
  type: Support
  url: https://www.cloudeagle.ai/contact
- group: start
  title: ''
  type: SignUp
  url: https://www.cloudeagle.ai/free-trial
- group: start
  title: ''
  type: GettingStarted
  url: https://www.cloudeagle.ai/how-it-works
- group: auth
  title: ''
  type: Compliance
  url: https://www.cloudeagle.ai/compliance/soc-2
- group: agent
  href: https://artifacts.apis.io/cloudeagle/llms/cloudeagle-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/cloudeagle-llms.txt
- group: agent
  href: https://artifacts.apis.io/cloudeagle/well-known/cloudeagle-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/cloudeagle-well-known.yml
- group: agent
  href: https://artifacts.apis.io/cloudeagle/mcp/cloudeagle-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/cloudeagle-mcp.yml
- group: auth
  href: https://artifacts.apis.io/cloudeagle/authentication/cloudeagle-authentication.yml
  title: ''
  type: Authentication
  url: authentication/cloudeagle-authentication.yml
- group: design
  href: https://artifacts.apis.io/cloudeagle/conventions/cloudeagle-conventions.yml
  title: ''
  type: Conventions
  url: conventions/cloudeagle-conventions.yml
- group: design
  href: https://artifacts.apis.io/cloudeagle/errors/cloudeagle-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/cloudeagle-problem-types.yml
- group: design
  href: https://artifacts.apis.io/cloudeagle/conformance/cloudeagle-conformance.yml
  title: ''
  type: Conformance
  url: conformance/cloudeagle-conformance.yml
- group: operate
  href: https://artifacts.apis.io/cloudeagle/changelog/cloudeagle-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/cloudeagle-changelog.yml
- group: design
  href: https://artifacts.apis.io/cloudeagle/lifecycle/cloudeagle-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/cloudeagle-lifecycle.yml
- group: build
  href: https://artifacts.apis.io/cloudeagle/packages/cloudeagle-packages.yml
  title: ''
  type: Packages
  url: packages/cloudeagle-packages.yml
- group: commercial
  href: https://artifacts.apis.io/cloudeagle/plans/cloudeagle-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/cloudeagle-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/cloudeagle/rate-limits/cloudeagle-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/cloudeagle-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/cloudeagle/terms/cloudeagle-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/cloudeagle-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/cloudeagle/privacy/cloudeagle-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/cloudeagle-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/cloudeagle/eligibility/cloudeagle-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/cloudeagle-eligibility.yml
created: '2026-03-16'
description: CloudEagle.ai is an AI-powered SaaS management, procurement and identity governance platform that helps IT, security, finance and procurement teams discover, govern, optimize and renew their SaaS and AI application portfolio. It offers application discovery via 500+ integrations with SSO, HRIS, finance and CASB systems; license harvesting and spend optimization; access governance with automated access reviews; onboarding/offboarding automation; procurement and renewal orchestration; and shadow IT/shadow AI detection. CloudEagle exposes an enterprise API at api.cloudeagle.ai whose endpoints and credentials are provisioned to customers in-product rather than on a public docs site, and it operates a live OAuth-protected Model Context Protocol server at mcp.cloudeagle.ai that lets teams query their SaaS, AI, licence, contract and identity data from Claude, ChatGPT, Gemini or Copilot. That MCP server is the only machine-readable surface CloudEagle publishes.
finops:
- has_sources: false
  method: generated
  name: CloudEagle.ai Finops
  primary_unit: request
  service_category: API
  slug: cloudeagle-finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/cloudeagle.png
layout: provider
mcp_servers:
- description: A live, OAuth-protected Model Context Protocol server served from CloudEagle's own hostname mcp.cloudeagle.ai. CloudEagle announced it publicly as a way for IT, Security, Finance and Procurement teams
  name: CloudEagle.ai MCP Server
  slug: cloudeagle-ai-mcp-server
modified: '2026-10-06'
name: CloudEagle.ai
nav: Providers
network: true
overview: 'CloudEagle.ai is listed with 2 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Access Governance, Cost Optimization, License Management, Procurement, and SaaS Management.


  CloudEagle.ai''s developer surface includes pricing, engineering blog, support, signup flow, getting-started guide, authentication, changelog, and 24 more developer resources.'
plans:
- name: CloudEagle.ai Plans Pricing
  plan_count: 0
  slug: cloudeagle-plans-pricing
random_paper: 5
rate_limits:
- limit_count: 0
  name: CloudEagle.ai Rate Limits
  slug: cloudeagle-rate-limits
score:
  band: thin
  composite: 32.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.39
      facet: regulatory
      mean: 15.1
      score: 24.4
      weight: 0.15
    base: 31.48
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 32.88
  coverage:
    artifact_dirs: 22
    catalog_earned: 37.0
    catalog_earned_first_party: 0.0
    catalog_gap: 78.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 53.2
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 46.5
    discoverability: 75.0
    operational_transparency: 14.3
  previous_composite: 32.9
  provenance:
    conformance: first-party
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 24.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/cloudeagle/cloudeagle-2026-06-20T174549.png
security:
- kind: authentication
  name: CloudEagle.ai Authentication
  slug: cloudeagle-authentication
  summary_line: 2 schemes
- kind: domain-security
  name: CloudEagle.ai Domain Security
  slug: cloudeagle-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
slug: cloudeagle
tags:
- Access Governance
- Cost Optimization
- License Management
- Procurement
- SaaS Management
- Shadow AI
- Shadow IT
- Software Procurement
- Vendor Management
website: https://www.cloudeagle.ai/
---
