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
api_count: 0
artifact_total: 1
common:
- group: other
  href: https://artifacts.apis.io/speakaboos/hosts/speakaboos-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/speakaboos-hosts.yml
- group: auth
  href: https://artifacts.apis.io/speakaboos/security/speakaboos-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/speakaboos-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://speakaboos.com
coverage:
  checked: '2026-12-24'
  detail: speakaboos.com serves only the default "Test Page for the Nginx HTTP Server on Amazon Linux" (spec paths /openapi.json, /swagger.json, /api-docs return 404) and the brand was merged into Homer in 2017, so there is no API surface or contract to profile.
  evidence:
  - status: 200
    url: https://speakaboos.com
  - status: 404
    url: https://speakaboos.com/openapi.json
  - status: 404
    url: https://speakaboos.com/swagger.json
  reason: defunct
  state: none
created: '2026-12-22'
description: Speakaboos was a New York City children's literacy startup, founded in 2008, that published a library of interactive storybooks, read-along videos and educational songs for children aged 2 to 6 through web and mobile apps. In January 2017 Speakaboos acquired Homer, the maker of a learn-to-read app, and the combined teams and products were merged under the Homer brand. Its historical domain speakaboos.com now serves only a default nginx test page, and no public developer API, documentation or developer portal has been found for the company.
layout: provider
modified: '2026-12-24'
name: Speakaboos
nav: Providers
network: true
overview: Speakaboos is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Education, Children, Literacy, and Reading.
random_paper: 24
score:
  band: minimal
  composite: 1.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -2.59
      facet: regulatory
      mean: 18.4
      score: 1.1
      weight: 0.15
    base: 4.46
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 1.87
  coverage:
    artifact_dirs: 8
    catalog_earned: 25.0
    catalog_earned_first_party: 0.0
    catalog_gap: 90.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 0.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 44.6
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Education & Research
    regime_id: education
    score: 1.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Speakaboos Domain Security
  slug: speakaboos-domain-security
  summary_line: TLSv1.2
slug: speakaboos
tags:
- Company
- Education
- Children
- Literacy
- Reading
- Mobile App
- EdTech
website: https://speakaboos.com
---
