---
access_model:
  confidence: low
  label: Enterprise
  onboarding: unknown
  pricing: enterprise
  public: false
  source:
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
    auth_clarity: false
    cli: three_quarters
    consent_identity: false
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
  score: 12.8
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 4
common:
- group: build
  href: https://artifacts.apis.io/lilac/cli/lilac-cli.yml
  title: ''
  type: CLI
  url: cli/lilac-cli.yml
- group: design
  href: https://artifacts.apis.io/lilac/conformance/lilac-conformance.yml
  title: ''
  type: Conformance
  url: conformance/lilac-conformance.yml
- group: agent
  href: https://artifacts.apis.io/lilac/llms/lilac-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/lilac-llms.txt
- group: other
  href: https://artifacts.apis.io/lilac/a2a/lilac-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/lilac-a2a.yml
- group: agent
  href: https://artifacts.apis.io/lilac/mcp/lilac-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/lilac-mcp.yml
- group: agent
  href: https://artifacts.apis.io/lilac/well-known/lilac-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/lilac-well-known.yml
- group: other
  href: https://artifacts.apis.io/lilac/hosts/lilac-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/lilac-hosts.yml
- group: other
  href: https://artifacts.apis.io/lilac/vendors/lilac-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/lilac-vendors.yml
- group: build
  href: https://artifacts.apis.io/lilac/packages/lilac-packages.yml
  title: ''
  type: SDKs
  url: packages/lilac-packages.yml
- group: build
  href: https://artifacts.apis.io/lilac/packages/lilac-packages.yml
  title: ''
  type: Packages
  url: packages/lilac-packages.yml
- group: auth
  href: https://artifacts.apis.io/lilac/security/lilac-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/lilac-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://getlilac.com
- group: docs
  title: ''
  type: Documentation
  url: https://docs.getlilac.com/introduction
- group: agent
  title: ''
  type: LLMsTxt
  url: https://docs.getlilac.com/llms.txt
- group: operate
  title: ''
  type: Support
  url: https://calendly.com/d/ctxy-jd8-585/lilac-support
- group: company
  title: ''
  type: Newsroom
  url: https://getlilac.com/news
- group: auth
  title: ''
  type: TrustCenter
  url: https://trust.getlilac.com
- group: commercial
  title: ''
  type: TermsOfService
  url: https://getlilac.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://getlilac.com/privacy
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/getlilac
- group: other
  title: ''
  type: X
  url: https://x.com/LilacML
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/get-lilac
- group: other
  title: ''
  type: YCombinator
  url: https://www.ycombinator.com/companies/lilac
created: '2026-12-23'
description: Lilac (Lilac Research, Inc., a Y Combinator-backed company founded in 2025) is an operations platform for GPU providers and neoclouds. It helps them run good-quality GPU fleets at scale, covering server provisioning, burn-in and validation, monitoring, repair, usage records and white-label customer consoles. Its public developer documentation on Mintlify is currently a short introduction that points to getlilac.com and a support booking link.
image: https://getlilac.com/Lilac.jpg
layout: provider
mcp_servers:
- description: Hosted Mintlify documentation MCP server for the Lilac docs site (docs.getlilac.com). It provides search and retrieval over Lilac's public documentation pages only. It is not an MCP interface to the L
  name: Lilac Documentation MCP Server
  slug: lilac-documentation-mcp-server
modified: '2026-12-23'
name: Lilac
nav: Providers
network: true
overview: 'Lilac is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, GPU, Neocloud, Cloud Infrastructure, and AI Infrastructure.


  Lilac''s developer surface includes CLI, documentation, support, and 20 more developer resources.'
plans:
- name: Lilac Plans Pricing
  plan_count: 0
  slug: lilac-plans-pricing
random_paper: 37
rate_limits:
- limit_count: 0
  name: Lilac Rate Limits
  slug: lilac-rate-limits
score:
  band: emerging
  composite: 17.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.57
      facet: regulatory
      mean: 15.1
      score: 18.9
      weight: 0.15
    base: 17.34
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 17.91
  coverage:
    artifact_dirs: 15
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 23.4
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 30.2
    discoverability: 60.0
    operational_transparency: 4.8
  provenance:
    conformance: first-party
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 18.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Lilac Domain Security
  slug: lilac-domain-security
  summary_line: TLSv1.3 · DMARC
slug: lilac
tags:
- Company
- GPU
- Neocloud
- Cloud Infrastructure
- AI Infrastructure
- Data Center Operations
- Monitoring
website: https://getlilac.com
---
