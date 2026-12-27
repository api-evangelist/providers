---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - authentication
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: self
    auth_clarity: bearer
    cli: na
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
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: false
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 23.9
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 10
  human_in_the_loop: 0
  name: SendQuoteNow Agentic Access
  operation_count: 19
  slug: sendquotenow-com-agentic-access
  summary_line: 19 operations · 10 acting
api_count: 1
apis:
- baseURL: https://sendquotenow.com
  baseurl_source: declared
  description: The Invoices API from SendQuoteNow — 3 operation(s) for invoices.
  name: SendQuoteNow Invoices API
  slug: sendquotenow-com-invoices-api
- baseURL: https://sendquotenow.com
  baseurl_source: declared
  description: The Quotes API from SendQuoteNow — 9 operation(s) for quotes.
  name: SendQuoteNow Quotes API
  slug: sendquotenow-com-quotes-api
- baseURL: https://sendquotenow.com
  baseurl_source: declared
  description: The X402 API from SendQuoteNow — 6 operation(s) for x402.
  name: SendQuoteNow X402 API
  slug: sendquotenow-com-x402-api
artifact_total: 8
common:
- group: other
  href: https://artifacts.apis.io/sendquotenow-com/capabilities/sendquotenow-com-capability-edges.yml
  title: SendQuoteNow Business Capability Map
  type: CapabilityMap
  url: capabilities/sendquotenow-com-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/sendquotenow-com/agentic-access/sendquotenow-com-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/sendquotenow-com-agentic-access.yml
- group: design
  href: https://artifacts.apis.io/sendquotenow-com/rules/sendquotenow-com-rules.yml
  title: ''
  type: Spectral
  url: rules/sendquotenow-com-rules.yml
- group: agent
  href: https://artifacts.apis.io/sendquotenow-com/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/sendquotenow-com/errors/sendquotenow-com-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/sendquotenow-com-problem-types.yml
- group: design
  href: https://artifacts.apis.io/sendquotenow-com/conformance/sendquotenow-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/sendquotenow-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/sendquotenow-com/llms/sendquotenow-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/sendquotenow-com-llms.txt
- group: other
  href: https://artifacts.apis.io/sendquotenow-com/hosts/sendquotenow-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/sendquotenow-com-hosts.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://sendquotenow.com/terms.html
- group: start
  title: ''
  type: SignUp
  url: https://sendquotenow.com/register.html
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://sendquotenow.com/privacy.html
- group: auth
  href: https://artifacts.apis.io/sendquotenow-com/authentication/sendquotenow-com-authentication.yml
  title: ''
  type: Authentication
  url: authentication/sendquotenow-com-authentication.yml
- group: auth
  href: https://artifacts.apis.io/sendquotenow-com/security/sendquotenow-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/sendquotenow-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://sendquotenow.com/
created: '2026-11-24'
description: SendQuoteNow provides a free quote generator and invoicing app for contractors and service businesses. It enables professionals such as electricians, plumbers, HVAC technicians, freelancers, and other trade workers to create professional PDF quotes and invoices quickly from any device. The platform offers multi‑currency support, branding, secure JWT‑protected accounts, and a pay‑per‑use API for AI agents, with plans ranging from a free tier to a premium subscription.
image: https://sendquotenow.com/og-image.png
layout: provider
modified: '2026-11-24'
name: SendQuoteNow
nav: Providers
network: true
overview: 'SendQuoteNow publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 3 APIs: Invoices API, Quotes API, and X402 API. Tagged areas include Quote Generator, Invoicing, Contractors, Service Businesses, and Mobile.


  The SendQuoteNow catalog on APIs.io includes 1 Spectral governance ruleset.


  SendQuoteNow''s developer surface includes signup flow, authentication, and 12 more developer resources.'
random_paper: 8
rules:
- authorship: generated
  effective_rule_count: 83
  extends:
  - spectral:oas
  name: SendQuoteNow API Rules
  rule_count: 42
  severity_counts:
    error: 38
    hint: 0
    info: 1
    warn: 3
  slug: sendquotenow-com-rules
score:
  band: thin
  composite: 31.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.79
      facet: regulatory
      mean: 15.1
      score: 20.4
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 31.22
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 31.31
  coverage:
    artifact_dirs: 16
    catalog_earned: 41.5
    catalog_earned_first_party: 0.0
    catalog_gap: 73.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 27.7
    contract_governance: 18.2
    contract_quality: 54.0
    developer_ergonomics: 13.4
    discoverability: 73.2
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 31.3
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 3
    mcp: unknown
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 20.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
security:
- kind: authentication
  name: SendQuoteNow Authentication
  slug: sendquotenow-com-authentication
  summary_line: apiKey/http · 2 schemes
- kind: domain-security
  name: SendQuoteNow Domain Security
  slug: sendquotenow-com-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
skill_count: 1
skills:
- name: sendquotenow-com-create-and-send-quote
  slug: sendquotenow-com-create-and-send-quote
  url: https://artifacts.apis.io/sendquotenow-com/skills/sendquotenow-com-create-and-send-quote.md
slug: sendquotenow-com
tags:
- Quote Generator
- Invoicing
- Contractors
- Service Businesses
- Mobile
- Multi-Currency
website: https://sendquotenow.com/
---
