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
  band: human-only
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: false
    agentic_commerce: false
    auth_clarity: false
    cli: na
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
    mcp_server: false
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
  score: 0.0
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: API for Marketinque platform (no public contract discovered)
  name: Marketinque API
  slug: marketinque-api
artifact_total: 5
common:
- group: commercial
  href: https://artifacts.apis.io/marketinque-com/plans/marketinque-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/marketinque-com-plans-pricing.yml
- group: agent
  href: https://artifacts.apis.io/marketinque-com/llms/marketinque-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/marketinque-com-llms.txt
- group: auth
  href: https://artifacts.apis.io/marketinque-com/well-known/marketinque-com-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/marketinque-com-security.txt
- group: auth
  href: https://artifacts.apis.io/marketinque-com/well-known/marketinque-com-app-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/marketinque-com-app-security.txt
- group: agent
  href: https://artifacts.apis.io/marketinque-com/well-known/marketinque-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/marketinque-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/marketinque-com/hosts/marketinque-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/marketinque-com-hosts.yml
- group: operate
  title: ''
  type: StatusPage
  url: https://marketinque.com/status
- group: auth
  title: ''
  type: Security
  url: https://marketinque.com/security
- group: auth
  href: https://artifacts.apis.io/marketinque-com/security/marketinque-com-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/marketinque-com-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/marketinque-com/security/marketinque-com-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/marketinque-com-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/marketinque-com/security/marketinque-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/marketinque-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://marketinque.com/
- group: commercial
  title: ''
  type: Pricing
  url: https://marketinque.com/pricing
- group: company
  title: ''
  type: About
  url: https://marketinque.com/about
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://marketinque.com/privacy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://marketinque.com/terms
- group: company
  title: ''
  type: Blog
  url: https://marketinque.com/blog
coverage:
  checked: '2026-11-18'
  detail: Provider documentation pages exist but no OpenAPI, AsyncAPI, GraphQL, gRPC, or WSDL contracts were found despite probing common spec endpoints.
  evidence:
  - status: 404
    url: https://marketinque.com/openapi.json
  - status: 404
    url: https://api.marketinque.com/openapi.json
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-17'
description: Marketinque provides an autonomous demand generation platform for B2B SaaS founders, offering a complete, governed marketing funnel that automates positioning, attraction, capture, nurture, activation, onboarding, retention, and advocacy without requiring a marketing team. The service includes a launch plan with 466 steps, an indexed directory of 958 entries, and tools for backlink generation, all operating under strict consent and privacy controls.
image: https://marketinque.com/opengraph-image
layout: provider
modified: '2026-11-17'
name: marketinque
nav: Providers
network: true
overview: 'marketinque is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Marketing, Software-as-a-Service, Automation, Demand Generation, and B2B.


  marketinque''s developer surface includes pricing, engineering blog, and 15 more developer resources.'
plans:
- name: marketinque Plans Pricing
  plan_count: 1
  slug: marketinque-com-plans-pricing
random_paper: 34
score:
  band: emerging
  composite: 22.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.54
      facet: regulatory
      mean: 15.1
      score: 25.4
      weight: 0.15
    base: 20.83
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 22.38
  coverage:
    artifact_dirs: 12
    catalog_earned: 40.0
    catalog_earned_first_party: 8.0
    catalog_gap: 75.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 48.9
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 2.3
    discoverability: 75.0
    operational_transparency: 23.8
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 22.4
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 25.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/marketinque-com/marketinque-com-2026-12-08T230222.png
security:
- kind: domain-security
  name: marketinque Domain Security
  slug: marketinque-com-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: marketinque Vulnerability Disclosure
  slug: marketinque-com-vulnerability-disclosure
  summary_line: security.txt · contact published
- kind: trust-center
  name: marketinque Trust Center
  slug: marketinque-com-trust-center
  summary_line: trust center published
slug: marketinque-com
tags:
- Marketing
- Software-as-a-Service
- Automation
- Demand Generation
- B2B
website: https://marketinque.com/
---
