---
access_model:
  confidence: high
  gated: none
  gated_source:
  - onboarding
  label: Free · Self-serve signup
  onboarding: self-serve
  pricing: free
  public: false
  source:
  - plans
  - authentication
  - rate-limits
  - security
  trial: false
  try_now: true
agent_readiness:
  band: agent-ready
  dimensions:
    agent_card: false
    agent_skills: verified
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: bearer
    cli: three_quarters
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: derived
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: documented
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: verified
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
  score: 31.7
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 4
  human_in_the_loop: 0
  name: Cowerx Agentic Access
  operation_count: 26
  slug: cowerx-dev-agentic-access
  summary_line: 26 operations · 4 acting
api_count: 1
apis:
- baseURL: https://apitoolcalls.com
  baseurl_source: declared
  conformant_ops: 1
  description: API Tool Calls is Cowerx's set of public HTTP tools (home cost planners, QR and barcodes, page to Markdown, SEO checks, recalls, data finder and more) with 20 free calls a day per IP and no key; the s
  name: API Tool Calls
  slug: api-tool-calls
- description: The Daily Markdown MCP server gives AI agents ranked AI news stories by section and trending topics, rebuilt every 15 minutes, over Streamable HTTP with no key or sign-up.
  name: The Daily Markdown MCP Server
  slug: the-daily-markdown-mcp
artifact_total: 13
common:
- group: agent
  href: https://artifacts.apis.io/cowerx-dev/agentic-access/cowerx-dev-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/cowerx-dev-agentic-access.yml
- group: operate
  href: https://artifacts.apis.io/cowerx-dev/rate-limits/cowerx-dev-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/cowerx-dev-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/cowerx-dev/plans/cowerx-dev-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/cowerx-dev-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/cowerx-dev/rules/cowerx-dev-rules.yml
  title: ''
  type: Spectral
  url: rules/cowerx-dev-rules.yml
- group: agent
  href: https://artifacts.apis.io/cowerx-dev/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: build
  href: https://artifacts.apis.io/cowerx-dev/cli/cowerx-dev-cli.yml
  title: ''
  type: CLI
  url: cli/cowerx-dev-cli.yml
- group: design
  href: https://artifacts.apis.io/cowerx-dev/conventions/cowerx-dev-conventions.yml
  title: ''
  type: Conventions
  url: conventions/cowerx-dev-conventions.yml
- group: auth
  href: https://artifacts.apis.io/cowerx-dev/authentication/cowerx-dev-authentication.yml
  title: ''
  type: Authentication
  url: authentication/cowerx-dev-authentication.yml
- group: design
  href: https://artifacts.apis.io/cowerx-dev/errors/cowerx-dev-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/cowerx-dev-problem-types.yml
- group: design
  href: https://artifacts.apis.io/cowerx-dev/conformance/cowerx-dev-conformance.yml
  title: ''
  type: Conformance
  url: conformance/cowerx-dev-conformance.yml
- group: other
  href: https://artifacts.apis.io/cowerx-dev/overlays/cowerx-dev-api-tool-calls-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/cowerx-dev-api-tool-calls-overlay.yaml
- group: build
  href: https://artifacts.apis.io/cowerx-dev/mcp/cowerx-dev-tool-crosswalk.yml
  title: ''
  type: ToolCrosswalk
  url: mcp/cowerx-dev-tool-crosswalk.yml
- group: other
  href: https://artifacts.apis.io/cowerx-dev/hosts/cowerx-dev-hosts.yml
  title: ''
  type: Hosts
  url: hosts/cowerx-dev-hosts.yml
- group: build
  href: https://artifacts.apis.io/cowerx-dev/integrations/cowerx-dev-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/cowerx-dev-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/cowerx-dev/vendors/cowerx-dev-vendors.yml
  title: ''
  type: Vendors
  url: vendors/cowerx-dev-vendors.yml
- group: build
  href: https://artifacts.apis.io/cowerx-dev/packages/cowerx-dev-packages.yml
  title: ''
  type: SDKs
  url: packages/cowerx-dev-packages.yml
- group: build
  href: https://artifacts.apis.io/cowerx-dev/packages/cowerx-dev-packages.yml
  title: ''
  type: Packages
  url: packages/cowerx-dev-packages.yml
- group: auth
  href: https://artifacts.apis.io/cowerx-dev/security/cowerx-dev-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/cowerx-dev-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://cowerx.dev/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/cowerxdev
- group: company
  title: ''
  type: Blog
  url: https://cowerx.dev/daily/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://cowerx.dev/terms/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://cowerx.dev/privacy/
- group: commercial
  href: https://artifacts.apis.io/cowerx-dev/terms/cowerx-dev-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/cowerx-dev-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/cowerx-dev/privacy/cowerx-dev-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/cowerx-dev-privacy-policy.yml
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/cowerxdev/plumber-site-pack-sample
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/cowerxdev/apitoolcalls
created: '2026-11-04'
description: Cowerx is an independent research house ("Make the web clearer") that publishes measured research and small tools for people building on the web, including the free Site Auditor website checker, research reports such as rendered measurements of Ohio small-business homepages, a daily Journal, and MIT-licensed open-source tools on GitHub (cowerxdev), among them apitoolcalls, awesome-remote-mcp-servers and an mcp-registry fork. Sibling projects include API Tool Calls, Plain Home Costs, Fitness Plan Builder and fragrance.cowerx.dev. Surfaced via the MCP registry harvest.
image: https://cowerx.dev/assets/og/home.png
layout: provider
mcp_servers:
- description: ''
  name: Cowerx MCP Server
  slug: mcp
- description: ''
  name: Cowerx MCP Server
  slug: mcp-2
modified: '2026-11-04'
name: Cowerx
nav: Providers
network: true
overview: 'Cowerx publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 2 APIs, including API Tool Calls, and 1 more. Tagged areas include Company, Research, Website Auditing, Open Source, and MCP.


  The Cowerx catalog on APIs.io includes 1 Spectral governance ruleset.


  Cowerx''s developer surface includes CLI, authentication, engineering blog, and 24 more developer resources.'
plans:
- name: Cowerx Plans Pricing
  plan_count: 1
  slug: cowerx-dev-plans-pricing
random_paper: 28
rate_limits:
- limit_count: 4
  name: Cowerx Rate Limits
  slug: cowerx-dev-rate-limits
rules:
- authorship: generated
  effective_rule_count: 85
  extends:
  - spectral:oas
  name: Cowerx API Rules
  rule_count: 44
  severity_counts:
    error: 38
    hint: 0
    info: 1
    warn: 5
  slug: cowerx-dev-rules
score:
  band: developing
  composite: 43.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.54
      facet: regulatory
      mean: 15.1
      score: 18.7
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 43.12
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 42.95
  coverage:
    artifact_dirs: 26
    catalog_earned: 61.5
    catalog_earned_first_party: 20.0
    catalog_gap: 53.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 42.6
    contract_governance: 18.2
    contract_quality: 49.3
    developer_ergonomics: 41.3
    discoverability: 75.0
    operational_transparency: 33.3
  previous_composite: 43.0
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 1
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 18.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
security:
- kind: authentication
  name: Cowerx Authentication
  slug: cowerx-dev-authentication
  summary_line: 4 schemes
- kind: domain-security
  name: Cowerx Domain Security
  slug: cowerx-dev-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 3
skills:
- name: home-project-estimate
  slug: cowerx-dev-home-project-estimate
  url: https://artifacts.apis.io/cowerx-dev/skills/cowerx-dev-home-project-estimate.md
- name: web-page-review
  slug: cowerx-dev-web-page-review
  url: https://artifacts.apis.io/cowerx-dev/skills/cowerx-dev-web-page-review.md
- name: writing-help
  slug: cowerx-dev-writing-help
  url: https://artifacts.apis.io/cowerx-dev/skills/cowerx-dev-writing-help.md
slug: cowerx-dev
tags:
- Company
- Research
- Website Auditing
- Open Source
- MCP
- Developer Tools
website: https://cowerx.dev/
---
