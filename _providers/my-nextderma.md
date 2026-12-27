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
- description: GraphQL API for My NextDerma providing dermatology service data.
  name: My NextDerma GraphQL API
  slug: my-nextderma-graphql-api
artifact_total: 2
common:
- group: agent
  href: https://artifacts.apis.io/my-nextderma/llms/my-nextderma-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/my-nextderma-llms.txt
- group: agent
  href: https://artifacts.apis.io/my-nextderma/well-known/my-nextderma-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/my-nextderma-well-known.yml
- group: other
  href: https://artifacts.apis.io/my-nextderma/hosts/my-nextderma-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/my-nextderma-hosts.yml
- group: other
  href: https://artifacts.apis.io/my-nextderma/vendors/my-nextderma-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/my-nextderma-vendors.yml
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://mynextderma.com/policies/privacy-policy
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/mynextderma
- group: auth
  href: https://artifacts.apis.io/my-nextderma/security/my-nextderma-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/my-nextderma-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://mynextderma.com
created: '2026-12-22'
description: My NextDerma provides online dermatology consultations across Mexico, connecting patients with certified dermatologists via a web platform. Users can schedule virtual appointments, receive diagnoses, and obtain prescription treatments from recognized laboratories at affordable prices. The service emphasizes accessibility, convenience, and professional medical care through a secure, Shopify‑powered storefront.
image: http://mynextderma.com/cdn/shop/files/Asset_3.jpg?height=628&pad_color=ffffff&v=1651420910&width=1200
layout: provider
modified: '2026-12-22'
name: My NextDerma
nav: Providers
network: true
overview: My NextDerma is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Dermatology, Telehealth, Healthcare, and Mexico.
random_paper: 3
score:
  band: minimal
  composite: 8.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.23
      facet: regulatory
      mean: 12.1
      score: 3.9
      weight: 0.15
    base: 9.64
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 8.41
  coverage:
    artifact_dirs: 9
    catalog_earned: 37.0
    catalog_earned_first_party: 0.0
    catalog_gap: 78.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 8.5
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 73.2
    operational_transparency: 4.8
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 3.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: My NextDerma Domain Security
  slug: my-nextderma-domain-security
  summary_line: TLSv1.3 · HSTS
slug: my-nextderma
tags:
- Company
- Dermatology
- Telehealth
- Healthcare
- Mexico
website: https://mynextderma.com
---
