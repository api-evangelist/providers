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
  band: agent-ready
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
    error_semantics: false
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
    protected_resource_metadata: verified
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 30.1
  scored_at: '2026-12-26'
api_count: 2
apis:
- description: Free remote MCP server (registry name ai.boostsale/email-checks) that needs no sign-in. It checks a domain's email setup (SPF, DKIM, DMARC, MX and public blocklists) with a score and fixes, and checks
  name: Boost Sales AI Email Checks MCP Server
  slug: email-checks-mcp
- description: 'OAuth-protected remote MCP server (registry name ai.boostsale/mcp) for a Boost Sales AI workspace: account overview, campaigns, replies and conversations, sending a reply to someone who wrote back, ma'
  name: Boost Sales AI MCP Server
  slug: mcp
artifact_total: 8
common:
- group: operate
  href: https://artifacts.apis.io/boostsale-ai/rate-limits/boostsale-ai-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/boostsale-ai-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/boostsale-ai/plans/boostsale-ai-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/boostsale-ai-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/boostsale-ai/conventions/boostsale-ai-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/boostsale-ai-conventions.yml
- group: design
  href: https://artifacts.apis.io/boostsale-ai/conventions/boostsale-ai-conventions.yml
  title: ''
  type: Conventions
  url: conventions/boostsale-ai-conventions.yml
- group: auth
  href: https://artifacts.apis.io/boostsale-ai/scopes/boostsale-ai-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/boostsale-ai-scopes.yml
- group: design
  href: https://artifacts.apis.io/boostsale-ai/conformance/boostsale-ai-conformance.yml
  title: ''
  type: Conformance
  url: conformance/boostsale-ai-conformance.yml
- group: agent
  href: https://artifacts.apis.io/boostsale-ai/llms/boostsale-ai-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/boostsale-ai-llms.txt
- group: agent
  href: https://artifacts.apis.io/boostsale-ai/well-known/boostsale-ai-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/boostsale-ai-well-known.yml
- group: other
  href: https://artifacts.apis.io/boostsale-ai/hosts/boostsale-ai-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/boostsale-ai-hosts.yml
- group: build
  href: https://artifacts.apis.io/boostsale-ai/integrations/boostsale-ai-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/boostsale-ai-integration-edges.yml
- group: auth
  href: https://artifacts.apis.io/boostsale-ai/security/boostsale-ai-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/boostsale-ai-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://boostsale.ai/
- group: docs
  title: ''
  type: Documentation
  url: https://boostsale.ai/guides
- group: company
  title: ''
  type: Blog
  url: https://boostsale.ai/blog
- group: company
  title: ''
  type: BlogRSS
  url: https://boostsale.ai/feed.xml
- group: start
  title: ''
  type: GettingStarted
  url: https://boostsale.ai/onboarding
- group: operate
  title: ''
  type: Support
  url: https://boostsale.ai/contact
- group: start
  title: ''
  type: Login
  url: https://boostsale.ai/signin
- group: commercial
  title: ''
  type: Pricing
  url: https://boostsale.ai/pricing
- group: commercial
  title: ''
  type: TermsOfService
  url: https://boostsale.ai/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://boostsale.ai/privacy
- group: other
  title: ''
  type: AcceptableUsePolicy
  url: https://boostsale.ai/acceptable-use
- group: other
  title: ''
  type: DataSubjectRequest
  url: https://boostsale.ai/privacy
- group: other
  title: ''
  type: Subprocessors
  url: https://boostsale.ai/dpa
- group: operate
  title: ''
  type: IncidentNotification
  url: https://boostsale.ai/dpa
- group: other
  title: ''
  type: DataResidency
  url: https://boostsale.ai/dpa
created: '2026-12-24'
description: 'Boost Sales AI (run by Boost Sale AI, boostsale.ai) is an AI sales agent for businesses that sell to other businesses: from a company''s website it finds likely buyers, verifies their email addresses, writes and sends personal cold emails from separate sending domains, follows up and sorts the replies with answers drafted. It exposes its product to AI assistants through two remote MCP servers listed in the official MCP Registry: a free, no-sign-in server for checking a domain''s email setup and the text of a cold email, and a full OAuth-protected server for reading results and replies, answering people who wrote back, pausing campaigns and managing the suppress list. It publishes no REST API.'
image: https://boostsale.ai/brand/icon-512.png
layout: provider
mcp_servers:
- description: Boost Sales AI runs two remote MCP servers on mcp.boostsale.ai, both published in the official MCP Registry. ai.boostsale/email-checks (https://mcp.boostsale.ai/free) needs no sign-in and offers two f
  name: Boost Sales AI MCP servers
  slug: boost-sales-ai-mcp-servers
modified: '2026-12-24'
name: Boost Sales AI
nav: Providers
network: true
overview: 'Boost Sales AI is listed with 2 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Sales, Cold Email, AI SDR, and Email Deliverability.


  Boost Sales AI''s developer surface includes documentation, engineering blog, getting-started guide, support, pricing, and 21 more developer resources.'
plans:
- name: Boost Sales AI Plans Pricing
  plan_count: 2
  slug: boostsale-ai-plans-pricing
random_paper: 19
rate_limits:
- limit_count: 1
  name: Boost Sales AI Rate Limits
  slug: boostsale-ai-rate-limits
scopes:
- name: Boost Sales AI Scopes
  scope_count: 2
  slug: boostsale-ai-scopes
  summary_line: 2 scopes
score:
  band: thin
  composite: 35.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 4.32
      facet: regulatory
      mean: 15.1
      score: 43.9
      weight: 0.15
    base: 30.69
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 35.01
  coverage:
    artifact_dirs: 14
    catalog_earned: 53.0
    catalog_earned_first_party: 16.0
    catalog_gap: 62.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 53.2
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 39.5
    discoverability: 75.0
    operational_transparency: 19.0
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
    score: 43.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: Boost Sales AI Authentication
  slug: boostsale-ai-authentication
  summary_line: 2 schemes
- kind: domain-security
  name: Boost Sales AI Domain Security
  slug: boostsale-ai-domain-security
  summary_line: TLSv1.3 · DMARC
slug: boostsale-ai
tags:
- Company
- Sales
- Cold Email
- AI SDR
- Email Deliverability
- Lead Generation
- MCP
- B2B
website: https://boostsale.ai/
---
