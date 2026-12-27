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
    agentic_access: false
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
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
  score: 25.2
  scored_at: '2026-12-26'
api_count: 2
apis:
- description: REST API for starting a CNAPS Studio Batch Run from your own code. The docs document one call, POST https://cnaps.ai/api/v1/batch-runs/run, sent as multipart form data (flow_id plus one or more files)
  name: CNAPS Studio REST API
  slug: cnaps-studio-rest-api
- description: Remote MCP server (Streamable HTTP) at https://mcp.cnaps.ai/mcp, listed on the MCP Registry as ai.cnaps/studio, that lets Claude, ChatGPT, n8n, Zapier and VS Code build and run CNAPS Studio flows acro
  name: CNAPS Studio MCP Server
  slug: cnaps-studio-mcp-server
artifact_total: 9
common:
- group: operate
  href: https://artifacts.apis.io/cnaps-ai/rate-limits/cnaps-ai-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/cnaps-ai-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/cnaps-ai/plans/cnaps-ai-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/cnaps-ai-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/cnaps-ai/changelog/cnaps-ai-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/cnaps-ai-changelog.yml
- group: design
  href: https://artifacts.apis.io/cnaps-ai/conventions/cnaps-ai-conventions.yml
  title: ''
  type: Conventions
  url: conventions/cnaps-ai-conventions.yml
- group: auth
  href: https://artifacts.apis.io/cnaps-ai/security/cnaps-ai-vulnerability-disclosure.yml
  title: ''
  type: Security
  url: security/cnaps-ai-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/cnaps-ai/authentication/cnaps-ai-authentication.yml
  title: ''
  type: Authentication
  url: authentication/cnaps-ai-authentication.yml
- group: auth
  href: https://artifacts.apis.io/cnaps-ai/scopes/cnaps-ai-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/cnaps-ai-scopes.yml
- group: design
  href: https://artifacts.apis.io/cnaps-ai/lifecycle/cnaps-ai-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/cnaps-ai-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/cnaps-ai/conformance/cnaps-ai-conformance.yml
  title: ''
  type: Conformance
  url: conformance/cnaps-ai-conformance.yml
- group: agent
  href: https://artifacts.apis.io/cnaps-ai/llms/cnaps-ai-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/cnaps-ai-llms.txt
- group: agent
  href: https://artifacts.apis.io/cnaps-ai/mcp/cnaps-ai-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/cnaps-ai-mcp.yml
- group: auth
  href: https://artifacts.apis.io/cnaps-ai/well-known/cnaps-ai-upp-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/cnaps-ai-upp-security.txt
- group: auth
  href: https://artifacts.apis.io/cnaps-ai/well-known/cnaps-ai-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/cnaps-ai-security.txt
- group: auth
  href: https://artifacts.apis.io/cnaps-ai/well-known/cnaps-ai-panosharp-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/cnaps-ai-panosharp-security.txt
- group: agent
  href: https://artifacts.apis.io/cnaps-ai/well-known/cnaps-ai-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/cnaps-ai-well-known.yml
- group: other
  href: https://artifacts.apis.io/cnaps-ai/hosts/cnaps-ai-hosts.yml
  title: ''
  type: Hosts
  url: hosts/cnaps-ai-hosts.yml
- group: build
  href: https://artifacts.apis.io/cnaps-ai/integrations/cnaps-ai-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/cnaps-ai-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/cnaps-ai/vendors/cnaps-ai-vendors.yml
  title: ''
  type: Vendors
  url: vendors/cnaps-ai-vendors.yml
- group: start
  title: ''
  type: Sandbox
  url: https://console.cnaps.ai/console/login
- group: auth
  href: https://artifacts.apis.io/cnaps-ai/security/cnaps-ai-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/cnaps-ai-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/cnaps-ai/security/cnaps-ai-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/cnaps-ai-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://cnaps.ai/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.cnaps.ai
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.cnaps.ai/quickstart
- group: docs
  title: ''
  type: APIReference
  url: https://docs.cnaps.ai/mcp-user-guide
- group: operate
  title: ''
  type: Support
  url: https://docs.cnaps.ai/faq
- group: company
  title: ''
  type: Blog
  url: https://cnaps.ai/blog
- group: commercial
  title: ''
  type: Pricing
  url: https://cnaps.ai/pricing
- group: start
  title: ''
  type: SignUp
  url: https://cnaps.ai/signup
- group: start
  title: ''
  type: Login
  url: https://cnaps.ai/signin
- group: commercial
  title: ''
  type: TermsOfService
  url: https://cnaps.ai/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://cnaps.ai/privacy
- group: company
  title: ''
  type: About
  url: https://cnaps.ai/about
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/cnaps-ai
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/cnaps-ai
- group: learn
  title: ''
  type: YouTube
  url: https://www.youtube.com/@cnaps-ai
- group: commercial
  href: https://artifacts.apis.io/cnaps-ai/terms/cnaps-ai-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/cnaps-ai-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/cnaps-ai/privacy/cnaps-ai-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/cnaps-ai-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/cnaps-ai/eligibility/cnaps-ai-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/cnaps-ai-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/cnaps-ai/ai-preferences/cnaps-ai-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/cnaps-ai-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/cnaps-ai/data-license/cnaps-ai-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/cnaps-ai-data-license.yml
created: '2026-11-04'
description: CNAPS.AI (CNAPS.ai Inc.) builds CNAPS Studio, a no-code AI workflow platform with 80+ built-in image, video, audio and text AI models chained in a visual node editor, run in batch, or called from a REST API and from MCP clients such as Claude (listed on the MCP Registry as ai.cnaps/studio). Its products also include PanoSharp (360-degree image and video upscaling), BlindSpot (AI photo redaction) and OnRAG (on-premises, air-gapped AI). The company describes itself as a visual AI startup founded by ex-Google and NVIDIA engineers.
image: https://cnaps.ai/images/og_default.png?v=2
layout: provider
mcp_servers:
- description: Official remote MCP server for CNAPS Studio (listed on the MCP Registry as ai.cnaps/studio). Lets Claude, ChatGPT, n8n, Zapier and VS Code build and run CNAPS Studio flows across 80+ AI models. Tool l
  name: CNAPS Studio MCP Server
  slug: cnaps-studio-mcp-server
modified: '2026-11-04'
name: CNAPS.AI
nav: Providers
network: true
overview: 'CNAPS.AI is listed with 2 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Artificial Intelligence, Generative AI, Workflow Automation, and No-Code.


  CNAPS.AI''s developer surface includes changelog, authentication, sandbox, documentation, getting-started guide, API reference, support, and 34 more developer resources.'
plans:
- name: CNAPS.AI Plans Pricing
  plan_count: 5
  slug: cnaps-ai-plans-pricing
random_paper: 20
rate_limits:
- limit_count: 2
  name: CNAPS.AI Rate Limits
  slug: cnaps-ai-rate-limits
scopes:
- name: CNAPS.AI Scopes
  scope_count: 9
  slug: cnaps-ai-scopes
  summary_line: 9 scopes
score:
  band: thin
  composite: 38.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.89
      facet: regulatory
      mean: 17.9
      score: 30.5
      weight: 0.15
    base: 36.35
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 38.24
  coverage:
    artifact_dirs: 24
    catalog_earned: 57.0
    catalog_earned_first_party: 20.0
    catalog_gap: 58.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 48.9
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 53.5
    discoverability: 75.0
    operational_transparency: 47.6
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 38.2
  provenance:
    conformance: first-party
    mcp: first-party
  regulatory:
    applies: true
    matched_via: residual_tags
    regime: AI & Biometrics
    regime_id: ai_biometrics
    score: 30.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: CNAPS.AI Authentication
  slug: cnaps-ai-authentication
  summary_line: 2 schemes
- kind: domain-security
  name: CNAPS.AI Domain Security
  slug: cnaps-ai-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: CNAPS.AI Vulnerability Disclosure
  slug: cnaps-ai-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: cnaps-ai
tags:
- Company
- Artificial Intelligence
- Generative AI
- Workflow Automation
- No-Code
- Image Generation
- Video Generation
- MCP
website: https://cnaps.ai/
---
