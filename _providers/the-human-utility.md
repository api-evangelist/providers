---
access_model:
  confidence: low
  gated: private
  gated_source:
  - x-api-posture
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
artifact_total: 1
common:
- group: auth
  href: https://artifacts.apis.io/the-human-utility/security/the-human-utility-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/the-human-utility-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.detroitwaterproject.org/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/humanutility
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.detroitwaterproject.org/terms
- group: operate
  title: ''
  type: Support
  url: https://www.detroitwaterproject.org/faqs
- group: commercial
  href: https://artifacts.apis.io/the-human-utility/terms/the-human-utility-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/the-human-utility-terms-of-service.yml
created: '2026-07-17'
description: The Human Utility (formerly the Detroit Water Project) is a Y Combinator-backed not-for-profit organization founded in 2014 by Tiffani Ashley Bell whose mission is to preserve human dignity by increasing water affordability for families across the United States. It matches families who are behind on their water bills with donors who want to help, paying utility companies directly on their behalf through crowdfunded donations, community-building, and policy action. Operating in Detroit, Baltimore, and dozens of other cities, it has helped thousands of households avoid water shutoffs. The Human Utility runs a public-facing web application for donors and recipients rather than a developer-facing API product; its source code lives in the humanutility GitHub organization. This profile was surfaced as a Y Combinator portfolio company and enriched with identity and link details; no public API surface was found.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/the-human-utility.png
layout: provider
modified: '2026-07-21'
name: The Human Utility
nav: Providers
network: true
overview: 'The Human Utility is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Non-Profit, Water, Utilities, and Social Impact.


  The Human Utility''s developer surface includes support and 5 more developer resources.'
random_paper: 16
score:
  band: minimal
  composite: 7.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.37
      facet: regulatory
      mean: 13.2
      score: 4.1
      weight: 0.15
    base: 8.94
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 7.58
  coverage:
    artifact_dirs: 6
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 12.8
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 4.7
    discoverability: 48.2
    operational_transparency: 4.8
  previous_composite: 7.6
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Energy & Utilities
    regime_id: energy_utilities
    score: 4.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/the-human-utility/the-human-utility-2026-09-02T163352.png
security:
- kind: domain-security
  name: The Human Utility Domain Security
  slug: the-human-utility-domain-security
  summary_line: TLSv1.2 · DMARC
slug: the-human-utility
tags:
- Company
- Non-Profit
- Water
- Utilities
- Social Impact
- Crowdfunding
- Civic Tech
- Y Combinator
website: https://www.detroitwaterproject.org/
---
