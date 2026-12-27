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
    well_known_catalog: false
  schema_version: '0.2'
  score: 0.0
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 2
common:
- group: auth
  href: https://artifacts.apis.io/porch/security/porch-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/porch-vulnerability-disclosure.yml
- group: auth
  title: ''
  type: Security
  url: https://porch.com/responsible-disclosure
- group: auth
  href: https://artifacts.apis.io/porch/security/porch-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/porch-domain-security.yml
- group: agent
  href: https://artifacts.apis.io/porch/well-known/porch-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/porch-well-known.yml
- group: company
  title: ''
  type: Website
  url: https://porch.com
- group: company
  title: ''
  type: CompanyWebsite
  url: https://porchgroup.com
- group: auth
  href: https://artifacts.apis.io/porch/well-known/porch-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/porch-security.txt
created: '2026-07-17'
description: Porch Group is a home services and home insurance platform operating across the full lifecycle of the home. Trading on Nasdaq as PRCH, the company combines a vertical software business for home inspectors, moving companies, title and mortgage providers, and contractors with a consumer-facing home insurance carrier (Porch Insurance Reciprocal Exchange), home warranty, and a moving-concierge app that helps homeowners set up utilities, security, and services. Porch reaches a large share of U.S. homebuyers each year through its inspection-software network, using that unique early-in-the-home-lifecycle data to power insurance, warranty, and moving offerings. This profile was seeded as a Battery Ventures portfolio lead and enriched by the API Evangelist pipeline; Porch publishes no public developer API, but it does operate a responsible disclosure program and RFC 9116 security.txt.
image: https://porch.com/favicon.ico
layout: provider
modified: '2026-07-20'
name: Porch
nav: Providers
network: true
overview: Porch is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Home Services, Insurance, Insurtech, and PropTech.
random_paper: 20
score:
  band: minimal
  composite: 5.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.69
      facet: regulatory
      mean: 16.6
      score: 12.0
      weight: 0.15
    base: 6.06
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 5.37
  coverage:
    artifact_dirs: 4
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 0.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 48.2
    operational_transparency: 9.5
  previous_composite: 5.4
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Insurance
    regime_id: insurance
    score: 12.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/porch/porch-2026-09-02T151755.png
security:
- kind: domain-security
  name: Porch Domain Security
  slug: porch-domain-security
  summary_line: TLSv1.3 · DMARC
- kind: vulnerability-disclosure
  name: Porch Vulnerability Disclosure
  slug: porch-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: porch
tags:
- Company
- Home Services
- Insurance
- Insurtech
- PropTech
- Home Warranty
- Moving
- Real Estate
website: https://porch.com
---
