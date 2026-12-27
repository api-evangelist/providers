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
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: false
    agentic_commerce: platform
    auth_clarity: served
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
  score: 10.7
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: GraphQL API for Alfred music data and services.
  name: Alfred GraphQL API
  slug: alfred-graphql-api
artifact_total: 2
common:
- group: agent
  href: https://artifacts.apis.io/hello-alfred/llms/hello-alfred-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/hello-alfred-llms.txt
- group: agent
  href: https://artifacts.apis.io/hello-alfred/well-known/hello-alfred-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/hello-alfred-well-known.yml
- group: other
  href: https://artifacts.apis.io/hello-alfred/hosts/hello-alfred-hosts.yml
  title: ''
  type: Hosts
  url: hosts/hello-alfred-hosts.yml
- group: other
  href: https://artifacts.apis.io/hello-alfred/vendors/hello-alfred-vendors.yml
  title: ''
  type: Vendors
  url: vendors/hello-alfred-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.alfred.com/policies/terms-of-service
- group: operate
  title: ''
  type: Support
  url: https://help.alfred.com/en-US
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.alfred.com/policies/privacy-policy
- group: company
  title: ''
  type: Newsroom
  url: https://www.alfred.com/blogs/news
- group: docs
  title: ''
  type: Documentation
  url: https://help.alfred.com/
- group: auth
  href: https://artifacts.apis.io/hello-alfred/security/hello-alfred-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/hello-alfred-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://helloalfred.com/
created: '2026-12-03'
description: Alfred is a leading provider of print and digital sheet music, method books, and educational resources for musicians and educators. It offers a vast catalog of music across genres and skill levels, supporting band, orchestra, choir, and solo performers. The company also provides licensing, publishing services, and digital cloud solutions for music distribution and practice.
image: http://www.alfred.com/cdn/shop/files/Alfred_LTP.png?v=1779051492
layout: provider
modified: '2026-12-03'
name: Alfred
nav: Providers
network: true
overview: 'Alfred is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Music, Sheet Music, Education, Publishing, and Digital.


  Alfred''s developer surface includes support, documentation, and 9 more developer resources.'
random_paper: 39
score:
  band: emerging
  composite: 13.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.31
      facet: regulatory
      mean: 18.4
      score: 16.3
      weight: 0.15
    base: 13.7
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 13.39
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
    developer_ergonomics: 14.0
    discoverability: 75.0
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 13.4
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: tags
    regime: Education & Research
    regime_id: education
    score: 16.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/hello-alfred/hello-alfred-2026-12-08T214244.png
security:
- kind: domain-security
  name: Alfred Domain Security
  slug: hello-alfred-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: hello-alfred
tags:
- Music
- Sheet Music
- Education
- Publishing
- Digital
website: https://helloalfred.com/
---
