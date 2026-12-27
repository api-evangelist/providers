---
access_model:
  confidence: high
  label: Freemium
  onboarding: unknown
  pricing: freemium
  public: false
  source:
  - plans
  - authentication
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
    auth_clarity: open
    cli: na
    consent_identity: signal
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
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 16.8
  scored_at: '2026-12-26'
api_count: 2
apis:
- description: Remote, read-only MCP server (registry name ai.advisorsai/service-navigator) that lists Advisors AI services, returns a service's published scope and packages, routes a described store need to a match
  name: Advisors AI Service Navigator MCP
  slug: service-navigator-mcp
- description: Remote, read-only MCP server (registry name ai.advisorsai/store-readiness) exposing one tool that measures the declared machine-readable basics of a requester-supplied public page plus its robots.txt,
  name: Advisors AI Store Readiness Check MCP
  slug: store-readiness-mcp
artifact_total: 7
common:
- group: operate
  href: https://artifacts.apis.io/advisorsai-ai/rate-limits/advisorsai-ai-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/advisorsai-ai-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/advisorsai-ai/plans/advisorsai-ai-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/advisorsai-ai-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/advisorsai-ai/conventions/advisorsai-ai-conventions.yml
  title: ''
  type: Conventions
  url: conventions/advisorsai-ai-conventions.yml
- group: auth
  href: https://artifacts.apis.io/advisorsai-ai/authentication/advisorsai-ai-authentication.yml
  title: ''
  type: Authentication
  url: authentication/advisorsai-ai-authentication.yml
- group: agent
  href: https://artifacts.apis.io/advisorsai-ai/llms/advisorsai-ai-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/advisorsai-ai-llms.txt
- group: agent
  href: https://artifacts.apis.io/advisorsai-ai/well-known/advisorsai-ai-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/advisorsai-ai-well-known.yml
- group: other
  href: https://artifacts.apis.io/advisorsai-ai/hosts/advisorsai-ai-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/advisorsai-ai-hosts.yml
- group: other
  href: https://artifacts.apis.io/advisorsai-ai/vendors/advisorsai-ai-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/advisorsai-ai-vendors.yml
- group: auth
  href: https://artifacts.apis.io/advisorsai-ai/security/advisorsai-ai-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/advisorsai-ai-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://advisorsai.ai/
- group: commercial
  title: ''
  type: Pricing
  url: https://advisorsai.ai/en-services.html
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://advisorsai.ai/en-privacy.html
- group: commercial
  title: ''
  type: TermsOfService
  url: https://advisorsai.ai/en-terms.html
- group: start
  title: ''
  type: SignUp
  url: https://advisorsai.ai/register.html
- group: start
  title: ''
  type: Login
  url: https://advisorsai.ai/login.html
- group: operate
  title: ''
  type: Support
  url: https://advisorsai.ai/en-contact.html
- group: operate
  title: ''
  type: FAQ
  url: https://advisorsai.ai/en-faq.html
- group: company
  title: ''
  type: About
  url: https://advisorsai.ai/about.html
- group: other
  title: ''
  type: DataSubjectRequest
  url: https://advisorsai.ai/en-privacy.html
- group: other
  title: ''
  type: DataResidency
  url: https://advisorsai.ai/en-privacy.html
created: '2026-12-24'
description: 'Advisors AI is an independent firm operating at advisorsai.ai, serving clients in English and Arabic, that sells fixed-price, one-time AI services: an AI-readiness and blind-spot audit, a documented measurement of a brand''s share of AI answers, a Smart Website Assistant, a Decision Signal Engine and AI agent governance and build. It publishes two free, anonymous, read-only remote MCP servers: the Service Navigator, which lists its services, matches a described store need to a service and prepares a request link, and the Store Readiness Check, which measures machine-readable basics of one public page. Prices are listed in USD and invoiced in Saudi Riyals.'
image: https://advisorsai.ai/logo-emblem.png
layout: provider
mcp_servers:
- description: Remote MCP server at advisorsai.ai; 6 tools listed.
  name: Advisors AI MCP Server
  slug: advisorsai-ai-mcp-yml
modified: '2026-12-24'
name: Advisors AI
nav: Providers
network: true
overview: 'Advisors AI is listed with 2 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Artificial Intelligence, MCP, AI Readiness, and Generative Engine Optimization.


  Advisors AI''s developer surface includes authentication, pricing, signup flow, support, FAQ, and 15 more developer resources.'
plans:
- name: Advisors AI Plans Pricing
  plan_count: 13
  slug: advisorsai-ai-plans-pricing
random_paper: 4
rate_limits:
- limit_count: 1
  name: Advisors AI Rate Limits
  slug: advisorsai-ai-rate-limits
score:
  band: thin
  composite: 26.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.89
      facet: regulatory
      mean: 15.1
      score: 21.0
      weight: 0.15
    base: 25.57
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 26.46
  coverage:
    artifact_dirs: 12
    catalog_earned: 57.0
    catalog_earned_first_party: 20.0
    catalog_gap: 58.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 61.7
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 16.3
    discoverability: 75.0
    operational_transparency: 19.0
  provenance:
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 21.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: Advisors AI Authentication
  slug: advisorsai-ai-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: Advisors AI Domain Security
  slug: advisorsai-ai-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: advisorsai-ai
tags:
- Company
- Artificial Intelligence
- MCP
- AI Readiness
- Generative Engine Optimization
- AI Agents
- Consulting
- Saudi Arabia
website: https://advisorsai.ai/
---
