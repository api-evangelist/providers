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
  - rate-limits
  - security
  trial: false
  try_now: true
agent_readiness:
  band: human-only
  dimensions:
    agent_card: false
    agent_skills: verified
    agentic_access: false
    agentic_commerce: false
    auth_clarity: bearer
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: documented
    event_surface_described: false
    idempotency: documented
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
  score: 0.0
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: REST API behind Supp's AI support classification and routing product (message classification into 315 intents, routing rules, integrations, approvals, API keys), used by the official supp-ts TypeScrip
  name: Supp API (discontinued)
  slug: supp-api
artifact_total: 7
common:
- group: operate
  href: https://artifacts.apis.io/supp-support/rate-limits/supp-support-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/supp-support-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/supp-support/plans/supp-support-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/supp-support-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/supp-support/conventions/supp-support-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/supp-support-conventions.yml
- group: design
  href: https://artifacts.apis.io/supp-support/conventions/supp-support-conventions.yml
  title: ''
  type: Conventions
  url: conventions/supp-support-conventions.yml
- group: auth
  href: https://artifacts.apis.io/supp-support/security/supp-support-vulnerability-disclosure.yml
  title: ''
  type: Security
  url: security/supp-support-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/supp-support/authentication/supp-support-authentication.yml
  title: ''
  type: Authentication
  url: authentication/supp-support-authentication.yml
- group: design
  href: https://artifacts.apis.io/supp-support/lifecycle/supp-support-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/supp-support-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/supp-support/errors/supp-support-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/supp-support-problem-types.yml
- group: agent
  href: https://artifacts.apis.io/supp-support/llms/supp-support-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/supp-support-llms.txt
- group: auth
  href: https://artifacts.apis.io/supp-support/well-known/supp-support-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/supp-support-security.txt
- group: agent
  href: https://artifacts.apis.io/supp-support/well-known/supp-support-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/supp-support-well-known.yml
- group: other
  href: https://artifacts.apis.io/supp-support/hosts/supp-support-hosts.yml
  title: ''
  type: Hosts
  url: hosts/supp-support-hosts.yml
- group: build
  href: https://artifacts.apis.io/supp-support/integrations/supp-support-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/supp-support-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/supp-support/vendors/supp-support-vendors.yml
  title: ''
  type: Vendors
  url: vendors/supp-support-vendors.yml
- group: build
  href: https://artifacts.apis.io/supp-support/packages/supp-support-packages.yml
  title: ''
  type: SDKs
  url: packages/supp-support-packages.yml
- group: build
  href: https://artifacts.apis.io/supp-support/packages/supp-support-packages.yml
  title: ''
  type: Packages
  url: packages/supp-support-packages.yml
- group: commercial
  title: ''
  type: Pricing
  url: https://supp.support/tools/pricing-comparison
- group: auth
  href: https://artifacts.apis.io/supp-support/security/supp-support-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/supp-support-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/supp-support/security/supp-support-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/supp-support-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://supp.support/
- group: company
  title: ''
  type: Blog
  url: https://supp.support/blog
- group: commercial
  title: ''
  type: TermsOfService
  url: https://supp.support/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://supp.support/privacy
- group: other
  title: ''
  type: Feed
  url: https://supp.support/feed.xml
- group: other
  title: ''
  type: Shutdown
  url: https://supp.support/blog/supp-is-shutting-down
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/supp-support/supp-skill
created: '2026-11-25'
description: 'Supp (supp.support) was an AI support classification and routing product for small teams: messages arriving through a chat widget or API were classified into one of 315 intents by a self-trained classifier and then answered, actioned, or routed to Slack, Linear, Jira and similar tools, priced per resolved message. On October 3, 2026 Supp announced it had shut down the product; the dashboard, chat widget, API, MCP server and SDK are offline. The site now serves only the Supp Blog (customer support operations guides) and free browser-based calculators and templates.'
image: https://supp.support/opengraph-image
layout: provider
mcp_servers:
- description: ''
  name: Supp MCP Server
  slug: https-mcp-supp-support
modified: '2026-11-25'
name: Supp
nav: Providers
network: true
overview: 'Supp is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Customer Service, Artificial Intelligence, Ticket Routing, and Intent Classification.


  Supp''s developer surface includes authentication, pricing, engineering blog, and 23 more developer resources.'
plans:
- name: Supp Plans Pricing
  plan_count: 5
  slug: supp-support-plans-pricing
random_paper: 18
rate_limits:
- limit_count: 1
  name: Supp Rate Limits
  slug: supp-support-rate-limits
score:
  band: minimal
  composite: 0.0
  coverage:
    artifact_dirs: 17
    catalog_earned: 57.0
    catalog_earned_first_party: 20.0
    catalog_gap: 58.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 0.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 0.0
    operational_transparency: 0.0
  lifecycle: defunct
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 0.0
  provenance:
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 23.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: Supp Authentication
  slug: supp-support-authentication
  summary_line: 4 schemes
- kind: domain-security
  name: Supp Domain Security
  slug: supp-support-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Supp Vulnerability Disclosure
  slug: supp-support-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: supp-support
tags:
- Company
- Customer Service
- Artificial Intelligence
- Ticket Routing
- Intent Classification
- Help Desk
- Discontinued
website: https://supp.support/
---
