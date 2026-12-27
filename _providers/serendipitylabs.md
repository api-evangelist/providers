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
- description: Developer portal for Serendipity Labs offering workspace management APIs.
  name: Serendipity Labs API
  slug: serendipity-labs-api
artifact_total: 2
common:
- group: other
  href: https://artifacts.apis.io/serendipitylabs/hosts/serendipitylabs-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/serendipitylabs-hosts.yml
- group: other
  href: https://artifacts.apis.io/serendipitylabs/vendors/serendipitylabs-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/serendipitylabs-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://serendipitylabs.com/terms-of-use/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://serendipitylabs.com/privacy-policy/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://portal.serendipitylabs.com/
- group: company
  title: ''
  type: Blog
  url: https://serendipitylabs.com/blog/?ref=footer_link
- group: auth
  href: https://artifacts.apis.io/serendipitylabs/security/serendipitylabs-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/serendipitylabs-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://serendipitylabs.com
coverage:
  checked: '2026-12-21'
  detail: Portal provides a developer site but no OpenAPI or other machine‑readable contract was found.
  evidence:
  - status: 404
    url: https://portal.serendipitylabs.com/openapi.json
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-12-21'
description: Serendipity Labs provides private offices, coworking spaces, and flexible workplace solutions across the United States and United Kingdom. Founded in 2011, the company offers secure, compliant environments with amenities such as meeting rooms, virtual offices, and enterprise‑grade technology infrastructure. Their locations serve a range of businesses from startups to large enterprises, emphasizing member satisfaction, professional design, and scalable workspace options.
image: https://serendipitylabs.com/wp-content/uploads/Coworking-McKinney-Texas-6.webp
layout: provider
modified: '2026-12-21'
name: Serendipitylabs
nav: Providers
network: true
overview: 'Serendipitylabs is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Workspace, Co-Working, Real Estate, and Flexible Office.


  Serendipitylabs'' developer surface includes engineering blog and 7 more developer resources.'
random_paper: 18
score:
  band: minimal
  composite: 10.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.83
      facet: regulatory
      mean: 15.1
      score: 9.6
      weight: 0.15
    base: 11.43
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 10.61
  coverage:
    artifact_dirs: 7
    catalog_earned: 32.0
    catalog_earned_first_party: 0.0
    catalog_gap: 83.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 17.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 11.6
    discoverability: 57.1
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
    score: 9.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Serendipitylabs Domain Security
  slug: serendipitylabs-domain-security
  summary_line: TLSv1.3 · DMARC
slug: serendipitylabs
tags:
- Company
- Workspace
- Co-Working
- Real Estate
- Flexible Office
website: https://serendipitylabs.com
---
