---
access_model:
  confidence: low
  label: Freemium
  onboarding: unknown
  pricing: freemium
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
- description: FitMyCall provides pricing data API (no public contract discovered).
  name: FitMyCall API
  slug: fitmycall-api
artifact_total: 4
common:
- group: commercial
  href: https://artifacts.apis.io/fitmycall-com/plans/fitmycall-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/fitmycall-com-plans-pricing.yml
- group: auth
  href: https://artifacts.apis.io/fitmycall-com/security/fitmycall-com-vulnerability-disclosure.yml
  title: ''
  type: Security
  url: security/fitmycall-com-vulnerability-disclosure.yml
- group: agent
  href: https://artifacts.apis.io/fitmycall-com/llms/fitmycall-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/fitmycall-com-llms.txt
- group: auth
  href: https://artifacts.apis.io/fitmycall-com/well-known/fitmycall-com-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/fitmycall-com-security.txt
- group: agent
  href: https://artifacts.apis.io/fitmycall-com/well-known/fitmycall-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/fitmycall-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/fitmycall-com/hosts/fitmycall-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/fitmycall-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/fitmycall-com/vendors/fitmycall-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/fitmycall-com-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://fitmycall.com/terms/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://fitmycall.com/privacy/
- group: auth
  href: https://artifacts.apis.io/fitmycall-com/security/fitmycall-com-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/fitmycall-com-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/fitmycall-com/security/fitmycall-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/fitmycall-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://fitmycall.com/
- group: commercial
  title: ''
  type: Pricing
  url: https://fitmycall.com/pricing/
- group: start
  title: ''
  type: GettingStarted
  url: https://fitmycall.com/missed-call-calculator/
- group: operate
  title: ''
  type: Support
  url: https://fitmycall.com/contact/
coverage:
  checked: '2026-11-08'
  detail: No OpenAPI, AsyncAPI, GraphQL, or other contract found on discovered hosts.
  evidence:
  - status: 404
    url: https://api.fitmycall.com/openapi.json
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-08'
description: FitMyCall provides independent, verified pricing data for AI receptionists and answering services. The site aggregates vendor pricing, updates with dated comparisons, and offers a calculator to estimate the cost of missed calls for small businesses. It aims to bring transparency to the market by presenting real numbers from vendor pages, helping businesses choose the right AI receptionist solution.
image: https://fitmycall.com/og.png
layout: provider
modified: '2026-11-08'
name: FitMyCall
nav: Providers
network: true
overview: 'FitMyCall is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Artificial Intelligence, Receptionist, Pricing, Small Business, and Transparency.


  FitMyCall''s developer surface includes pricing, getting-started guide, support, and 12 more developer resources.'
plans:
- name: FitMyCall Plans Pricing
  plan_count: 18
  slug: fitmycall-com-plans-pricing
random_paper: 9
score:
  band: emerging
  composite: 22.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.63
      facet: regulatory
      mean: 15.1
      score: 19.3
      weight: 0.15
    base: 22.22
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 22.85
  coverage:
    artifact_dirs: 10
    catalog_earned: 44.0
    catalog_earned_first_party: 12.0
    catalog_gap: 71.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 51.1
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 16.3
    discoverability: 75.0
    operational_transparency: 9.5
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 22.8
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 19.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: FitMyCall Domain Security
  slug: fitmycall-com-domain-security
  summary_line: TLSv1.3 · HSTS
- kind: vulnerability-disclosure
  name: FitMyCall Vulnerability Disclosure
  slug: fitmycall-com-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: fitmycall-com
tags:
- Artificial Intelligence
- Receptionist
- Pricing
- Small Business
- Transparency
website: https://fitmycall.com/
---
