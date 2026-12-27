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
- group: agent
  href: https://artifacts.apis.io/elevatek12-com/llms/elevatek12-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/elevatek12-com-llms.txt
- group: other
  href: https://artifacts.apis.io/elevatek12-com/hosts/elevatek12-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/elevatek12-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/elevatek12-com/vendors/elevatek12-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/elevatek12-com-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.elevatek12.com/terms/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.elevatek12.com/privacy/
- group: company
  title: ''
  type: Newsroom
  url: https://www.elevatek12.com/press/
- group: company
  title: ''
  type: Blog
  url: https://www.elevatek12.com/blog/
- group: auth
  href: https://artifacts.apis.io/elevatek12-com/security/elevatek12-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/elevatek12-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.elevatek12.com/
- group: commercial
  href: https://artifacts.apis.io/elevatek12-com/terms/elevatek12-com-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/elevatek12-com-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/elevatek12-com/privacy/elevatek12-com-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/elevatek12-com-privacy-policy.yml
coverage:
  checked: '2026-10-29'
  detail: No OpenAPI, AsyncAPI, GraphQL, or other machine‑readable contract was found at the provider's API host.
  evidence:
  - status: error
    url: https://api.elevatek12.com/openapi.json
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-10-29'
description: Elevate K‑12 provides live online teaching solutions for K‑12 schools, offering a catalog of live streaming courses across core, elective, and special education subjects. Districts can subscribe to tiered live teaching services, enabling teachers to deliver real‑time instruction, assessments, and support to students remotely. The platform, recently acquired by Fullmind Learning, serves numerous school districts nationwide, emphasizing flexible, high‑quality virtual classroom experiences.
image: https://www.elevatek12.com/wp-content/uploads/2022/05/Elevate-Open-Graph.jpg
layout: provider
modified: '2026-10-29'
name: Elevate
nav: Providers
network: true
overview: 'Elevate is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Education, K-12, Live Streaming, Online Teaching, and Software-as-a-Service.


  Elevate''s developer surface includes engineering blog and 10 more developer resources.'
random_paper: 32
score:
  band: minimal
  composite: 10.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.15
      facet: regulatory
      mean: 18.4
      score: 10.7
      weight: 0.15
    base: 11.27
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 10.12
  coverage:
    artifact_dirs: 12
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 25.5
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 2.3
    discoverability: 57.1
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 10.1
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: tags
    regime: Education & Research
    regime_id: education
    score: 10.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/elevatek12-com/elevatek12-com-2026-11-03T131423.png
security:
- kind: domain-security
  name: Elevate Domain Security
  slug: elevatek12-com-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: elevatek12-com
tags:
- Education
- K-12
- Live Streaming
- Online Teaching
- Software-as-a-Service
website: https://www.elevatek12.com/
---
