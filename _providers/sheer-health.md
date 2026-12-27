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
- description: Public API (no machine-readable spec discovered)
  name: Sheer Health API
  slug: sheer-health-api
artifact_total: 2
common:
- group: other
  href: https://artifacts.apis.io/sheer-health/hosts/sheer-health-hosts.yml
  title: ''
  type: Hosts
  url: hosts/sheer-health-hosts.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.sheerhealth.com/terms
- group: operate
  title: ''
  type: StatusPage
  url: https://status.sheerhealth.com/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.sheerhealth.com/privacy-policy
- group: company
  title: ''
  type: Newsroom
  url: https://www.sheerhealth.com/press
- group: company
  title: ''
  type: Blog
  url: https://www.sheerhealth.com/blog
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/sheerhealth
- group: auth
  href: https://artifacts.apis.io/sheer-health/security/sheer-health-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/sheer-health-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.sheerhealth.com
coverage:
  detail: Public documentation pages exist but no machine‑readable OpenAPI/GraphQL/AsyncAPI spec was found.
  evidence:
  - status: 0
    url: https://api.sheerhealth.com/openapi.json
  - status: 0
    url: https://api.sheerhealth.com/swagger.json
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-30'
description: Sheer Health simplifies health insurance for consumers, helping them understand coverage, avoid billing surprises, and resolve claims quickly without long phone calls. The platform offers tools to compare plans, verify benefits, and manage out‑of‑pocket costs, aiming to save time and money on healthcare expenses.
image: https://www.sheerhealth.com/og-image.png
layout: provider
modified: '2026-11-30'
name: Sheer Health
nav: Providers
network: true
overview: 'Sheer Health is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company.


  Sheer Health''s developer surface includes engineering blog and 8 more developer resources.'
random_paper: 10
score:
  band: minimal
  composite: 10.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.66
      facet: regulatory
      mean: 15.1
      score: 10.7
      weight: 0.15
    base: 11.33
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 10.67
  coverage:
    artifact_dirs: 11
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
    discoverability: 50.0
    operational_transparency: 19.0
  previous_composite: 10.7
  provenance:
    mcp: unknown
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
security:
- kind: domain-security
  name: Sheer Health Domain Security
  slug: sheer-health-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
slug: sheer-health
tags:
- Company
website: https://www.sheerhealth.com
---
