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
- description: Mediawork provides a public API for its CRM and scheduling platform.
  name: Mediawork API
  slug: mediawork-api
artifact_total: 5
common:
- group: commercial
  href: https://artifacts.apis.io/mediawork-io/plans/mediawork-io-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/mediawork-io-plans-pricing.yml
- group: agent
  href: https://artifacts.apis.io/mediawork-io/llms/mediawork-io-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/mediawork-io-llms.txt
- group: auth
  href: https://artifacts.apis.io/mediawork-io/well-known/mediawork-io-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/mediawork-io-security.txt
- group: auth
  href: https://artifacts.apis.io/mediawork-io/well-known/mediawork-io-mediawork-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/mediawork-io-mediawork-security.txt
- group: auth
  href: https://artifacts.apis.io/mediawork-io/well-known/mediawork-io-app-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/mediawork-io-app-security.txt
- group: agent
  href: https://artifacts.apis.io/mediawork-io/well-known/mediawork-io-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/mediawork-io-well-known.yml
- group: other
  href: https://artifacts.apis.io/mediawork-io/hosts/mediawork-io-hosts.yml
  title: ''
  type: Hosts
  url: hosts/mediawork-io-hosts.yml
- group: other
  href: https://artifacts.apis.io/mediawork-io/vendors/mediawork-io-vendors.yml
  title: ''
  type: Vendors
  url: vendors/mediawork-io-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.mediawork.io/terms
- group: auth
  title: ''
  type: Security
  url: https://www.mediawork.io/security
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.mediawork.io/privacy
- group: commercial
  title: ''
  type: Pricing
  url: https://www.mediawork.io/pricing
- group: company
  title: ''
  type: Blog
  url: https://www.mediawork.io/blog
- group: auth
  href: https://artifacts.apis.io/mediawork-io/security/mediawork-io-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/mediawork-io-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/mediawork-io/security/mediawork-io-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/mediawork-io-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/mediawork-io/security/mediawork-io-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/mediawork-io-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://mediawork.io/
coverage:
  checked: '2026-11-18'
  detail: No OpenAPI, AsyncAPI, GraphQL, or other machine‑readable contract was found on the provider's hosts.
  evidence:
  - status: 0
    url: https://api.mediawork.io/openapi.json
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-18'
description: Mediawork provides CRM, quoting, scheduling, cost tracking and invoicing for media production, post‑production and distribution. Founded by industry professionals, it connects the media supply chain from first enquiry to final invoice, offering tools for teams to manage projects, budgets and client relationships efficiently.
image: https://www.mediawork.io/og/mediawork.png
layout: provider
modified: '2026-11-18'
name: Mediawork
nav: Providers
network: true
overview: 'Mediawork is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include CRM, Quoting, Scheduling, Cost Tracking, and Billing.


  Mediawork''s developer surface includes pricing, engineering blog, and 15 more developer resources.'
plans:
- name: Mediawork Plans Pricing
  plan_count: 7
  slug: mediawork-io-plans-pricing
random_paper: 24
score:
  band: emerging
  composite: 23.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.37
      facet: regulatory
      mean: 15.1
      score: 30.9
      weight: 0.15
    base: 20.68
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 23.05
  coverage:
    artifact_dirs: 12
    catalog_earned: 44.0
    catalog_earned_first_party: 12.0
    catalog_gap: 71.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 57.4
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 2.3
    discoverability: 75.0
    operational_transparency: 9.5
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 23.0
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 30.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/mediawork-io/mediawork-io-2026-12-08T230546.png
security:
- kind: domain-security
  name: Mediawork Domain Security
  slug: mediawork-io-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Mediawork Vulnerability Disclosure
  slug: mediawork-io-vulnerability-disclosure
  summary_line: security.txt · contact published
- kind: trust-center
  name: Mediawork Trust Center
  slug: mediawork-io-trust-center
  summary_line: trust center published
slug: mediawork-io
tags:
- CRM
- Quoting
- Scheduling
- Cost Tracking
- Billing
- Media Production Management
- Post‑Production
- Freelance Creatives
website: https://mediawork.io/
---
