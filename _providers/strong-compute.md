---
access_model:
  confidence: low
  label: Paid (free trial)
  onboarding: unknown
  pricing: paid
  public: false
  source:
  - plans
  - security
  trial: true
  try_now: false
agent_readiness:
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: false
    agentic_commerce: false
    auth_clarity: false
    cli: quarter
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: false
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
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 9.5
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: 'Remote Model Context Protocol server, hosted by GitBook and advertised in the Strong Compute llms.txt, that lets agents search and read the Strong Compute documentation (searchDocumentation, getPage, '
  name: Strong Compute Docs MCP Server
  slug: docs-mcp
artifact_total: 5
common:
- group: build
  href: https://artifacts.apis.io/strong-compute/integrations/strong-compute-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/strong-compute-integration-edges.yml
- group: commercial
  href: https://artifacts.apis.io/strong-compute/plans/strong-compute-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/strong-compute-plans-pricing.yml
- group: build
  href: https://artifacts.apis.io/strong-compute/cli/strong-compute-cli.yml
  title: ''
  type: CLI
  url: cli/strong-compute-cli.yml
- group: operate
  href: https://artifacts.apis.io/strong-compute/changelog/strong-compute-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/strong-compute-changelog.yml
- group: operate
  title: ''
  type: StatusPage
  url: https://status.strongcompute.com/
- group: design
  href: https://artifacts.apis.io/strong-compute/lifecycle/strong-compute-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/strong-compute-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/strong-compute/conformance/strong-compute-conformance.yml
  title: ''
  type: Conformance
  url: conformance/strong-compute-conformance.yml
- group: agent
  href: https://artifacts.apis.io/strong-compute/llms/strong-compute-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/strong-compute-llms.txt
- group: agent
  href: https://artifacts.apis.io/strong-compute/mcp/strong-compute-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/strong-compute-mcp.yml
- group: agent
  href: https://artifacts.apis.io/strong-compute/well-known/strong-compute-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/strong-compute-well-known.yml
- group: other
  href: https://artifacts.apis.io/strong-compute/hosts/strong-compute-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/strong-compute-hosts.yml
- group: other
  href: https://artifacts.apis.io/strong-compute/vendors/strong-compute-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/strong-compute-vendors.yml
- group: build
  href: https://artifacts.apis.io/strong-compute/packages/strong-compute-packages.yml
  title: ''
  type: SDKs
  url: packages/strong-compute-packages.yml
- group: build
  href: https://artifacts.apis.io/strong-compute/packages/strong-compute-packages.yml
  title: ''
  type: Packages
  url: packages/strong-compute-packages.yml
- group: auth
  href: https://artifacts.apis.io/strong-compute/security/strong-compute-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/strong-compute-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://strongcompute.com/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.strongcompute.com/
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.strongcompute.com/compute-and-training/getting-started
- group: operate
  title: ''
  type: ChangeLog
  url: https://docs.strongcompute.com/change-log
- group: company
  title: ''
  type: Blog
  url: https://words.strongcompute.com/
- group: commercial
  title: ''
  type: Pricing
  url: https://strongcompute.com/#pricing
- group: start
  title: ''
  type: SignUp
  url: https://strongcontrol.com/register
- group: commercial
  title: ''
  type: TermsOfService
  url: https://strongcompute.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://strongcompute.com/privacy
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/StrongResearch
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/strongcompute/
- group: other
  title: ''
  type: X
  url: https://x.com/strongCompute
- group: learn
  title: ''
  type: YouTube
  url: https://www.youtube.com/@strongcompute
- group: other
  title: ''
  type: Subprocessors
  url: https://docs.strongcompute.com/gdpr/strong-compute-data-processing-agreement-dpa
- group: other
  title: ''
  type: ExitAssistance
  url: https://docs.strongcompute.com/gdpr/strong-compute-data-processing-agreement-dpa
- group: operate
  title: ''
  type: IncidentNotification
  url: https://docs.strongcompute.com/gdpr/strong-compute-data-processing-agreement-dpa
created: '2026-12-23'
description: Strong Compute is an AI infrastructure cost management (FinOps) platform for neoclouds and token providers. Teams connect read-only API keys for GPU clouds such as CoreWeave, Lambda, Crusoe, AWS and Nebius and for LLM providers such as OpenAI and Anthropic, and Strong Compute unifies compute and token spend in one dashboard with budgets, spending limits and alerts. It also operates the Instant Super Computer (ISC) training platform with an isc command line. Strong Compute publishes no public REST API; its documentation is served by GitBook with an llms.txt index and a documentation MCP server.
layout: provider
mcp_servers:
- description: Documentation MCP server advertised in the provider llms.txt and on every docs page ("Agents can also search and read this documentation through its MCP server"). Hosted by GitBook for docs.strongcomp
  name: Strong Docs MCP Server
  slug: docs-strongcompute-com-gitbook-mcp
modified: '2026-12-24'
name: Strong Compute
nav: Providers
network: true
overview: 'Strong Compute is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, FinOps, AI Infrastructure, GPU Cloud, and Cost Management.


  Strong Compute''s developer surface includes CLI, changelog, documentation, getting-started guide, engineering blog, pricing, signup flow, and 24 more developer resources.'
plans:
- name: Strong Compute Plans Pricing
  plan_count: 3
  slug: strong-compute-plans-pricing
random_paper: 39
rate_limits:
- limit_count: 0
  name: Strong Compute Rate Limits
  slug: strong-compute-rate-limits
score:
  band: thin
  composite: 35.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.28
      facet: regulatory
      mean: 15.1
      score: 23.6
      weight: 0.15
    base: 33.92
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 35.2
  coverage:
    artifact_dirs: 15
    catalog_earned: 47.0
    catalog_earned_first_party: 12.0
    catalog_gap: 68.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 61.7
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 39.5
    discoverability: 71.7
    operational_transparency: 33.3
  provenance:
    conformance: first-party
    mcp: first-party
  regulatory:
    applies: true
    jurisdictions:
    - jurisdiction: EU
      standard: gdpr
    - jurisdiction: US
      standard: hipaa
    jurisdictions_satisfied: 2
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 23.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Strong Compute Domain Security
  slug: strong-compute-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: strong-compute
tags:
- Company
- FinOps
- AI Infrastructure
- GPU Cloud
- Cost Management
- LLM
- Machine Learning
- MCP
website: https://strongcompute.com/
---
