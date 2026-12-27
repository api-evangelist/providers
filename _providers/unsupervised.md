---
access_model:
  confidence: low
  label: Free
  onboarding: unknown
  pricing: free
  public: false
  source:
  - plans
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
    cli: half
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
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
    well_known_catalog: false
  schema_version: '0.2'
  score: 22.2
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 4
common:
- group: commercial
  href: https://artifacts.apis.io/unsupervised/plans/unsupervised-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/unsupervised-plans-pricing.yml
- group: build
  href: https://artifacts.apis.io/unsupervised/cli/unsupervised-cli.yml
  title: ''
  type: CLI
  url: cli/unsupervised-cli.yml
- group: design
  href: https://artifacts.apis.io/unsupervised/conformance/unsupervised-conformance.yml
  title: ''
  type: Conformance
  url: conformance/unsupervised-conformance.yml
- group: agent
  href: https://artifacts.apis.io/unsupervised/mcp/unsupervised-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/unsupervised-mcp.yml
- group: agent
  href: https://artifacts.apis.io/unsupervised/well-known/unsupervised-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/unsupervised-well-known.yml
- group: other
  href: https://artifacts.apis.io/unsupervised/hosts/unsupervised-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/unsupervised-hosts.yml
- group: build
  href: https://artifacts.apis.io/unsupervised/integrations/unsupervised-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/unsupervised-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/unsupervised/vendors/unsupervised-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/unsupervised-vendors.yml
- group: build
  href: https://artifacts.apis.io/unsupervised/packages/unsupervised-packages.yml
  title: ''
  type: SDKs
  url: packages/unsupervised-packages.yml
- group: build
  href: https://artifacts.apis.io/unsupervised/packages/unsupervised-packages.yml
  title: ''
  type: Packages
  url: packages/unsupervised-packages.yml
- group: auth
  href: https://artifacts.apis.io/unsupervised/security/unsupervised-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/unsupervised-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.unsupervised.com/
- group: company
  title: ''
  type: About
  url: https://www.unsupervised.com/about
- group: company
  title: ''
  type: Blog
  url: https://www.unsupervised.com/resources
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/unsupervisedcom
- group: start
  title: ''
  type: Login
  url: https://unsupervised.app/users/sign_in
- group: auth
  title: ''
  type: Security
  url: https://www.unsupervised.com/resources/security-and-privacy-at-unsupervised
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.unsupervised.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.unsupervised.com/privacy
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/unsupervisedai/
- group: other
  title: ''
  type: NasdaqPrivateMarket
  url: https://www.nasdaqprivatemarket.com/
created: '2026-12-24'
description: 'Unsupervised (Unsupervised.com, Inc.) builds AI systems for data analysis: enterprise analytics software such as Finder for Teams, which finds statistically significant patterns across related tables ranked by KPI impact, alongside open tools and evaluations published on GitHub, including SemLang, a semantic analytics language that compiles to Malloy, and declarative container-based agent evals. Past customer work includes AT&T and Disney; investors include Coatue, SignalFire and Eniac.'
image: https://www.unsupervised.com/opengraph-image.png
layout: provider
mcp_servers:
- description: Unsupervised publishes the SemLang MCP server as a local stdio server run from the npm package `semlang` (`npx -y semlang mcp`). It lets AI agents load a SemLang ontology, search and describe concepts
  name: Unsupervised SemLang MCP Server
  slug: semlang
modified: '2026-12-24'
name: Unsupervised
nav: Providers
network: true
overview: 'Unsupervised is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Artificial Intelligence, Data Analysis, Analytics, and Enterprise Software.


  Unsupervised''s developer surface includes CLI, engineering blog, and 19 more developer resources.'
plans:
- name: Unsupervised Plans Pricing
  plan_count: 1
  slug: unsupervised-plans-pricing
random_paper: 5
rate_limits:
- limit_count: 0
  name: Unsupervised Rate Limits
  slug: unsupervised-rate-limits
score:
  band: emerging
  composite: 23.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.44
      facet: regulatory
      mean: 15.1
      score: 24.7
      weight: 0.15
    base: 21.53
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 22.97
  coverage:
    artifact_dirs: 12
    catalog_earned: 35.0
    catalog_earned_first_party: 8.0
    catalog_gap: 80.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 44.7
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 18.6
    discoverability: 48.3
    operational_transparency: 14.3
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
    score: 24.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Unsupervised Domain Security
  slug: unsupervised-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: unsupervised
tags:
- Company
- Artificial Intelligence
- Data Analysis
- Analytics
- Enterprise Software
- AI Agents
- Open Source
website: https://www.unsupervised.com/
---
