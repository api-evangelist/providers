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
- description: Nativepet GraphQL API providing schema information.
  name: GraphQL API
  slug: graphql-api
artifact_total: 2
common:
- group: agent
  href: https://artifacts.apis.io/nativepet/llms/nativepet-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/nativepet-llms.txt
- group: agent
  href: https://artifacts.apis.io/nativepet/well-known/nativepet-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/nativepet-well-known.yml
- group: other
  href: https://artifacts.apis.io/nativepet/hosts/nativepet-hosts.yml
  title: ''
  type: Hosts
  url: hosts/nativepet-hosts.yml
- group: other
  href: https://artifacts.apis.io/nativepet/vendors/nativepet-vendors.yml
  title: ''
  type: Vendors
  url: vendors/nativepet-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://nativepet.com/policies/terms-of-service
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://nativepet.com/policies/privacy-policy
- group: company
  title: ''
  type: Newsroom
  url: https://nativepet.com/blogs/press
- group: start
  title: ''
  type: Login
  url: https://nativepet.com/a/account/login
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/nativepet
- group: auth
  href: https://artifacts.apis.io/nativepet/security/nativepet-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/nativepet-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://nativepet.com
created: '2026-12-16'
description: Nativepet is an e‑commerce brand that sells pet health supplements and nutrition products for dogs and cats. Their online store offers vitamins, probiotics, joint support, skin and coat care, and other wellness items aimed at improving pet health and longevity. The company provides product information, ingredient details, and purchasing options through a public website, but does not expose a public API for programmatic access.
image: http://nativepet.com/cdn/shop/files/NP-LinkPreview-1200x1200_8a25b0ab-34f9-42b1-a01f-6883ad9907f2.gif?v=1771016887
layout: provider
modified: '2026-12-16'
name: Nativepet
nav: Providers
network: true
overview: Nativepet is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, E-Commerce, Pet Health, Supplements, and Nutrition.
random_paper: 16
score:
  band: emerging
  composite: 13.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.42
      facet: regulatory
      mean: 12.1
      score: 9.3
      weight: 0.15
    base: 13.66
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 13.24
  coverage:
    artifact_dirs: 9
    catalog_earned: 37.0
    catalog_earned_first_party: 0.0
    catalog_gap: 78.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 27.7
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 75.0
    operational_transparency: 4.8
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 13.2
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 9.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Nativepet Domain Security
  slug: nativepet-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: nativepet
tags:
- Company
- E-Commerce
- Pet Health
- Supplements
- Nutrition
website: https://nativepet.com
---
