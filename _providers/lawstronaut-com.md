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
- description: Lawstronaut provides a legal data infrastructure API for developers to access legislation, regulations, and case law across jurisdictions.
  name: Lawstronaut API
  slug: lawstronaut-api
artifact_total: 3
common:
- group: commercial
  href: https://artifacts.apis.io/lawstronaut-com/plans/lawstronaut-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/lawstronaut-com-plans-pricing.yml
- group: other
  href: https://artifacts.apis.io/lawstronaut-com/hosts/lawstronaut-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/lawstronaut-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/lawstronaut-com/vendors/lawstronaut-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/lawstronaut-com-vendors.yml
- group: company
  title: ''
  type: Newsroom
  url: https://lawstronaut.com/news
- group: start
  title: ''
  type: DeveloperPortal
  url: https://lawstronaut.com/pricing/developers
- group: auth
  href: https://artifacts.apis.io/lawstronaut-com/security/lawstronaut-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/lawstronaut-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://lawstronaut.com/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://lawstronaut.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://lawstronaut.com/privacy
- group: commercial
  title: ''
  type: Pricing
  url: https://lawstronaut.com/pricing/lawyers
- group: operate
  title: ''
  type: Roadmap
  url: https://lawstronaut.com/roadmap
- group: company
  title: ''
  type: AboutUs
  url: https://lawstronaut.com/about-us
- group: operate
  title: ''
  type: Contact
  url: https://lawstronaut.com/contact
coverage:
  checked: '2026-11-15'
  detail: The provider offers a developer portal but no machine‑readable OpenAPI, GraphQL, AsyncAPI, or other contract is published.
  evidence:
  - status: 200
    url: https://lawstronaut.com/pricing/developers
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-15'
description: Lawstronaut provides a legal data infrastructure for AI systems, offering continuous, structured access to millions of legal documents across over 245 jurisdictions. Their API and MCP enable agents to retrieve up-to-date legislation, regulations, case law, and governmental records, ensuring reliable, provenance‑backed legal information for AI applications.
layout: provider
modified: '2026-11-15'
name: Lawstronaut
nav: Providers
network: true
overview: 'Lawstronaut is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Legal Tech, Artificial Intelligence, Data Infrastructure, and Law.


  Lawstronaut''s developer surface includes pricing and 12 more developer resources.'
plans:
- name: Lawstronaut Plans Pricing
  plan_count: 3
  slug: lawstronaut-com-plans-pricing
random_paper: 24
score:
  band: emerging
  composite: 16.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.08
      facet: regulatory
      mean: 15.1
      score: 7.9
      weight: 0.15
    base: 17.34
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 16.26
  coverage:
    artifact_dirs: 11
    catalog_earned: 37.0
    catalog_earned_first_party: 12.0
    catalog_gap: 78.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 51.1
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 9.3
    discoverability: 46.4
    operational_transparency: 4.8
  previous_composite: 16.3
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 7.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/lawstronaut-com/lawstronaut-com-2026-12-08T224040.png
security:
- kind: domain-security
  name: Lawstronaut Domain Security
  slug: lawstronaut-com-domain-security
  summary_line: TLSv1.3
slug: lawstronaut-com
tags:
- Legal Tech
- Artificial Intelligence
- Data Infrastructure
- Law
website: https://lawstronaut.com/
---
