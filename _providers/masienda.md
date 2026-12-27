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
    agentic_commerce: platform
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
    protected_resource_metadata: verified
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 4.4
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: GraphQL endpoint providing access to Masienda's product and order data.
  name: Masienda GraphQL API
  slug: masienda-graphql-api
artifact_total: 2
common:
- group: agent
  href: https://artifacts.apis.io/masienda/llms/masienda-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/masienda-llms.txt
- group: agent
  href: https://artifacts.apis.io/masienda/well-known/masienda-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/masienda-well-known.yml
- group: other
  href: https://artifacts.apis.io/masienda/hosts/masienda-hosts.yml
  title: ''
  type: Hosts
  url: hosts/masienda-hosts.yml
- group: other
  href: https://artifacts.apis.io/masienda/vendors/masienda-vendors.yml
  title: ''
  type: Vendors
  url: vendors/masienda-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://masienda.com/pages/terms-of-service
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://masienda.com/pages/privacy-policy
- group: auth
  href: https://artifacts.apis.io/masienda/security/masienda-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/masienda-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://masienda.com/
created: '2026-12-15'
description: Masienda is a culinary brand that specializes in authentic Mexican kitchen essentials, offering heirloom corn, masa harina, organic tortillas, and a range of traditional cooking tools. Founded in 2014, the company supplies both professional chefs and home cooks, with products available in thousands of grocery stores across the United States. Masienda is a certified B Corporation, committed to sustainable sourcing, social responsibility, and transparent business practices, as highlighted in its annual sourcing reports.
image: http://masienda.com/cdn/shop/files/Masienda_Bestsellers1200.png?v=1713280218
layout: provider
modified: '2026-12-15'
name: Masienda
nav: Providers
network: true
overview: Masienda is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Food, E-Commerce, Mexican Cuisine, B Corporation, and Sustainable.
random_paper: 34
score:
  band: minimal
  composite: 10.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.74
      facet: regulatory
      mean: 15.1
      score: 10.2
      weight: 0.15
    base: 10.72
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 9.99
  coverage:
    artifact_dirs: 9
    catalog_earned: 37.0
    catalog_earned_first_party: 0.0
    catalog_gap: 78.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 17.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 73.2
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 10.0
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 10.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Masienda Domain Security
  slug: masienda-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: masienda
tags:
- Food
- E-Commerce
- Mexican Cuisine
- B Corporation
- Sustainable
website: https://masienda.com/
---
