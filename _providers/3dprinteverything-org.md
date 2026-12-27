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
    protected_resource_metadata: false
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 14.8
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: 3D Print Everything provides an API for ordering and managing 3D prints.
  name: 3D Print Everything API
  slug: 3d-print-everything-api
artifact_total: 2
common:
- group: agent
  href: https://artifacts.apis.io/3dprinteverything-org/llms/3dprinteverything-org-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/3dprinteverything-org-llms.txt
- group: other
  href: https://artifacts.apis.io/3dprinteverything-org/hosts/3dprinteverything-org-hosts.yml
  title: ''
  type: Hosts
  url: hosts/3dprinteverything-org-hosts.yml
- group: other
  href: https://artifacts.apis.io/3dprinteverything-org/vendors/3dprinteverything-org-vendors.yml
  title: ''
  type: Vendors
  url: vendors/3dprinteverything-org-vendors.yml
- group: start
  title: ''
  type: Login
  url: https://3dprinteverything.org/staff/login
- group: auth
  href: https://artifacts.apis.io/3dprinteverything-org/security/3dprinteverything-org-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/3dprinteverything-org-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://3dprinteverything.org/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://3dprinteverything.org/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://3dprinteverything.org/privacy
- group: commercial
  href: https://artifacts.apis.io/3dprinteverything-org/terms/3dprinteverything-org-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/3dprinteverything-org-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/3dprinteverything-org/privacy/3dprinteverything-org-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/3dprinteverything-org-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/3dprinteverything-org/eligibility/3dprinteverything-org-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/3dprinteverything-org-eligibility.yml
coverage:
  checked: '2026-10-31'
  detail: No OpenAPI, AsyncAPI, GraphQL, gRPC, or WSDL contracts were found on the provider's hosts.
  evidence:
  - status: 404
    url: https://3dprinteverything.org/openapi.json
  - status: 0
    url: https://api.3dprinteverything.org/openapi.json
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-10-31'
description: 3D Print Everything is an industrial 3D printing service based in Frisco, TX, offering B2B rapid prototyping, low‑volume production, and replacement parts. Founded in 2016 by Michael Lynn, the company grew from a single bedroom printer to a fleet of Bambu Lab machines, serving engineers and manufacturers across Dallas‑Fort Worth with a range of materials including PLA, PETG, ASA, nylon, and resin.
image: https://3dprinteverything.org/brand/og-default.jpg
layout: provider
modified: '2026-10-31'
name: 3D Print Everything
nav: Providers
network: true
overview: 3D Print Everything is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include 3D Printing, Manufacturing, B2B Services, Rapid Prototyping, and Dallas-Fort Worth.
random_paper: 14
score:
  band: emerging
  composite: 13.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.66
      facet: regulatory
      mean: 15.1
      score: 10.7
      weight: 0.15
    base: 14.09
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 13.43
  coverage:
    artifact_dirs: 11
    catalog_earned: 32.0
    catalog_earned_first_party: 0.0
    catalog_gap: 83.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 38.3
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 64.3
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 13.4
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 10.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/3dprinteverything-org/3dprinteverything-org-2026-12-08T090519.png
security:
- kind: domain-security
  name: 3D Print Everything Domain Security
  slug: 3dprinteverything-org-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: 3dprinteverything-org
tags:
- 3D Printing
- Manufacturing
- B2B Services
- Rapid Prototyping
- Dallas-Fort Worth
website: https://3dprinteverything.org/
---
