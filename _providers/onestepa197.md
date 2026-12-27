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
  href: https://artifacts.apis.io/onestepa197/llms/onestepa197-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/onestepa197-llms.txt
- group: other
  href: https://artifacts.apis.io/onestepa197/hosts/onestepa197-hosts.yml
  title: ''
  type: Hosts
  url: hosts/onestepa197-hosts.yml
- group: other
  href: https://artifacts.apis.io/onestepa197/vendors/onestepa197-vendors.yml
  title: ''
  type: Vendors
  url: vendors/onestepa197-vendors.yml
- group: build
  href: https://artifacts.apis.io/onestepa197/packages/onestepa197-packages.yml
  title: ''
  type: SDKs
  url: packages/onestepa197-packages.yml
- group: build
  href: https://artifacts.apis.io/onestepa197/packages/onestepa197-packages.yml
  title: ''
  type: Packages
  url: packages/onestepa197-packages.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.onestep.co/resources/terms-and-conditions
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.onestep.co/resources/privacy-policy-2
- group: company
  title: ''
  type: Newsroom
  url: https://onestep.co/news/meet-stephanie-wakeman-of-onestep
- group: auth
  href: https://artifacts.apis.io/onestepa197/security/onestepa197-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/onestepa197-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.onestep.co
coverage:
  checked: '2026-12-17'
  detail: No public developer program or API documentation was found; attempts to fetch OpenAPI spec at api.onestep.co returned no response.
  evidence:
  - status: no-response
    url: https://api.onestep.co/openapi.json
  reason: no-developer-program
  state: none
created: '2026-12-17'
description: OneStep provides real‑world movement insights for better care, turning everyday movement into a universal health signal. It helps healthcare professionals act sooner, treat smarter, and improve outcomes for millions of patients by delivering actionable analytics and monitoring tools across care settings.
image: https://cdn.prod.website-files.com/684aaf9f5a72de1c4b1ba857/68740a2fab3d0ec2f7c646b6_7.png
layout: provider
modified: '2026-12-17'
name: OneStep
nav: Providers
network: true
overview: OneStep is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Healthcare, Analytics, Movement, and Real-World Data.
random_paper: 24
score:
  band: minimal
  composite: 10.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.51
      facet: regulatory
      mean: 12.1
      score: 8.7
      weight: 0.15
    base: 10.51
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 10.0
  coverage:
    artifact_dirs: 9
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
    developer_ergonomics: 7.0
    discoverability: 57.1
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 10.0
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 8.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: OneStep Domain Security
  slug: onestepa197-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: onestepa197
tags:
- Company
- Healthcare
- Analytics
- Movement
- Real-World Data
website: https://www.onestep.co
---
