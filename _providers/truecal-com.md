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
    auth_clarity: bearer
    cli: three_quarters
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
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 9.5
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: 'The one public developer surface TrueCal publishes: a remote MCP server used by the TrueCal app in ChatGPT and the Claude connector. Clients sign in with OAuth (authorization code with PKCE, dynamic c'
  name: TrueCal MCP Server
  slug: truecal-mcp-server
artifact_total: 6
common:
- group: build
  href: https://artifacts.apis.io/truecal-com/packages/truecal-com-packages.yml
  title: ''
  type: SDKs
  url: packages/truecal-com-packages.yml
- group: build
  href: https://artifacts.apis.io/truecal-com/packages/truecal-com-packages.yml
  title: ''
  type: Packages
  url: packages/truecal-com-packages.yml
- group: auth
  href: https://artifacts.apis.io/truecal-com/authentication/truecal-com-authentication.yml
  title: ''
  type: Authentication
  url: authentication/truecal-com-authentication.yml
- group: auth
  href: https://artifacts.apis.io/truecal-com/scopes/truecal-com-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/truecal-com-scopes.yml
- group: build
  href: https://artifacts.apis.io/truecal-com/integrations/truecal-com-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/truecal-com-integration-edges.yml
- group: commercial
  href: https://artifacts.apis.io/truecal-com/plans/truecal-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/truecal-com-plans-pricing.yml
- group: build
  href: https://artifacts.apis.io/truecal-com/cli/truecal-com-cli.yml
  title: ''
  type: CLI
  url: cli/truecal-com-cli.yml
- group: agent
  href: https://artifacts.apis.io/truecal-com/llms/truecal-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/truecal-com-llms.txt
- group: other
  href: https://artifacts.apis.io/truecal-com/hosts/truecal-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/truecal-com-hosts.yml
- group: operate
  title: ''
  type: Support
  url: https://truecal.com/help
- group: company
  title: ''
  type: Newsroom
  url: https://truecal.com/press
- group: start
  title: ''
  type: GettingStarted
  url: https://truecal.com/getting-started
- group: docs
  title: ''
  type: Documentation
  url: https://truecal.com/guides
- group: operate
  title: ''
  type: ChangeLog
  url: https://truecal.com/changelog
- group: auth
  href: https://artifacts.apis.io/truecal-com/security/truecal-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/truecal-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://truecal.com/
- group: company
  title: ''
  type: About
  url: https://truecal.com/about
- group: commercial
  title: ''
  type: Pricing
  url: https://truecal.com/pricing
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://truecal.com/privacy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://truecal.com/terms
- group: docs
  title: TrueCal CLI for AI Agents
  type: Documentation
  url: https://truecal.com/truecal-cli
created: '2026-11-27'
description: TrueCal is a calorie tracker for iPhone, Android and the web. People describe what they ate and TrueCal logs it. It also works inside ChatGPT and Claude through one MCP server at https://app.truecal.com/mcp with OAuth sign-in. There is a free account. TrueCal Pro is $29.99 a year or $9.99 a month.
image: https://truecal.com/marketing/og-image.png
layout: provider
mcp_servers:
- description: Remote MCP server at app.truecal.com requiring OAuth.
  name: TrueCal MCP Server
  slug: truecal-mcp-server
modified: '2026-12-18'
name: TrueCal
nav: Providers
network: true
overview: 'TrueCal is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Health, Nutrition, Artificial Intelligence, and Mobile.


  TrueCal''s developer surface includes authentication, CLI, support, getting-started guide, documentation, changelog, pricing, and 14 more developer resources.'
plans:
- name: TrueCal Plans Pricing
  plan_count: 2
  slug: truecal-com-plans-pricing
random_paper: 36
scopes:
- name: TrueCal Scopes
  scope_count: 2
  slug: truecal-com-scopes
  summary_line: 2 scopes
score:
  band: thin
  composite: 29.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.04
      facet: regulatory
      mean: 12.1
      score: 19.0
      weight: 0.15
    base: 28.75
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 29.78
  coverage:
    artifact_dirs: 13
    catalog_earned: 45.0
    catalog_earned_first_party: 8.0
    catalog_gap: 70.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 42.6
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 53.5
    discoverability: 76.7
    operational_transparency: 14.3
  previous_composite: 29.8
  provenance:
    mcp: first-party
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 19.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: TrueCal Authentication
  slug: truecal-com-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: TrueCal Domain Security
  slug: truecal-com-domain-security
  summary_line: TLSv1.3 · DMARC
slug: truecal-com
tags:
- Company
- Health
- Nutrition
- Artificial Intelligence
- Mobile
- Web
website: https://truecal.com/
---
