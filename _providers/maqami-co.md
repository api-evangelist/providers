---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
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
    well_known_catalog: true
  schema_version: '0.2'
  score: 2.8
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Travel booking API providing hotel and flight search and booking via AI-driven MCP server.
  name: MAQAMI Travel API
  slug: maqami-travel-api
artifact_total: 3
common:
- group: auth
  title: ''
  type: Security
  url: https://github.com/negm17111995/mcp-server/blob/main/SECURITY.md
- group: agent
  href: https://artifacts.apis.io/maqami-co/llms/maqami-co-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/maqami-co-llms.txt
- group: auth
  href: https://artifacts.apis.io/maqami-co/well-known/maqami-co-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/maqami-co-security.txt
- group: agent
  href: https://artifacts.apis.io/maqami-co/well-known/maqami-co-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/maqami-co-well-known.yml
- group: other
  href: https://artifacts.apis.io/maqami-co/hosts/maqami-co-hosts.yml
  title: ''
  type: Hosts
  url: hosts/maqami-co-hosts.yml
- group: other
  href: https://artifacts.apis.io/maqami-co/vendors/maqami-co-vendors.yml
  title: ''
  type: Vendors
  url: vendors/maqami-co-vendors.yml
- group: other
  title: ''
  type: Leadership
  url: https://maqami.co/team/
- group: auth
  href: https://artifacts.apis.io/maqami-co/security/maqami-co-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/maqami-co-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/maqami-co/security/maqami-co-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/maqami-co-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://maqami.co/
- group: docs
  title: ''
  type: Documentation
  url: https://maqami.co/mcp/
- group: company
  title: ''
  type: Blog
  url: https://maqami.co/blog/
- group: commercial
  title: ''
  type: Pricing
  url: https://maqami.co/price-index/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://maqami.co/terms-of-service/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://maqami.co/privacy-policy/
- group: operate
  title: ''
  type: Support
  url: https://maqami.co/contact/
coverage:
  checked: '2026-11-18'
  detail: The MCP documentation page https://maqami.co/mcp/ returns HTML that appears to be a JavaScript‑rendered SPA, providing no machine‑readable OpenAPI or other contract.
  evidence:
  - status: 200
    url: https://maqami.co/mcp/
  reason: js-rendered-docs
  state: unreadable
created: '2026-11-17'
description: MAQAMI LLC is a US‑registered travel company offering wholesale‑priced hotel and flight bookings through its AI‑driven MCP server. Users can sign up for free, access member‑only rates up to 10 % lower than guest prices, and book instantly with Stripe payment integration. The platform provides a searchable catalog of over 3 million properties worldwide, destination guides, and business travel solutions. MAQAMI emphasizes transparent pricing, 24/7 support, and compliance with PCI DSS Level 1 standards.
layout: provider
modified: '2026-11-17'
name: MAQAMI
nav: Providers
network: true
overview: 'MAQAMI is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Travel, Hotel Booking, Flight Booking, Wholesale Pricing, and Artificial Intelligence.


  MAQAMI''s developer surface includes documentation, engineering blog, pricing, support, and 12 more developer resources.'
random_paper: 5
score:
  band: emerging
  composite: 17.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.63
      facet: regulatory
      mean: 15.1
      score: 19.3
      weight: 0.15
    base: 16.92
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 17.54
  coverage:
    artifact_dirs: 11
    catalog_earned: 30.0
    catalog_earned_first_party: 0.0
    catalog_gap: 85.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 25.5
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 16.3
    discoverability: 73.2
    operational_transparency: 9.5
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 17.5
  provenance:
    mcp: unknown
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
screenshot: https://apis.io/screenshots/maqami-co/maqami-co-2026-12-08T230055.png
security:
- kind: domain-security
  name: MAQAMI Domain Security
  slug: maqami-co-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: MAQAMI Vulnerability Disclosure
  slug: maqami-co-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: maqami-co
tags:
- Travel
- Hotel Booking
- Flight Booking
- Wholesale Pricing
- Artificial Intelligence
website: https://maqami.co/
---
