---
access_model:
  confidence: high
  gated: none
  gated_source:
  - onboarding
  label: Paid · Self-serve signup
  onboarding: self-serve
  pricing: paid
  public: false
  source:
  - plans
  - authentication
  - scopes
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
    agentic_commerce: platform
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
  score: 25.0
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Marblism publishes a remote MCP server so workspace owners can call their AI employees (Eva, Sonny, Stan, Walter, Penny, Rachel, Linda) from Claude, ChatGPT, Cursor or any other MCP client. The connec
  name: Marblism MCP Connector
  slug: marblism-mcp-connector
artifact_total: 7
common:
- group: operate
  href: https://artifacts.apis.io/marblism/rate-limits/marblism-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/marblism-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/marblism/plans/marblism-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/marblism-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/marblism/changelog/marblism-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/marblism-changelog.yml
- group: design
  href: https://artifacts.apis.io/marblism/conventions/marblism-conventions.yml
  title: ''
  type: Conventions
  url: conventions/marblism-conventions.yml
- group: auth
  href: https://artifacts.apis.io/marblism/authentication/marblism-authentication.yml
  title: ''
  type: Authentication
  url: authentication/marblism-authentication.yml
- group: auth
  href: https://artifacts.apis.io/marblism/scopes/marblism-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/marblism-scopes.yml
- group: operate
  href: https://artifacts.apis.io/marblism/lifecycle/marblism-lifecycle.yml
  title: ''
  type: Deprecation
  url: lifecycle/marblism-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/marblism/lifecycle/marblism-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/marblism-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/marblism/conformance/marblism-conformance.yml
  title: ''
  type: Conformance
  url: conformance/marblism-conformance.yml
- group: agent
  href: https://artifacts.apis.io/marblism/llms/marblism-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/marblism-llms.txt
- group: auth
  href: https://artifacts.apis.io/marblism/well-known/marblism-help-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/marblism-help-security.txt
- group: agent
  href: https://artifacts.apis.io/marblism/well-known/marblism-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/marblism-well-known.yml
- group: other
  href: https://artifacts.apis.io/marblism/hosts/marblism-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/marblism-hosts.yml
- group: build
  href: https://artifacts.apis.io/marblism/integrations/marblism-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/marblism-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/marblism/vendors/marblism-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/marblism-vendors.yml
- group: build
  href: https://artifacts.apis.io/marblism/packages/marblism-packages.yml
  title: ''
  type: SDKs
  url: packages/marblism-packages.yml
- group: build
  href: https://artifacts.apis.io/marblism/packages/marblism-packages.yml
  title: ''
  type: Packages
  url: packages/marblism-packages.yml
- group: start
  title: ''
  type: DeveloperPortal
  url: https://www.marblism.com/integrations/category/developer
- group: docs
  title: ''
  type: Documentation
  url: https://help.marblism.com/
- group: auth
  href: https://artifacts.apis.io/marblism/security/marblism-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/marblism-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.marblism.com
- group: company
  title: ''
  type: Blog
  url: https://www.marblism.com/blog
- group: company
  title: ''
  type: Newsroom
  url: https://www.marblism.com/news
- group: commercial
  title: ''
  type: Pricing
  url: https://www.marblism.com/pricing
- group: start
  title: ''
  type: GettingStarted
  url: https://ai.marblism.com/onboarding
- group: start
  title: ''
  type: SignUp
  url: https://ai.marblism.com/onboarding
- group: operate
  title: ''
  type: HelpCenter
  url: https://help.marblism.com/en/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.marblism.com/terms-of-service
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.marblism.com/privacy-policy
- group: auth
  title: ''
  type: TrustCenter
  url: https://www.marblism.com/trust-center
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/marblism
coverage:
  detail: the company serves an API surface but requires credentials before any description of it can be read
  evidence:
  - status: null
    url: https://shop.marblism.com/api/graphql
  - status: null
    url: https://shop.marblism.com/api/mcp
  - status: 401
    url: https://ai.marblism.com/mcp
  - status: 200
    url: https://marblism.com
  reason: partner-login
  state: gated
created: '2026-12-21'
description: Marblism is a Y Combinator-backed startup that builds a suite of AI employees for small and medium businesses. Each specialized agent handles a specific function — Eva for executive assistance, Sonny for social-media management, Stan for lead generation, Walter for website building, Penny for SEO content, Rachel for receptionist calls and Linda for legal assistance — so owners can automate their inbox, social, sales and customer-support workflows across the tools they already use. The company runs a managed platform with guided onboarding, an integrations marketplace and a help center, and was co-founded by CEO Ulric Musset, who previously built and sold Vauban to Carta in 2022.
image: https://www.marblism.com/api/og?t=AI%20employees%20to%20scale%20your%20business&h=scale&k=Your%20AI%20team&v=4
layout: provider
mcp_servers:
- description: ''
  name: Marblism MCP Server
  slug: mcp
modified: '2026-12-24'
name: Marblism
nav: Providers
network: true
overview: 'Marblism is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include AI Employees, AI Agents, Automation, Small Business, and Marketing.


  Marblism''s developer surface includes changelog, authentication, documentation, engineering blog, pricing, getting-started guide, signup flow, and 24 more developer resources.'
plans:
- name: Marblism Plans Pricing
  plan_count: 13
  slug: marblism-plans-pricing
random_paper: 15
rate_limits:
- limit_count: 5
  name: Marblism Rate Limits
  slug: marblism-rate-limits
scopes:
- name: Marblism Scopes
  scope_count: 1
  slug: marblism-scopes
  summary_line: 1 scope
score:
  band: developing
  composite: 47.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 3.79
      facet: regulatory
      mean: 15.1
      score: 40.4
      weight: 0.15
    base: 43.99
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 47.79
  coverage:
    artifact_dirs: 17
    catalog_earned: 61.0
    catalog_earned_first_party: 24.0
    catalog_gap: 54.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 68.1
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 55.8
    discoverability: 86.7
    operational_transparency: 64.3
  provenance:
    conformance: first-party
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 40.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: Marblism Authentication
  slug: marblism-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: Marblism Domain Security
  slug: marblism-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: marblism
tags:
- AI Employees
- AI Agents
- Automation
- Small Business
- Marketing
- Sales
- SEO
- Customer Service
- Workflow Automation
- Y Combinator
website: https://www.marblism.com
---
