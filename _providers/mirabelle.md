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
api_count: 1
apis:
- description: No public developer API is offered; the service is accessed via the Mirabelle app only.
  name: Mirabelle API
  slug: mirabelle-api
artifact_total: 2
common:
- group: other
  href: https://artifacts.apis.io/mirabelle/hosts/mirabelle-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/mirabelle-hosts.yml
- group: other
  href: https://artifacts.apis.io/mirabelle/vendors/mirabelle-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/mirabelle-vendors.yml
- group: auth
  href: https://artifacts.apis.io/mirabelle/security/mirabelle-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/mirabelle-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://mirabelle.com
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://mirabelle.com/privacy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://mirabelle.com/terms
created: '2026-12-21'
description: Mirabelle is a robot‑chef platform that automates meal preparation for households and small businesses. By leveraging AI‑driven recipe selection and a network of connected kitchen appliances, Mirabelle creates fresh, personalized meals with minimal user effort. Users can schedule cooking, customize dietary preferences, and integrate with smart home ecosystems, saving time for passions and people. The service aims to simplify daily cooking routines while maintaining high nutritional standards and culinary variety.
image: https://mirabelle.com/mirabelle-share.jpg?v=dinner18v3
layout: provider
modified: '2026-12-21'
name: Mirabelle
nav: Providers
network: true
overview: Mirabelle is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Robot Chef, Artificial Intelligence, Meal Prep, and Smart Home.
random_paper: 21
score:
  band: minimal
  composite: 8.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.91
      facet: regulatory
      mean: 15.1
      score: 9.0
      weight: 0.15
    base: 9.11
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 8.2
  coverage:
    artifact_dirs: 7
    catalog_earned: 32.0
    catalog_earned_first_party: 0.0
    catalog_gap: 83.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 17.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 57.1
    operational_transparency: 0.0
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 9.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Mirabelle Domain Security
  slug: mirabelle-domain-security
  summary_line: TLSv1.3 · HSTS
slug: mirabelle
tags:
- Company
- Robot Chef
- Artificial Intelligence
- Meal Prep
- Smart Home
- Cooking
website: https://mirabelle.com
---
