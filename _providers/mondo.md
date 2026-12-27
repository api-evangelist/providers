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
  href: https://artifacts.apis.io/mondo/llms/mondo-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/mondo-llms.txt
- group: other
  href: https://artifacts.apis.io/mondo/hosts/mondo-hosts.yml
  title: ''
  type: Hosts
  url: hosts/mondo-hosts.yml
- group: other
  href: https://artifacts.apis.io/mondo/vendors/mondo-vendors.yml
  title: ''
  type: Vendors
  url: vendors/mondo-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://mondo.com/terms-conditions/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://mondo.com/privacy-policy/
- group: company
  title: ''
  type: Newsroom
  url: https://mondo.com/category/news/
- group: other
  title: ''
  type: Leadership
  url: https://mondo.com/who-we-are-2/leadership/
- group: auth
  href: https://artifacts.apis.io/mondo/security/mondo-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/mondo-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://mondo.com
coverage:
  checked: '2026-12-16'
  detail: No OpenAPI, AsyncAPI, GraphQL, or other machine-readable contract found at the API host.
  evidence:
  - status: 0
    url: https://api.mondo.com/openapi.json
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-12-16'
description: Mondo is a talent solutions and staffing company that connects businesses with top professionals across a wide range of industries, including AI, executive search, digital marketing, creative, IT, and international staffing. Their platform offers AI‑driven hiring tools, career resources, and a comprehensive job marketplace, aiming to streamline recruitment and empower both employers and job seekers.
image: https://mondo.com/wp-content/uploads/2025/04/mondo-staffing-agency-featured-imaged.jpg
layout: provider
modified: '2026-12-16'
name: Mondo
nav: Providers
network: true
overview: Mondo is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Staffing, Recruiting, Talent Solutions, AI Hiring, and Workforce.
random_paper: 21
score:
  band: minimal
  composite: 8.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.74
      facet: regulatory
      mean: 15.1
      score: 10.2
      weight: 0.15
    base: 9.29
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 8.56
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
    developer_ergonomics: 0.0
    discoverability: 58.9
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 8.6
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 10.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Mondo Domain Security
  slug: mondo-domain-security
  summary_line: TLSv1.3 · DMARC
slug: mondo
tags:
- Staffing
- Recruiting
- Talent Solutions
- AI Hiring
- Workforce
website: https://mondo.com
---
