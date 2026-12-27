---
access_model:
  confidence: low
  label: Freemium
  onboarding: unknown
  pricing: freemium
  public: false
  source:
  - plans
  - security
  trial: false
  try_now: false
agent_readiness:
  band: human-only
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: false
    agentic_commerce: false
    auth_clarity: false
    cli: na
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
  score: 3.7
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Multilo provides an AI‑assisted research workspace with tools for finding, reading, writing, analyzing, and visualizing research papers.
  name: Multilo API
  slug: multilo-api
artifact_total: 5
common:
- group: commercial
  href: https://artifacts.apis.io/multilo-com/plans/multilo-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/multilo-com-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/multilo-com/changelog/multilo-com-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/multilo-com-changelog.yml
- group: auth
  title: ''
  type: Security
  url: https://www.multilo.com/terms
- group: agent
  href: https://artifacts.apis.io/multilo-com/llms/multilo-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/multilo-com-llms.txt
- group: agent
  href: https://artifacts.apis.io/multilo-com/mcp/multilo-com-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/multilo-com-mcp.yml
- group: auth
  href: https://artifacts.apis.io/multilo-com/well-known/multilo-com-support-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/multilo-com-support-security.txt
- group: auth
  href: https://artifacts.apis.io/multilo-com/well-known/multilo-com-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/multilo-com-security.txt
- group: auth
  href: https://artifacts.apis.io/multilo-com/well-known/multilo-com-multilo-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/multilo-com-multilo-security.txt
- group: auth
  href: https://artifacts.apis.io/multilo-com/well-known/multilo-com-marketplace-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/multilo-com-marketplace-security.txt
- group: auth
  href: https://artifacts.apis.io/multilo-com/well-known/multilo-com-forum-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/multilo-com-forum-security.txt
- group: auth
  href: https://artifacts.apis.io/multilo-com/well-known/multilo-com-docs-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/multilo-com-docs-security.txt
- group: agent
  href: https://artifacts.apis.io/multilo-com/well-known/multilo-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/multilo-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/multilo-com/hosts/multilo-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/multilo-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/multilo-com/vendors/multilo-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/multilo-com-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.multilo.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.multilo.com/privacy
- group: operate
  title: ''
  type: ChangeLog
  url: https://www.multilo.com/changelog
- group: docs
  title: ''
  type: APIReference
  url: https://docs.multilo.com/reference/formats
- group: start
  title: ''
  type: SignUp
  url: https://www.multilo.com/signup
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.multilo.com/get-started/quickstart
- group: auth
  href: https://artifacts.apis.io/multilo-com/security/multilo-com-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/multilo-com-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/multilo-com/security/multilo-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/multilo-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.multilo.com/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.multilo.com/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://docs.multilo.com/
- group: commercial
  title: ''
  type: Pricing
  url: https://www.multilo.com/pricing
- group: company
  title: ''
  type: Blog
  url: https://www.multilo.com/blog
- group: operate
  title: ''
  type: Support
  url: https://support.multilo.com/
coverage:
  checked: '2026-11-18'
  detail: Documentation is publicly available but provides no machine‑readable OpenAPI, AsyncAPI, GraphQL, gRPC or WSDL specifications.
  evidence:
  - status: 200
    url: https://docs.multilo.com/
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-18'
description: Multilo provides an AI‑assisted research workspace for academic writers and researchers. It offers tools for finding, reading, writing, analyzing, and visualizing research papers, with AI‑generated drafts, citation support across many styles, and integration of multiple large language models. The platform includes free and paid plans, a desktop app, and features like research agents, AI translation, and data visualization, aiming to streamline scholarly work.
image: https://downloads.multilo.com/email/multilo-2.webp
layout: provider
mcp_servers:
- description: Remote MCP server at docs.multilo.com.
  name: Multilo MCP Server
  slug: multilo-com-mcp-yml
modified: '2026-11-18'
name: Multilo
nav: Providers
network: true
overview: 'Multilo is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Artificial Intelligence, Academic, Research, Writing, and Software-as-a-Service.


  Multilo''s developer surface includes changelog, API reference, signup flow, getting-started guide, documentation, pricing, engineering blog, and 21 more developer resources.'
plans:
- name: Multilo Plans Pricing
  plan_count: 5
  slug: multilo-com-plans-pricing
random_paper: 18
score:
  band: thin
  composite: 32.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.29
      facet: regulatory
      mean: 18.4
      score: 20.3
      weight: 0.15
    base: 31.94
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 32.23
  coverage:
    artifact_dirs: 12
    catalog_earned: 44.0
    catalog_earned_first_party: 12.0
    catalog_gap: 71.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 61.7
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 44.2
    discoverability: 76.7
    operational_transparency: 23.8
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 32.2
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: tags
    regime: Education & Research
    regime_id: education
    score: 20.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Multilo Domain Security
  slug: multilo-com-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Multilo Vulnerability Disclosure
  slug: multilo-com-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: multilo-com
tags:
- Artificial Intelligence
- Academic
- Research
- Writing
- Software-as-a-Service
website: https://www.multilo.com/
---
