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
- description: GraphQL endpoint discovered at https://www.circeus.com/api/graphql
  name: Circeus GraphQL API
  slug: circeus-graphql-api
artifact_total: 2
common:
- group: agent
  href: https://artifacts.apis.io/circeus/llms/circeus-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/circeus-llms.txt
- group: agent
  href: https://artifacts.apis.io/circeus/well-known/circeus-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/circeus-well-known.yml
- group: other
  href: https://artifacts.apis.io/circeus/hosts/circeus-hosts.yml
  title: ''
  type: Hosts
  url: hosts/circeus-hosts.yml
- group: other
  href: https://artifacts.apis.io/circeus/vendors/circeus-vendors.yml
  title: ''
  type: Vendors
  url: vendors/circeus-vendors.yml
- group: company
  title: ''
  type: Newsroom
  url: https://www.circeus.com/pages/media
- group: auth
  href: https://artifacts.apis.io/circeus/security/circeus-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/circeus-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://circeus.com/
- group: docs
  title: ''
  type: Documentation
  url: https://www.circeus.com/pages/our-ai-platform
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.circeus.com/policies/privacy-policy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.circeus.com/policies/terms-of-service
created: '2026-12-14'
description: Circeus is an AI-native holding company that acquires and evolves mission‑critical software businesses. It offers a platform connecting data across its portfolio, providing AI‑driven insights, operational support, and growth resources to founders, operators, and investors. The firm focuses on sustainable, long‑term value creation through strategic acquisitions and scaling of software products.
image: https://www.circeus.com/cdn/shop/files/Circeus-Thumbnail-v1_2ec63945-d9c3-436d-8a92-aba3be2e38e3.png?v=1787327017
layout: provider
modified: '2026-12-14'
name: Circeus
nav: Providers
network: true
overview: 'Circeus is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Artificial Intelligence, Holding Company, Software Acquisitions, and Portfolio.


  Circeus'' developer surface includes documentation and 9 more developer resources.'
random_paper: 30
score:
  band: emerging
  composite: 11.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.64
      facet: regulatory
      mean: 15.1
      score: 10.8
      weight: 0.15
    base: 11.87
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 11.23
  coverage:
    artifact_dirs: 8
    catalog_earned: 32.0
    catalog_earned_first_party: 0.0
    catalog_gap: 83.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 17.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 9.3
    discoverability: 66.1
    operational_transparency: 0.0
  previous_composite: 11.2
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 10.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Circeus Domain Security
  slug: circeus-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: circeus
tags:
- Company
- Artificial Intelligence
- Holding Company
- Software Acquisitions
- Portfolio
website: https://circeus.com/
---
