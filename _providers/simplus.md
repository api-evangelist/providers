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
api_count: 1
apis:
- description: Simplus provides Salesforce consulting services and middleware integrations; no public machine‑readable API contract was found.
  name: Simplus API
  slug: simplus-api
artifact_total: 2
common:
- group: agent
  href: https://artifacts.apis.io/simplus/well-known/simplus-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/simplus-well-known.yml
- group: other
  href: https://artifacts.apis.io/simplus/hosts/simplus-hosts.yml
  title: ''
  type: Hosts
  url: hosts/simplus-hosts.yml
- group: other
  href: https://artifacts.apis.io/simplus/vendors/simplus-vendors.yml
  title: ''
  type: Vendors
  url: vendors/simplus-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.simplus.com/terms-conditions/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.simplus.com/privacy-policy/
- group: start
  title: ''
  type: Login
  url: https://myengagement.simplus.com/login
- group: other
  title: ''
  type: Leadership
  url: https://www.simplus.com/leadership/
- group: company
  title: ''
  type: Blog
  url: https://www.simplus.com/blog/
- group: auth
  href: https://artifacts.apis.io/simplus/security/simplus-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/simplus-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.simplus.com
coverage:
  checked: '2026-12-18'
  detail: Simplus offers consulting services and does not expose a public API.
  evidence:
  - status: 200
    url: https://www.simplus.com
  reason: not-a-software-company
  state: none
created: '2026-12-17'
description: Simplus is a Salesforce consulting and services firm that helps enterprises accelerate digital transformation through strategic implementation, integration, and optimization of Salesforce solutions. Their offerings include business transformation services, managed services, change management, and API‑based middleware integrations, targeting industries such as financial services, high‑tech, and telecommunications. Simplus delivers training, documentation, and support to maximize ROI and adoption of cloud technologies for their clients.
image: https://www.simplus.com/wp-content/uploads/2022/09/Simplus-home.png
layout: provider
modified: '2026-12-17'
name: Simplus
nav: Providers
network: true
overview: 'Simplus is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Salesforce, Consulting, Digital Transformation, and Managed Service.


  Simplus'' developer surface includes engineering blog and 9 more developer resources.'
random_paper: 21
score:
  band: emerging
  composite: 12.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.51
      facet: regulatory
      mean: 15.1
      score: 18.5
      weight: 0.15
    base: 11.89
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 12.4
  coverage:
    artifact_dirs: 8
    catalog_earned: 32.0
    catalog_earned_first_party: 0.0
    catalog_gap: 83.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 27.7
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 2.3
    discoverability: 58.9
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 12.4
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 18.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Simplus Domain Security
  slug: simplus-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
slug: simplus
tags:
- Company
- Salesforce
- Consulting
- Digital Transformation
- Managed Service
website: https://www.simplus.com
---
