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
  href: https://artifacts.apis.io/superflex/llms/superflex-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/superflex-llms.txt
- group: other
  href: https://artifacts.apis.io/superflex/hosts/superflex-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/superflex-hosts.yml
- group: other
  href: https://artifacts.apis.io/superflex/vendors/superflex-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/superflex-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://superflex.com/terms-and-conditions-of-sale/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://superflex.com/privacy-policy/
- group: docs
  title: ''
  type: Documentation
  url: https://superflex.com/guides/
- group: auth
  href: https://artifacts.apis.io/superflex/security/superflex-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/superflex-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://superflex.com
coverage:
  checked: '2026-12-22'
  detail: The Superflex website provides product information but no developer API documentation or machine‑readable contracts.
  evidence:
  - status: 200
    url: https://superflex.com
  reason: no-developer-program
  state: none
created: '2026-12-22'
description: Superflex Ltd. manufactures flexible hose, liquid‑tight conduit, and weather‑proof electrical products from its headquarters in Elizabeth, New Jersey. The company serves distributors and OEMs across industries such as industrial, marine, RV, and pool‑spa markets, offering product lines like Sealproof® weather‑proof solutions, Rollerflex® industrial hoses, and Superflex® pool and spa hoses. It provides technical resources, compliance documentation, and a distributor portal for quoting and ordering.
image: https://superflex.com/wp-content/uploads/2026/09/superflex-share-card-2026.jpg
layout: provider
modified: '2026-12-22'
name: Superflex
nav: Providers
network: true
overview: 'Superflex is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Manufacturing, Flexible Hose, Conduits, Electrical Products, and Industrial.


  Superflex''s developer surface includes documentation and 7 more developer resources.'
random_paper: 30
score:
  band: minimal
  composite: 9.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.99
      facet: regulatory
      mean: 15.1
      score: 8.5
      weight: 0.15
    base: 10.8
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 9.81
  coverage:
    artifact_dirs: 9
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 17.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 9.3
    discoverability: 55.4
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
    score: 8.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Superflex Domain Security
  slug: superflex-domain-security
  summary_line: TLSv1.3
slug: superflex
tags:
- Manufacturing
- Flexible Hose
- Conduits
- Electrical Products
- Industrial
- Marine
website: https://superflex.com
---
