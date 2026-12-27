---
access_model:
  confidence: high
  label: Free
  onboarding: unknown
  pricing: free
  public: false
  source:
  - plans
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
    auth_clarity: open
    cli: full
    consent_identity: signal
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: false
    event_surface_described: false
    idempotency: false
    markdown_negotiation: true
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
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 21.7
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Free public remote MCP server (streamable HTTP, no sign-in) from WorkPods.ai that runs SEO, AI search and agent-readiness checks of any public page and drafts llms.txt, robots.txt rules and schema mar
  name: Agent Ready Website Audit MCP Server
  slug: agent-ready-mcp
artifact_total: 7
common:
- group: operate
  href: https://artifacts.apis.io/workpods-ai/rate-limits/workpods-ai-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/workpods-ai-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/workpods-ai/plans/workpods-ai-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/workpods-ai-plans-pricing.yml
- group: build
  href: https://artifacts.apis.io/workpods-ai/cli/workpods-ai-cli.yml
  title: ''
  type: CLI
  url: cli/workpods-ai-cli.yml
- group: operate
  href: https://artifacts.apis.io/workpods-ai/changelog/workpods-ai-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/workpods-ai-changelog.yml
- group: design
  href: https://artifacts.apis.io/workpods-ai/conventions/workpods-ai-conventions.yml
  title: ''
  type: Conventions
  url: conventions/workpods-ai-conventions.yml
- group: auth
  href: https://artifacts.apis.io/workpods-ai/authentication/workpods-ai-authentication.yml
  title: ''
  type: Authentication
  url: authentication/workpods-ai-authentication.yml
- group: design
  href: https://artifacts.apis.io/workpods-ai/lifecycle/workpods-ai-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/workpods-ai-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/workpods-ai/conformance/workpods-ai-conformance.yml
  title: ''
  type: Conformance
  url: conformance/workpods-ai-conformance.yml
- group: agent
  href: https://artifacts.apis.io/workpods-ai/llms/workpods-ai-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/workpods-ai-llms.txt
- group: agent
  href: https://artifacts.apis.io/workpods-ai/mcp/workpods-ai-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/workpods-ai-mcp.yml
- group: agent
  href: https://artifacts.apis.io/workpods-ai/well-known/workpods-ai-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/workpods-ai-well-known.yml
- group: other
  href: https://artifacts.apis.io/workpods-ai/hosts/workpods-ai-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/workpods-ai-hosts.yml
- group: build
  href: https://artifacts.apis.io/workpods-ai/integrations/workpods-ai-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/workpods-ai-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/workpods-ai/vendors/workpods-ai-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/workpods-ai-vendors.yml
- group: build
  href: https://artifacts.apis.io/workpods-ai/packages/workpods-ai-packages.yml
  title: ''
  type: SDKs
  url: packages/workpods-ai-packages.yml
- group: build
  href: https://artifacts.apis.io/workpods-ai/packages/workpods-ai-packages.yml
  title: ''
  type: Packages
  url: packages/workpods-ai-packages.yml
- group: company
  title: ''
  type: Website
  url: https://workpods.ai/
- group: docs
  title: ''
  type: Documentation
  url: https://workpods.ai/guides
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/WorkPodsAgents
- group: company
  title: ''
  type: About
  url: https://workpods.ai/about
- group: other
  title: ''
  type: Leadership
  url: https://workpods.ai/team
- group: auth
  title: ''
  type: TrustCenter
  url: https://workpods.ai/trust
- group: commercial
  title: ''
  type: TermsOfService
  url: https://workpods.ai/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://workpods.ai/privacy
- group: auth
  href: https://artifacts.apis.io/workpods-ai/security/workpods-ai-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/workpods-ai-domain-security.yml
created: '2026-12-24'
description: WorkPods.ai is an AI SEO agency covering answer engine optimization (AEO), generative engine optimization (GEO), agent experience optimization (AXO) and technical SEO, with AI agents doing repetitive checks and senior operators reviewing every change. Its Agent Ready by WorkPods tool is a free, open-source AI SEO checker shipped as a Chrome/Edge/Firefox extension and as a public remote MCP server (Agent Ready Website Audit, listed in the MCP Registry as ai.workpods/agent-ready-mcp) that runs SEO, AI search and agent-readiness checks of public pages and drafts llms.txt, robots.txt rules and schema markup.
image: https://workpods.ai/favicon-512.png
json_schemas:
- name: Workpods Ai Mcp Tools List
  property_count: 0
  slug: workpods-ai-mcp-tools-list
layout: provider
mcp_servers:
- description: Free public remote MCP server (streamable HTTP, no sign-in) running SEO, AI search and agent-readiness checks of public pages, and drafting llms.txt, robots.txt rules and schema markup.
  name: Agent Ready Website Audit MCP Server
  slug: agent-ready-website-audit-mcp-server
modified: '2026-12-24'
name: WorkPods.ai
nav: Providers
network: true
overview: 'WorkPods.ai is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, AI SEO, Generative Engine Optimization, Answer Engine Optimization, and Agent Experience.


  WorkPods.ai''s developer surface includes CLI, changelog, authentication, documentation, and 21 more developer resources.'
plans:
- name: WorkPods.ai Plans Pricing
  plan_count: 1
  slug: workpods-ai-plans-pricing
random_paper: 16
rate_limits:
- limit_count: 1
  name: WorkPods.ai Rate Limits
  slug: workpods-ai-rate-limits
score:
  band: thin
  composite: 34.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.23
      facet: regulatory
      mean: 15.1
      score: 23.3
      weight: 0.15
    base: 33.48
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 34.71
  coverage:
    artifact_dirs: 19
    catalog_earned: 58.4
    catalog_earned_first_party: 16.0
    catalog_gap: 56.6
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 40.4
    contract_governance: 18.2
    contract_quality: 8.6
    developer_ergonomics: 37.2
    discoverability: 86.7
    operational_transparency: 38.1
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  provenance:
    conformance: first-party
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 23.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: WorkPods.ai Authentication
  slug: workpods-ai-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: WorkPods.ai Domain Security
  slug: workpods-ai-domain-security
  summary_line: TLSv1.3 · DMARC
slug: workpods-ai
tags:
- Company
- AI SEO
- Generative Engine Optimization
- Answer Engine Optimization
- Agent Experience
- MCP
- Agent Readiness
- SEO
website: https://workpods.ai/
---
