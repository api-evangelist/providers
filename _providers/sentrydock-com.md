---
access_model:
  confidence: medium
  label: Paid
  onboarding: unknown
  pricing: paid
  public: false
  source:
  - plans
  - authentication
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-ready
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: bearer
    cli: na
    consent_identity: false
    delegated_identity: documented
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: derived
    event_surface_described: documented
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 28.9
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 3
  human_in_the_loop: 0
  name: SentryDock Agentic Access
  operation_count: 13
  slug: sentrydock-com-agentic-access
  summary_line: 13 operations · 3 acting
api_count: 1
apis:
- baseURL: https://www.sentrydock.com
  baseurl_source: declared
  description: The Account API from SentryDock — 1 operation(s) for account.
  name: SentryDock Account API
  slug: sentrydock-com-account-api
- baseURL: https://www.sentrydock.com
  baseurl_source: declared
  description: The Alerts API from SentryDock — 1 operation(s) for alerts.
  name: SentryDock Alerts API
  slug: sentrydock-com-alerts-api
- baseURL: https://www.sentrydock.com
  baseurl_source: declared
  description: The Api Docs.md API from SentryDock — 1 operation(s) for api docs.md.
  name: SentryDock Api Docs.md API
  slug: sentrydock-com-api-docs-md-api
- baseURL: https://www.sentrydock.com
  baseurl_source: declared
  description: The Delivery API from SentryDock — 1 operation(s) for delivery.
  name: SentryDock Delivery API
  slug: sentrydock-com-delivery-api
- baseURL: https://www.sentrydock.com
  baseurl_source: declared
  description: The Mcp API from SentryDock — 1 operation(s) for mcp.
  name: SentryDock MCP API
  slug: sentrydock-com-mcp-api
- baseURL: https://www.sentrydock.com
  baseurl_source: declared
  description: The Monitors API from SentryDock — 1 operation(s) for monitors.
  name: SentryDock Monitors API
  slug: sentrydock-com-monitors-api
- baseURL: https://www.sentrydock.com
  baseurl_source: declared
  description: The News API from SentryDock — 3 operation(s) for news.
  name: SentryDock News API
  slug: sentrydock-com-news-api
- baseURL: https://www.sentrydock.com
  baseurl_source: declared
  description: The Usage API from SentryDock — 1 operation(s) for usage.
  name: SentryDock Usage API
  slug: sentrydock-com-usage-api
- baseURL: https://www.sentrydock.com
  baseurl_source: declared
  description: The .well Known API from SentryDock — 2 operation(s) for .well known.
  name: SentryDock .well Known API
  slug: sentrydock-com-well-known-api
artifact_total: 16
common:
- group: other
  href: https://artifacts.apis.io/sentrydock-com/capabilities/sentrydock-com-capability-edges.yml
  title: SentryDock Business Capability Map
  type: CapabilityMap
  url: capabilities/sentrydock-com-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/sentrydock-com/agentic-access/sentrydock-com-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/sentrydock-com-agentic-access.yml
- group: commercial
  href: https://artifacts.apis.io/sentrydock-com/plans/sentrydock-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/sentrydock-com-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/sentrydock-com/rules/sentrydock-com-rules.yml
  title: ''
  type: Spectral
  url: rules/sentrydock-com-rules.yml
- group: agent
  href: https://artifacts.apis.io/sentrydock-com/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/sentrydock-com/errors/sentrydock-com-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/sentrydock-com-problem-types.yml
- group: design
  href: https://artifacts.apis.io/sentrydock-com/conformance/sentrydock-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/sentrydock-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/sentrydock-com/llms/sentrydock-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/sentrydock-com-llms.txt
- group: agent
  href: https://artifacts.apis.io/sentrydock-com/well-known/sentrydock-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/sentrydock-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/sentrydock-com/hosts/sentrydock-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/sentrydock-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/sentrydock-com/vendors/sentrydock-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/sentrydock-com-vendors.yml
- group: design
  title: ''
  type: Webhooks
  url: https://www.sentrydock.com/help/alerts/webhooks
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.sentrydock.com/terms
- group: operate
  title: ''
  type: Support
  url: https://www.sentrydock.com/help
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.sentrydock.com/privacy
- group: commercial
  title: ''
  type: Pricing
  url: https://www.sentrydock.com/pricing
- group: docs
  title: ''
  type: Documentation
  url: https://www.sentrydock.com/help/guides
- group: start
  title: ''
  type: GettingStarted
  url: https://www.sentrydock.com/help/getting-started
- group: auth
  href: https://artifacts.apis.io/sentrydock-com/scopes/sentrydock-com-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/sentrydock-com-scopes.yml
- group: auth
  href: https://artifacts.apis.io/sentrydock-com/authentication/sentrydock-com-authentication.yml
  title: ''
  type: Authentication
  url: authentication/sentrydock-com-authentication.yml
- group: auth
  href: https://artifacts.apis.io/sentrydock-com/security/sentrydock-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/sentrydock-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://sentrydock.com/
created: '2026-11-24'
description: SentryDock provides a monitoring and alerting service that tracks local news, market developments, and social media sources across 95+ languages. Founded in 2024, it lets users define topics, choose sources like news sites, X/Twitter, Telegram, Reddit, and receive real‑time alerts via email, Slack, Teams, or webhooks. Plans start at $49/month with free trials, offering translation, summarisation, and API access for integration into assistants or workflows.
image: https://www.sentrydock.com/graphShare.png
layout: provider
modified: '2026-11-24'
name: SentryDock
nav: Providers
network: true
overview: 'SentryDock publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 9 APIs, including Account API, Alerts API, Api Docs.md API, and 6 more. Tagged areas include Monitoring, Alerts, News, and Multilingual.


  The SentryDock catalog on APIs.io includes 1 Spectral governance ruleset.


  SentryDock''s developer surface includes support, pricing, documentation, getting-started guide, authentication, and 17 more developer resources.'
plans:
- name: SentryDock Plans Pricing
  plan_count: 3
  slug: sentrydock-com-plans-pricing
random_paper: 18
rules:
- authorship: generated
  effective_rule_count: 75
  extends:
  - spectral:oas
  name: SentryDock API Rules
  rule_count: 34
  severity_counts:
    error: 32
    hint: 0
    info: 1
    warn: 1
  slug: sentrydock-com-rules
scopes:
- name: SentryDock Scopes
  scope_count: 4
  slug: sentrydock-com-scopes
  summary_line: 4 scopes · authorizationCode
score:
  band: developing
  composite: 41.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.1
      facet: regulatory
      mean: 15.1
      score: 29.1
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 39.78
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 41.17
  coverage:
    artifact_dirs: 19
    catalog_earned: 48.5
    catalog_earned_first_party: 12.0
    catalog_gap: 66.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 51.1
    contract_governance: 18.2
    contract_quality: 44.6
    developer_ergonomics: 39.0
    discoverability: 75.0
    operational_transparency: 7.1
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 41.2
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 9
    mcp: unknown
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 29.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
security:
- kind: authentication
  name: SentryDock Authentication
  slug: sentrydock-com-authentication
  summary_line: http/oauth2 · 2 schemes
- kind: domain-security
  name: SentryDock Domain Security
  slug: sentrydock-com-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 1
skills:
- name: sentrydock-com-create-monitor-and-check-alerts
  slug: sentrydock-com-create-monitor-and-check-alerts
  url: https://artifacts.apis.io/sentrydock-com/skills/sentrydock-com-create-monitor-and-check-alerts.md
slug: sentrydock-com
tags:
- Monitoring
- Alerts
- News
- Multilingual
website: https://sentrydock.com/
---
