---
access_model:
  confidence: low
  gated: none
  gated_source:
  - onboarding
  label: Open access
  onboarding: open
  pricing: unknown
  public: true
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
- description: Read‑only API providing free access to Connecticut public‑water quality records at ZIP‑code level, including contaminant measurements and private well data. No authentication required.
  name: CheckYourTap API
  slug: checkyourtap-api
artifact_total: 2
common:
- group: agent
  href: https://artifacts.apis.io/checkyourtap-com/llms/checkyourtap-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/checkyourtap-com-llms.txt
- group: other
  href: https://artifacts.apis.io/checkyourtap-com/hosts/checkyourtap-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/checkyourtap-com-hosts.yml
- group: auth
  href: https://artifacts.apis.io/checkyourtap-com/security/checkyourtap-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/checkyourtap-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.checkyourtap.com/
- group: docs
  title: ''
  type: Documentation
  url: https://www.checkyourtap.com/.well-known/mcp.json
- group: docs
  title: ''
  type: Documentation
  url: https://www.checkyourtap.com/about/
- group: company
  title: ''
  type: Blog
  url: https://www.checkyourtap.com/blog/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.checkyourtap.com/terms/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.checkyourtap.com/privacy/
coverage:
  checked: '2026-11-29'
  detail: The provider offers a read‑only API but only publishes HTML documentation without any OpenAPI, AsyncAPI, GraphQL, or other machine‑readable contract.
  evidence:
  - status: 200
    url: https://www.checkyourtap.com/.well-known/mcp.json
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-29'
description: CheckYourTap provides free, read‑only access to Connecticut public‑water quality records at the ZIP‑code level. Users can view contaminant measurements, compare towns, and see data sourced from the EPA and state testing programs. The service also notes private well data separately. It is offered by Valiant Energy Solutions and requires no authentication.
image: https://www.checkyourtap.com/images/og-image.png
layout: provider
modified: '2026-11-29'
name: CheckYourTap
nav: Providers
network: true
overview: 'CheckYourTap is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Water, Data, Connecticut, and Public.


  CheckYourTap''s developer surface includes documentation, engineering blog, and 7 more developer resources.'
random_paper: 22
score:
  band: emerging
  composite: 11.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.15
      facet: regulatory
      mean: 15.1
      score: 7.4
      weight: 0.15
    base: 13.04
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 11.89
  coverage:
    artifact_dirs: 11
    catalog_earned: 37.0
    catalog_earned_first_party: 0.0
    catalog_gap: 78.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 17.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 11.6
    discoverability: 73.2
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 11.9
  provenance:
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 7.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/checkyourtap-com/checkyourtap-com-2026-12-08T195905.png
security:
- kind: domain-security
  name: CheckYourTap Domain Security
  slug: checkyourtap-com-domain-security
  summary_line: TLSv1.3 · HSTS
slug: checkyourtap-com
tags:
- Company
- Water
- Data
- Connecticut
- Public
website: https://www.checkyourtap.com/
---
