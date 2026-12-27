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
    cli: half
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: false
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: listed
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
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 6.4
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: API for iHatePosting platform, documented at the Guides page.
  name: iHatePosting API
  slug: ihateposting-api
artifact_total: 5
common:
- group: commercial
  href: https://artifacts.apis.io/ihateposting-com/plans/ihateposting-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/ihateposting-com-plans-pricing.yml
- group: build
  href: https://artifacts.apis.io/ihateposting-com/cli/ihateposting-com-cli.yml
  title: ''
  type: CLI
  url: cli/ihateposting-com-cli.yml
- group: auth
  title: ''
  type: Security
  url: https://ihateposting.com/privacy
- group: design
  href: https://artifacts.apis.io/ihateposting-com/conformance/ihateposting-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/ihateposting-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/ihateposting-com/llms/ihateposting-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/ihateposting-com-llms.txt
- group: agent
  href: https://artifacts.apis.io/ihateposting-com/mcp/ihateposting-com-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/ihateposting-com-mcp.yml
- group: auth
  href: https://artifacts.apis.io/ihateposting-com/well-known/ihateposting-com-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/ihateposting-com-security.txt
- group: agent
  href: https://artifacts.apis.io/ihateposting-com/well-known/ihateposting-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/ihateposting-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/ihateposting-com/hosts/ihateposting-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/ihateposting-com-hosts.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://ihateposting.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://ihateposting.com/privacy
- group: commercial
  title: ''
  type: Pricing
  url: https://ihateposting.com/pricing
- group: start
  title: ''
  type: Login
  url: https://ihateposting.com/login
- group: docs
  title: ''
  type: Documentation
  url: https://ihateposting.com/guides
- group: company
  title: ''
  type: Blog
  url: https://ihateposting.com/blog
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/iHatePosting
- group: auth
  href: https://artifacts.apis.io/ihateposting-com/security/ihateposting-com-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/ihateposting-com-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/ihateposting-com/security/ihateposting-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/ihateposting-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://ihateposting.com/
coverage:
  checked: '2026-11-12'
  detail: Documentation pages exist but no OpenAPI, AsyncAPI, GraphQL, gRPC, or WSDL contracts were found.
  evidence:
  - status: 0
    url: https://api.ihateposting.com/openapi.json
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-12'
description: iHatePosting is an AI‑powered social media scheduling platform that lets users plan and publish posts across 15 networks from a unified calendar or directly via ChatGPT and Claude. It offers unlimited social accounts for $15 per month billed annually, with a 90‑day free trial. The service targets marketers and creators seeking streamlined multi‑platform posting and automation.
image: https://ihateposting.com/opengraph-image
layout: provider
mcp_servers:
- description: Remote MCP server at ihateposting.com.
  name: iHatePosting MCP Server
  slug: ihateposting-com-mcp-yml
modified: '2026-11-12'
name: iHatePosting
nav: Providers
network: true
overview: 'iHatePosting is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Artificial Intelligence, Social Media, Scheduling, and Automation.


  iHatePosting''s developer surface includes CLI, pricing, documentation, engineering blog, and 15 more developer resources.'
plans:
- name: iHatePosting Plans Pricing
  plan_count: 3
  slug: ihateposting-com-plans-pricing
random_paper: 19
score:
  band: thin
  composite: 29.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.28
      facet: regulatory
      mean: 15.1
      score: 23.6
      weight: 0.15
    base: 28.23
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 29.51
  coverage:
    artifact_dirs: 14
    catalog_earned: 44.0
    catalog_earned_first_party: 12.0
    catalog_gap: 71.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 61.7
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 20.9
    discoverability: 76.7
    operational_transparency: 14.3
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 29.5
  provenance:
    conformance: first-party
    mcp: first-party
  regulatory:
    applies: true
    jurisdictions:
    - jurisdiction: EU
      standard: gdpr
    jurisdictions_satisfied: 1
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 23.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/ihateposting-com/ihateposting-com-2026-12-08T215946.png
security:
- kind: domain-security
  name: iHatePosting Domain Security
  slug: ihateposting-com-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: iHatePosting Vulnerability Disclosure
  slug: ihateposting-com-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: ihateposting-com
tags:
- Company
- Artificial Intelligence
- Social Media
- Scheduling
- Automation
website: https://ihateposting.com/
---
