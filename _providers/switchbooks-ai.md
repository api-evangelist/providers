---
access_model:
  confidence: low
  label: Paid
  onboarding: unknown
  pricing: paid
  public: false
  source:
  - plans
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
    protected_resource_metadata: verified
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 18.3
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: API documentation is not publicly machine‑readable; the developer portal provides HTML guides and pricing but no OpenAPI/GraphQL/AsyncAPI spec.
  name: Switchbooks API
  slug: switchbooks-api
artifact_total: 5
common:
- group: commercial
  href: https://artifacts.apis.io/switchbooks-ai/plans/switchbooks-ai-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/switchbooks-ai-plans-pricing.yml
- group: agent
  href: https://artifacts.apis.io/switchbooks-ai/llms/switchbooks-ai-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/switchbooks-ai-llms.txt
- group: agent
  href: https://artifacts.apis.io/switchbooks-ai/well-known/switchbooks-ai-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/switchbooks-ai-well-known.yml
- group: other
  href: https://artifacts.apis.io/switchbooks-ai/hosts/switchbooks-ai-hosts.yml
  title: ''
  type: Hosts
  url: hosts/switchbooks-ai-hosts.yml
- group: other
  href: https://artifacts.apis.io/switchbooks-ai/vendors/switchbooks-ai-vendors.yml
  title: ''
  type: Vendors
  url: vendors/switchbooks-ai-vendors.yml
- group: auth
  title: ''
  type: Security
  url: https://switchbooks.ai/security
- group: start
  title: ''
  type: Login
  url: https://switchbooks.ai/signin
- group: start
  title: ''
  type: GettingStarted
  url: https://switchbooks.ai/community/tutorials/getting-started-with-switchbooks
- group: docs
  title: ''
  type: Documentation
  url: https://dev.switchbooks.ai/
- group: auth
  href: https://artifacts.apis.io/switchbooks-ai/security/switchbooks-ai-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/switchbooks-ai-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/switchbooks-ai/security/switchbooks-ai-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/switchbooks-ai-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/switchbooks-ai/security/switchbooks-ai-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/switchbooks-ai-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://switchbooks.ai/
- group: operate
  title: ''
  type: Support
  url: https://switchbooks.ai/support
- group: company
  title: ''
  type: Blog
  url: https://switchbooks.ai/blog
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://switchbooks.ai/privacy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://switchbooks.ai/terms
- group: commercial
  title: ''
  type: Pricing
  url: https://switchbooks.ai/pricing
coverage:
  checked: '2026-11-26'
  detail: Provider's developer portal offers HTML guides but no machine‑readable OpenAPI, GraphQL, AsyncAPI, or other contract.
  evidence:
  - status: 200
    url: https://switchbooks.ai/guides
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-26'
description: Switchbooks provides AI‑powered bookkeeping software for small businesses and accountants. The platform automates transaction categorization, financial reporting, and multi‑company consolidation, offering a conversational AI assistant that can answer bookkeeping queries, generate profit‑and‑loss statements, and handle payroll and expenses. Pricing starts at $25 per month with all features included, and the service integrates with tools like Stripe, Gusto, and popular accounting software. Switchbooks aims to simplify accounting workflows through AI, reducing the need for traditional bookkeeping services.
image: https://switchbooks.ai/og-image.png
layout: provider
modified: '2026-11-26'
name: Switchbooks
nav: Providers
network: true
overview: 'Switchbooks is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Artificial Intelligence, Bookkeeping, Small Business, and Accounting.


  Switchbooks'' developer surface includes getting-started guide, documentation, support, engineering blog, pricing, and 13 more developer resources.'
plans:
- name: Switchbooks Plans Pricing
  plan_count: 1
  slug: switchbooks-ai-plans-pricing
random_paper: 7
score:
  band: thin
  composite: 27.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.06
      facet: regulatory
      mean: 15.1
      score: 28.8
      weight: 0.15
    base: 25.17
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 27.22
  coverage:
    artifact_dirs: 10
    catalog_earned: 40.0
    catalog_earned_first_party: 8.0
    catalog_gap: 75.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 59.6
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 27.9
    discoverability: 64.3
    operational_transparency: 9.5
  previous_composite: 27.2
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 28.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Switchbooks Domain Security
  slug: switchbooks-ai-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Switchbooks Vulnerability Disclosure
  slug: switchbooks-ai-vulnerability-disclosure
  summary_line: no policy recorded
- kind: trust-center
  name: Switchbooks Trust Center
  slug: switchbooks-ai-trust-center
  summary_line: trust center published
slug: switchbooks-ai
tags:
- Company
- Artificial Intelligence
- Bookkeeping
- Small Business
- Accounting
website: https://switchbooks.ai/
---
