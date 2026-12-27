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
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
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
  score: 18.3
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 1
common:
- group: agent
  href: https://artifacts.apis.io/specialedlaw-com/llms/specialedlaw-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/specialedlaw-com-llms.txt
- group: agent
  href: https://artifacts.apis.io/specialedlaw-com/well-known/specialedlaw-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/specialedlaw-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/specialedlaw-com/hosts/specialedlaw-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/specialedlaw-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/specialedlaw-com/vendors/specialedlaw-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/specialedlaw-com-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://specialedlaw.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://specialedlaw.com/privacy
- group: other
  title: ''
  type: Leadership
  url: https://specialedlaw.com/about/leadership
- group: auth
  href: https://artifacts.apis.io/specialedlaw-com/security/specialedlaw-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/specialedlaw-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://specialedlaw.com/
coverage:
  checked: '2026-11-25'
  detail: No OpenAPI, AsyncAPI, GraphQL, gRPC, or WSDL contracts were found on the API host or docs host.
  evidence:
  - status: 404
    url: https://api.specialedlaw.com/openapi.json
  - status: 404
    url: https://api.specialedlaw.com/openapi.yaml
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-25'
description: Special Education Law provides an accessible search engine for special education due process decisions and rulings across multiple jurisdictions. Users can perform full-text searches, track citations, and organize saved folders for case law, facilitating educators, attorneys, and advocates in navigating complex legal landscapes.
image: https://specialedlaw.com/opengraph-image?ad2ceedef36d3dd6
layout: provider
modified: '2026-11-25'
name: Special Education Law
nav: Providers
network: true
overview: Special Education Law is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Legal Research, Special Education, Case Law Database, AI Search, and Education Law.
random_paper: 26
score:
  band: minimal
  composite: 9.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.15
      facet: regulatory
      mean: 18.4
      score: 17.4
      weight: 0.15
    base: 9.11
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 8.96
  coverage:
    artifact_dirs: 7
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 17.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 57.1
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 9.0
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Education & Research
    regime_id: education
    score: 17.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Special Education Law Domain Security
  slug: specialedlaw-com-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: specialedlaw-com
tags:
- Legal Research
- Special Education
- Case Law Database
- AI Search
- Education Law
website: https://specialedlaw.com/
---
