---
access_model:
  confidence: medium
  label: Enterprise
  onboarding: unknown
  pricing: enterprise
  public: false
  source:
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
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: documented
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
    unattended_agent_grants: served
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 28.0
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: OAuth-protected Model Context Protocol resource operated by Ergo (ErgoAI, Inc.). It is advertised only by the OAuth protected-resource metadata served at https://api.joinergo.com/.well-known/oauth-pro
  name: Ergo MCP Server
  slug: ergo-mcp
artifact_total: 7
common:
- group: operate
  href: https://artifacts.apis.io/joinergo-com/rate-limits/joinergo-com-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/joinergo-com-rate-limits.yml
- group: design
  href: https://artifacts.apis.io/joinergo-com/conventions/joinergo-com-conventions.yml
  title: ''
  type: Conventions
  url: conventions/joinergo-com-conventions.yml
- group: auth
  href: https://artifacts.apis.io/joinergo-com/authentication/joinergo-com-authentication.yml
  title: ''
  type: Authentication
  url: authentication/joinergo-com-authentication.yml
- group: auth
  href: https://artifacts.apis.io/joinergo-com/scopes/joinergo-com-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/joinergo-com-scopes.yml
- group: design
  href: https://artifacts.apis.io/joinergo-com/errors/joinergo-com-error-codes.yml
  title: ''
  type: ErrorCatalog
  url: errors/joinergo-com-error-codes.yml
- group: agent
  href: https://artifacts.apis.io/joinergo-com/llms/joinergo-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/joinergo-com-llms.txt
- group: agent
  href: https://artifacts.apis.io/joinergo-com/well-known/joinergo-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/joinergo-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/joinergo-com/hosts/joinergo-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/joinergo-com-hosts.yml
- group: build
  href: https://artifacts.apis.io/joinergo-com/integrations/joinergo-com-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/joinergo-com-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/joinergo-com/vendors/joinergo-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/joinergo-com-vendors.yml
- group: company
  title: ''
  type: Website
  url: https://joinergo.com
- group: auth
  href: https://artifacts.apis.io/joinergo-com/security/joinergo-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/joinergo-com-domain-security.yml
- group: company
  title: ''
  type: About
  url: https://joinergo.com/company
- group: company
  title: ''
  type: Blog
  url: https://joinergo.com/blog
- group: operate
  title: ''
  type: Support
  url: https://support.joinergo.com/
- group: operate
  title: ''
  type: Contact
  url: https://joinergo.com/contact
- group: start
  title: ''
  type: Login
  url: https://dashboard.joinergo.com/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://joinergo.com/terms-of-service
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://joinergo.com/privacy-policy
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/ergoai/
- group: other
  title: ''
  type: X
  url: https://x.com/joinergo
- group: other
  title: ''
  type: YCombinator
  url: https://www.ycombinator.com/companies/ergo
created: '2026-12-17'
description: Ergo (ErgoAI, Inc., a Y Combinator-backed company) builds AI revenue infrastructure for sales teams. It captures what was said on every customer call, email and Slack thread and turns it into structured account, contact, opportunity, next-step and risk data, then automates follow-ups, CRM updates (Salesforce, HubSpot), coaching and enablement, pre-call research, meeting recording, deal health and forecasting. No public developer API or documentation was found on its site.
image: https://cdn.prod.website-files.com/69f072adf2057b95de4c13ea/6a3176745474df437e1bf87b_Ergo%20Open%20Graph.png
layout: provider
mcp_servers:
- description: 'Ergo runs a remote, OAuth-protected Model Context Protocol endpoint. The only place it is advertised is the OAuth protected-resource metadata on api.joinergo.com. Ergo publishes no MCP documentation, '
  name: Ergo MCP Server
  slug: ergo-mcp-server
modified: '2026-12-17'
name: Ergo
nav: Providers
network: true
overview: 'Ergo is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Sales, Revenue Intelligence, Artificial Intelligence, and CRM.


  Ergo''s developer surface includes authentication, engineering blog, support, and 19 more developer resources.'
plans:
- name: Ergo Plans Pricing
  plan_count: 0
  slug: joinergo-com-plans-pricing
random_paper: 25
rate_limits:
- limit_count: 3
  name: Ergo Rate Limits
  slug: joinergo-com-rate-limits
scopes:
- name: Ergo Scopes
  scope_count: 4
  slug: joinergo-com-scopes
  summary_line: 4 scopes
score:
  band: emerging
  composite: 21.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.23
      facet: regulatory
      mean: 15.1
      score: 23.3
      weight: 0.15
    base: 20.48
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 21.71
  coverage:
    artifact_dirs: 15
    catalog_earned: 49.0
    catalog_earned_first_party: 12.0
    catalog_gap: 66.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 1.5
  facets:
    access_clarity: 27.7
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 18.6
    discoverability: 75.0
    operational_transparency: 28.6
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 20.2
  provenance:
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 23.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: Ergo Authentication
  slug: joinergo-com-authentication
  summary_line: 2 schemes
- kind: domain-security
  name: Ergo Domain Security
  slug: joinergo-com-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: joinergo-com
tags:
- Company
- Sales
- Revenue Intelligence
- Artificial Intelligence
- CRM
- Conversation Intelligence
- Sales Coaching
- Forecasting
website: https://joinergo.com
---
