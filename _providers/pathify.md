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
  href: https://artifacts.apis.io/pathify/llms/pathify-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/pathify-llms.txt
- group: other
  href: https://artifacts.apis.io/pathify/hosts/pathify-hosts.yml
  title: ''
  type: Hosts
  url: hosts/pathify-hosts.yml
- group: other
  href: https://artifacts.apis.io/pathify/vendors/pathify-vendors.yml
  title: ''
  type: Vendors
  url: vendors/pathify-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://pathify.com/terms-conditions/
- group: operate
  title: ''
  type: StatusPage
  url: https://status.pathify.com/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://pathify.com/privacy-policy/
- group: company
  title: ''
  type: Newsroom
  url: https://pathify.com/news/
- group: other
  title: ''
  type: Leadership
  url: https://pathify.com/leadership/
- group: company
  title: ''
  type: Blog
  url: https://pathify.com/resources/blog/
- group: auth
  href: https://artifacts.apis.io/pathify/security/pathify-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/pathify-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://pathify.com/
coverage:
  checked: '2026-12-18'
  detail: No public API contract or developer documentation was found on api.pathify.com or related hosts.
  evidence:
  - status: 0
    url: https://api.pathify.com/openapi.json
  reason: tenant-only
  state: none
created: '2026-12-18'
description: Pathify provides a Campus Experience Platform (CXP) for higher education institutions, unifying student, staff, parent, and alumni interactions into a single AI‑driven hub. The platform integrates campus systems, offers no‑code middleware, and delivers personalized experiences through an AI agent, community spaces, and modular tools, aiming to replace fragmented portals and improve engagement across the campus lifecycle.
image: https://pathify.com/favicon.ico
layout: provider
modified: '2026-12-18'
name: Pathify
nav: Providers
network: true
overview: 'Pathify is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Education, Campus, Artificial Intelligence, Integration, and No-Code.


  Pathify''s developer surface includes engineering blog and 10 more developer resources.'
random_paper: 37
score:
  band: minimal
  composite: 10.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.41
      facet: regulatory
      mean: 18.4
      score: 9.0
      weight: 0.15
    base: 11.61
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 10.2
  coverage:
    artifact_dirs: 8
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
    developer_ergonomics: 2.3
    discoverability: 58.9
    operational_transparency: 14.3
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 10.2
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: tags
    regime: Education & Research
    regime_id: education
    score: 9.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Pathify Domain Security
  slug: pathify-domain-security
  summary_line: TLSv1.3 · DMARC
slug: pathify
tags:
- Education
- Campus
- Artificial Intelligence
- Integration
- No-Code
- Higher ED
website: https://pathify.com/
---
