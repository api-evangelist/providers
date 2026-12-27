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
- description: GraphQL API for LeafWorks platform providing access to botanical genetic testing data.
  name: LeafWorks GraphQL API
  slug: leafworks-graphql-api
artifact_total: 2
common:
- group: agent
  href: https://artifacts.apis.io/leafworks/llms/leafworks-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/leafworks-llms.txt
- group: agent
  href: https://artifacts.apis.io/leafworks/well-known/leafworks-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/leafworks-well-known.yml
- group: other
  href: https://artifacts.apis.io/leafworks/hosts/leafworks-hosts.yml
  title: ''
  type: Hosts
  url: hosts/leafworks-hosts.yml
- group: other
  href: https://artifacts.apis.io/leafworks/vendors/leafworks-vendors.yml
  title: ''
  type: Vendors
  url: vendors/leafworks-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://leafworks.com/pages/terms-conditions
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://leafworks.com/pages/privacy-policy
- group: company
  title: ''
  type: Newsroom
  url: https://leafworks.com/blogs/news/entering-the-3rd-generation-of-dna-testing-in-botanicals
- group: auth
  href: https://artifacts.apis.io/leafworks/security/leafworks-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/leafworks-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://leafworks.com/
created: '2026-12-05'
description: LeafWorks provides botanical genetic testing services, specializing in DNA sex testing, pathogen identification, and adulteration detection for cannabis and hemp products. Based in Sebastopol, CA, the company offers reagent kits, consulting, and research services to ensure product authenticity and safety for growers, manufacturers, and regulators. Their platform combines advanced genomics with microscopy to deliver reliable results for the cannabis industry and broader botanical markets.
image: https://leafworks.com/cdn/shopifycloud/storefront/assets/no-image-2048-a2addb12_600x600.gif
layout: provider
modified: '2026-12-05'
name: LeafWorks
nav: Providers
network: true
overview: LeafWorks is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Biotechnology, Cannabis, DNA Testing, Genomics, and Botany.
random_paper: 14
score:
  band: minimal
  composite: 10.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.66
      facet: regulatory
      mean: 15.1
      score: 10.7
      weight: 0.15
    base: 10.9
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 10.24
  coverage:
    artifact_dirs: 10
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
    discoverability: 75.0
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 10.2
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 10.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/leafworks/leafworks-2026-12-08T224151.png
security:
- kind: domain-security
  name: LeafWorks Domain Security
  slug: leafworks-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: leafworks
tags:
- Biotechnology
- Cannabis
- DNA Testing
- Genomics
- Botany
website: https://leafworks.com/
---
