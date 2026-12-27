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
- description: API documentation is provided via the help site but no machine‑readable contract was found.
  name: GroupSolver API
  slug: groupsolver-api
artifact_total: 3
common:
- group: auth
  title: ''
  type: Compliance
  url: https://groupsolver.com/security/
- group: agent
  href: https://artifacts.apis.io/groupsolver/llms/groupsolver-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/groupsolver-llms.txt
- group: auth
  href: https://artifacts.apis.io/groupsolver/well-known/groupsolver-help-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/groupsolver-help-security.txt
- group: agent
  href: https://artifacts.apis.io/groupsolver/well-known/groupsolver-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/groupsolver-well-known.yml
- group: other
  href: https://artifacts.apis.io/groupsolver/hosts/groupsolver-hosts.yml
  title: ''
  type: Hosts
  url: hosts/groupsolver-hosts.yml
- group: other
  href: https://artifacts.apis.io/groupsolver/vendors/groupsolver-vendors.yml
  title: ''
  type: Vendors
  url: vendors/groupsolver-vendors.yml
- group: operate
  title: ''
  type: Support
  url: https://help.groupsolver.com/en/
- group: auth
  title: ''
  type: Security
  url: https://groupsolver.com/security/
- group: build
  title: ''
  type: SDKs
  url: https://groupsolver.com/features/libraries/
- group: commercial
  title: ''
  type: Pricing
  url: https://groupsolver.com/pricing-plans/
- group: company
  title: ''
  type: Blog
  url: https://groupsolver.com/blog/
- group: start
  title: ''
  type: GettingStarted
  url: https://help.groupsolver.com/en/collections/3622280-getting-started
- group: docs
  title: ''
  type: Documentation
  url: https://help.groupsolver.com/
- group: auth
  href: https://artifacts.apis.io/groupsolver/security/groupsolver-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/groupsolver-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/groupsolver/security/groupsolver-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/groupsolver-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://groupsolver.com/
coverage:
  checked: '2026-12-03'
  detail: No OpenAPI, AsyncAPI, GraphQL, or other contract was discoverable despite accessible documentation.
  evidence:
  - status: 200
    url: https://dashboard.groupsolver.com/openapi.json
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-12-02'
description: GroupSolver provides intelligent survey and AI market research solutions. Their platform, Agatha, turns survey data into decision‑ready insights, offering features like autonomous research analyst, live‑updating presentations, and reusable question libraries. Serving industries such as consumer packaged goods, retail, healthcare, and financial services, GroupSolver helps businesses with brand perception, customer segmentation, product testing, pricing research, and employee experience studies.
image: https://groupsolver.com/images/GroupSolver-Logo-Horizontal-Navy.png
layout: provider
modified: '2026-12-02'
name: GroupSolver
nav: Providers
network: true
overview: 'GroupSolver is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Surveys, Artificial Intelligence, Market Research, and Analytics.


  GroupSolver''s developer surface includes support, pricing, engineering blog, getting-started guide, documentation, and 11 more developer resources.'
random_paper: 24
score:
  band: emerging
  composite: 19.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.53
      facet: regulatory
      mean: 15.1
      score: 11.6
      weight: 0.15
    base: 19.98
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 19.45
  coverage:
    artifact_dirs: 11
    catalog_earned: 32.0
    catalog_earned_first_party: 0.0
    catalog_gap: 83.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 21.3
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 34.9
    discoverability: 75.0
    operational_transparency: 9.5
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 19.5
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 11.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/groupsolver/groupsolver-2026-12-08T213423.png
security:
- kind: domain-security
  name: GroupSolver Domain Security
  slug: groupsolver-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: trust-center
  name: GroupSolver Trust Center
  slug: groupsolver-trust-center
  summary_line: ISO 27001, GDPR
slug: groupsolver
tags:
- Company
- Surveys
- Artificial Intelligence
- Market Research
- Analytics
website: https://groupsolver.com/
---
