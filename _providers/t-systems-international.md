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
- group: other
  href: https://artifacts.apis.io/t-systems-international/hosts/t-systems-international-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/t-systems-international-hosts.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.t-systems.com/br/pt/terms-and-conditions
- group: auth
  title: ''
  type: Security
  url: https://www.t-systems.com/de/en/security
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.t-systems.com/at/de/datenschutz
- group: company
  title: ''
  type: Newsroom
  url: https://www.t-systems.com/de/en/insights/newsroom
- group: other
  title: ''
  type: Leadership
  url: https://www.t-systems.com/de/de/unternehmen/ueber-t-systems/management/aufsichtsrat
- group: company
  title: ''
  type: Blog
  url: https://www.t-systems.com/at/de/insights/newsroom/blog
- group: auth
  href: https://artifacts.apis.io/t-systems-international/security/t-systems-international-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/t-systems-international-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.t-systems.com/de/en
coverage:
  checked: '2026-12-20'
  detail: No OpenAPI spec found at https://www.t-systems.com/openapi.json (404)
  evidence:
  - status: 404
    url: https://www.t-systems.com/openapi.json
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-12-20'
description: T-Systems International is a German IT services and consulting company, part of the Deutsche Telekom Group, offering digital services, cloud solutions, artificial intelligence, and security for businesses and institutions worldwide. It focuses on secure, sovereign cloud environments, digital transformation, and innovative technology solutions across various industries.
layout: provider
modified: '2026-12-20'
name: T-Systems International
nav: Providers
network: true
overview: 'T-Systems International is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, IT Services, Cloud Computing, Digital Transformation, and Artificial Intelligence.


  T-Systems International''s developer surface includes engineering blog and 8 more developer resources.'
random_paper: 38
score:
  band: minimal
  composite: 9.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.01
      facet: regulatory
      mean: 15.1
      score: 15.2
      weight: 0.15
    base: 9.92
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 9.93
  coverage:
    artifact_dirs: 7
    catalog_earned: 25.0
    catalog_earned_first_party: 0.0
    catalog_gap: 90.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 17.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 2.3
    discoverability: 48.2
    operational_transparency: 9.5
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
    score: 15.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: T-Systems International Domain Security
  slug: t-systems-international-domain-security
  summary_line: TLSv1.2 · HSTS · DNSSEC · DMARC
slug: t-systems-international
tags:
- Company
- IT Services
- Cloud Computing
- Digital Transformation
- Artificial Intelligence
website: https://www.t-systems.com/de/en
---
