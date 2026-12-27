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
- description: GraphQL endpoint providing schema for Tally Health services
  name: GraphQL API
  slug: graphql-api
artifact_total: 2
common:
- group: agent
  href: https://artifacts.apis.io/tallyhealth/llms/tallyhealth-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/tallyhealth-llms.txt
- group: agent
  href: https://artifacts.apis.io/tallyhealth/well-known/tallyhealth-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/tallyhealth-well-known.yml
- group: other
  href: https://artifacts.apis.io/tallyhealth/hosts/tallyhealth-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/tallyhealth-hosts.yml
- group: other
  href: https://artifacts.apis.io/tallyhealth/vendors/tallyhealth-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/tallyhealth-vendors.yml
- group: auth
  href: https://artifacts.apis.io/tallyhealth/security/tallyhealth-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/tallyhealth-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://tallyhealth.com
- group: company
  title: ''
  type: Blog
  url: https://tallyhealth.com/blogs/learn
- group: operate
  title: ''
  type: HelpCenter
  url: https://support.tallyhealth.com/en-US
- group: commercial
  title: ''
  type: TermsOfService
  url: https://tallyhealth.com/policies/terms-of-service
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://tallyhealth.com/policies/privacy-policy
- group: other
  title: ''
  type: Image
  url: https://tallyhealth.com/cdn/shop/files/tally-og-preview.jpg?v=1739316124
created: '2026-12-23'
description: Founded to change the way we age, Tally Health helps you unlock a new biological destiny and slow cellular aging. It offers a proprietary diagnostic test, personalized Action Plans, and daily supplements based on cutting‑edge longevity research, enabling users to live better, longer.
image: http://tallyhealth.com/cdn/shop/files/tally-og-preview.jpg?v=1739316124
layout: provider
modified: '2026-12-23'
name: Tally Health
nav: Providers
network: true
overview: 'Tally Health is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Supplements, Longevity, Healthspan, Aging, and HSA/FSA.


  Tally Health''s developer surface includes engineering blog and 10 more developer resources.'
random_paper: 20
score:
  band: emerging
  composite: 11.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.83
      facet: regulatory
      mean: 15.1
      score: 9.6
      weight: 0.15
    base: 12.12
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 11.3
  coverage:
    artifact_dirs: 9
    catalog_earned: 37.0
    catalog_earned_first_party: 0.0
    catalog_gap: 78.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 17.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 7.0
    discoverability: 73.2
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 9.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Tally Health Domain Security
  slug: tallyhealth-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: tallyhealth
tags:
- Supplements
- Longevity
- Healthspan
- Aging
- HSA/FSA
website: https://tallyhealth.com
---
