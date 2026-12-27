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
- group: design
  href: https://artifacts.apis.io/helloself/conformance/helloself-conformance.yml
  title: ''
  type: Conformance
  url: conformance/helloself-conformance.yml
- group: agent
  href: https://artifacts.apis.io/helloself/llms/helloself-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/helloself-llms.txt
- group: other
  href: https://artifacts.apis.io/helloself/hosts/helloself-hosts.yml
  title: ''
  type: Hosts
  url: hosts/helloself-hosts.yml
- group: other
  href: https://artifacts.apis.io/helloself/vendors/helloself-vendors.yml
  title: ''
  type: Vendors
  url: vendors/helloself-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.helloself.com/terms-and-conditions
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/HelloSelf
- group: auth
  href: https://artifacts.apis.io/helloself/security/helloself-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/helloself-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.helloself.com
coverage:
  checked: '2026-12-03'
  detail: Provider's public website offers HTML docs but no machine‑readable OpenAPI, AsyncAPI, GraphQL, gRPC or WSDL contracts.
  evidence:
  - status: 200
    url: https://www.helloself.com
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-12-03'
description: HelloSelf is a mental health platform that connects members with accredited therapists and coaches, offering evidence‑based therapy, neurodiversity coaching, and AI‑assisted companion tools. It partners with major insurers such as BUPA and AXA to provide covered therapy services, and operates a subscription model for ongoing support. The company aims to make accessible, personalized mental healthcare available to everyone, leveraging technology to improve outcomes and reduce barriers to treatment.
image: https://www.helloself.com/assets/6597de4aee0e1d236547e1d8/6597de4aee0e1d236547e3ca_refer2.webp
layout: provider
modified: '2026-12-03'
name: HelloSelf
nav: Providers
network: true
overview: HelloSelf is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Mental Health, Therapy, Artificial Intelligence, Subscription, and Insurers.
random_paper: 38
score:
  band: minimal
  composite: 9.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.48
      facet: regulatory
      mean: 12.1
      score: 8.9
      weight: 0.15
    base: 10.05
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 9.57
  coverage:
    artifact_dirs: 11
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 8.5
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 55.4
    operational_transparency: 4.8
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 9.6
  provenance:
    conformance: first-party
    mcp: unknown
  regulatory:
    applies: true
    jurisdictions:
    - jurisdiction: EU
      standard: gdpr
    jurisdictions_satisfied: 1
    matched_via: tags
    regime: Health
    regime_id: health
    score: 8.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/helloself/helloself-2026-12-08T214309.png
security:
- kind: domain-security
  name: HelloSelf Domain Security
  slug: helloself-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: helloself
tags:
- Mental Health
- Therapy
- Artificial Intelligence
- Subscription
- Insurers
website: https://www.helloself.com
---
