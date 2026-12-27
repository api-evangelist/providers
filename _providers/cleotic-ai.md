---
access_model:
  confidence: high
  gated: none
  gated_source:
  - onboarding
  label: Paid (free trial) · Self-serve signup
  onboarding: self-serve
  pricing: paid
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
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: false
    agentic_commerce: false
    auth_clarity: served
    cli: three_quarters
    consent_identity: signal
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: documented
    event_surface_described: false
    idempotency: documented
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
    unattended_agent_grants: served
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 37.0
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Remote MCP server (Streamable HTTP) that lets Claude, Claude Code, ChatGPT, Cursor and other MCP clients act as the signed-in user inside a Cleotic organisation, reading brands, studies, visibility me
  name: Cleotic Connected Agents MCP Server
  slug: cleotic-connected-agents-mcp
artifact_total: 8
common:
- group: operate
  href: https://artifacts.apis.io/cleotic-ai/rate-limits/cleotic-ai-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/cleotic-ai-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/cleotic-ai/plans/cleotic-ai-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/cleotic-ai-plans-pricing.yml
- group: build
  href: https://artifacts.apis.io/cleotic-ai/cli/cleotic-ai-cli.yml
  title: ''
  type: CLI
  url: cli/cleotic-ai-cli.yml
- group: operate
  href: https://artifacts.apis.io/cleotic-ai/changelog/cleotic-ai-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/cleotic-ai-changelog.yml
- group: design
  href: https://artifacts.apis.io/cleotic-ai/conventions/cleotic-ai-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/cleotic-ai-conventions.yml
- group: design
  href: https://artifacts.apis.io/cleotic-ai/conventions/cleotic-ai-conventions.yml
  title: ''
  type: Conventions
  url: conventions/cleotic-ai-conventions.yml
- group: auth
  href: https://artifacts.apis.io/cleotic-ai/security/cleotic-ai-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/cleotic-ai-trust-center.yml
- group: auth
  title: ''
  type: Security
  url: https://cleotic.ai/trust
- group: auth
  href: https://artifacts.apis.io/cleotic-ai/security/cleotic-ai-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/cleotic-ai-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/cleotic-ai/authentication/cleotic-ai-authentication.yml
  title: ''
  type: Authentication
  url: authentication/cleotic-ai-authentication.yml
- group: design
  href: https://artifacts.apis.io/cleotic-ai/lifecycle/cleotic-ai-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/cleotic-ai-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/cleotic-ai/errors/cleotic-ai-error-codes.yml
  title: ''
  type: ErrorCatalog
  url: errors/cleotic-ai-error-codes.yml
- group: design
  href: https://artifacts.apis.io/cleotic-ai/conformance/cleotic-ai-conformance.yml
  title: ''
  type: Conformance
  url: conformance/cleotic-ai-conformance.yml
- group: agent
  href: https://artifacts.apis.io/cleotic-ai/llms/cleotic-ai-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/cleotic-ai-llms.txt
- group: agent
  href: https://artifacts.apis.io/cleotic-ai/mcp/cleotic-ai-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/cleotic-ai-mcp.yml
- group: agent
  href: https://artifacts.apis.io/cleotic-ai/well-known/cleotic-ai-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/cleotic-ai-well-known.yml
- group: other
  href: https://artifacts.apis.io/cleotic-ai/hosts/cleotic-ai-hosts.yml
  title: ''
  type: Hosts
  url: hosts/cleotic-ai-hosts.yml
- group: build
  href: https://artifacts.apis.io/cleotic-ai/integrations/cleotic-ai-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/cleotic-ai-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/cleotic-ai/vendors/cleotic-ai-vendors.yml
  title: ''
  type: Vendors
  url: vendors/cleotic-ai-vendors.yml
- group: build
  href: https://artifacts.apis.io/cleotic-ai/packages/cleotic-ai-packages.yml
  title: ''
  type: SDKs
  url: packages/cleotic-ai-packages.yml
- group: build
  href: https://artifacts.apis.io/cleotic-ai/packages/cleotic-ai-packages.yml
  title: ''
  type: Packages
  url: packages/cleotic-ai-packages.yml
- group: auth
  href: https://artifacts.apis.io/cleotic-ai/security/cleotic-ai-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/cleotic-ai-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://cleotic.ai/
- group: docs
  title: ''
  type: Documentation
  url: https://cleotic.ai/docs
- group: start
  title: ''
  type: GettingStarted
  url: https://cleotic.ai/docs/getting-started/quick-start
- group: company
  title: ''
  type: Blog
  url: https://cleotic.ai/blog
- group: operate
  title: ''
  type: ChangeLog
  url: https://cleotic.ai/blog/category/changelog
- group: commercial
  title: ''
  type: Pricing
  url: https://cleotic.ai/pricing
- group: start
  title: ''
  type: SignUp
  url: https://cleotic.ai/sign-up
- group: start
  title: ''
  type: Login
  url: https://cleotic.ai/sign-in
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://cleotic.ai/privacy
- group: auth
  title: ''
  type: TrustCenter
  url: https://cleotic.ai/trust
- group: other
  title: ''
  type: SubProcessors
  url: https://cleotic.ai/subprocessors
- group: operate
  title: ''
  type: StatusPage
  url: https://status.cleotic.ai/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/Cleotic
- group: build
  title: ''
  type: GitHubRepository
  url: https://github.com/Cleotic/cleotic-cli
- group: build
  title: ''
  type: CLI
  url: https://cleotic.sh/
- group: agent
  title: ''
  type: LLMsTxt
  url: https://cleotic.ai/llms.txt
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/cleotic/
- group: other
  title: ''
  type: X
  url: https://x.com/cleoticai
- group: other
  href: https://artifacts.apis.io/cleotic-ai/privacy/cleotic-ai-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/cleotic-ai-privacy-policy.yml
created: '2026-11-04'
description: Cleotic is an AI visibility platform, made by General Dataworks DWC-LLC (Dubai South free zone, UAE), that tracks what AI assistants such as ChatGPT, Claude and Gemini, plus Google AI Overviews and AI Mode, say in answer to the questions a brand's buyers ask. It finds answer gaps, helps create content and send drafts to WordPress or Contentful, and measures AI crawler requests, AI referrals, share of voice, sentiment, citations and visibility changes. It offers a CLI and a Connected Agents MCP integration.
image: https://cleotic.ai/og
layout: provider
mcp_servers:
- description: 'Official hosted remote MCP server (Streamable HTTP) that lets an MCP client act as the signed-in user inside one Cleotic organisation: reading brands, answers, citations, readiness, AI traffic and the'
  name: Cleotic Connected Agents MCP Server
  slug: cleotic-connected-agents-mcp-server
modified: '2026-11-04'
name: Cleotic
nav: Providers
network: true
overview: 'Cleotic is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, AI Visibility, Answer Engine Optimization, Generative Engine Optimization, and SEO.


  Cleotic''s developer surface includes CLI, changelog, authentication, documentation, getting-started guide, engineering blog, pricing, and 34 more developer resources.'
plans:
- name: Cleotic Plans Pricing
  plan_count: 3
  slug: cleotic-ai-plans-pricing
random_paper: 26
rate_limits:
- limit_count: 4
  name: Cleotic Rate Limits
  slug: cleotic-ai-rate-limits
score:
  band: developing
  composite: 43.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.34
      facet: regulatory
      mean: 15.1
      score: 30.7
      weight: 0.15
    base: 41.04
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 43.38
  coverage:
    artifact_dirs: 21
    catalog_earned: 61.0
    catalog_earned_first_party: 24.0
    catalog_gap: 54.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 63.8
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 51.2
    discoverability: 75.0
    operational_transparency: 64.3
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 43.4
  provenance:
    conformance: first-party
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 30.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: Cleotic Authentication
  slug: cleotic-ai-authentication
  summary_line: 3 schemes
- kind: domain-security
  name: Cleotic Domain Security
  slug: cleotic-ai-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Cleotic Vulnerability Disclosure
  slug: cleotic-ai-vulnerability-disclosure
  summary_line: contact published
- kind: trust-center
  name: Cleotic Trust Center
  slug: cleotic-ai-trust-center
  summary_line: trust center published
slug: cleotic-ai
tags:
- Company
- AI Visibility
- Answer Engine Optimization
- Generative Engine Optimization
- SEO
- Brand Monitoring
- Content Management
- MCP
- CLI
website: https://cleotic.ai/
---
