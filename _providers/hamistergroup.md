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
  href: https://artifacts.apis.io/hamistergroup/llms/hamistergroup-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/hamistergroup-llms.txt
- group: other
  href: https://artifacts.apis.io/hamistergroup/hosts/hamistergroup-hosts.yml
  title: ''
  type: Hosts
  url: hosts/hamistergroup-hosts.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://hamistergroup.com/terms-of-use/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://hamistergroup.com/privacy-policy/
- group: company
  title: ''
  type: Newsroom
  url: https://hamistergroup.com/news/
- group: other
  title: ''
  type: Leadership
  url: https://hamistergroup.com/what-we-do/management/
- group: auth
  href: https://artifacts.apis.io/hamistergroup/security/hamistergroup-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/hamistergroup-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://hamistergroup.com
coverage:
  detail: The company provides investment services without a public developer program or API.
  evidence:
  - status: 200
    url: https://hamistergroup.com
  reason: no-developer-program
  state: none
created: '2026-12-03'
description: Hamister Group, LLC is a sophisticated investment partner focused on real estate and hospitality assets. With nearly 50 years of experience, the company manages senior living, hotel, and multifamily properties across multiple states, delivering stable, innovative opportunities for investors. It emphasizes operational excellence, community involvement, and long‑term value creation for stakeholders.
image: https://hamistergroup.com/wp-content/uploads/2024/10/hamister-site-logo.jpg
layout: provider
modified: '2026-12-03'
name: Hamister Group, LLC
nav: Providers
network: true
overview: Hamister Group, LLC is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Real Estate, Hospitality, Investment, and Senior Living.
random_paper: 18
score:
  band: minimal
  composite: 8.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.83
      facet: regulatory
      mean: 15.1
      score: 9.6
      weight: 0.15
    base: 9.29
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 8.47
  coverage:
    artifact_dirs: 10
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
  previous_composite: 8.5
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
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/hamistergroup/hamistergroup-2026-12-08T213809.png
security:
- kind: domain-security
  name: Hamister Group, LLC Domain Security
  slug: hamistergroup-domain-security
  summary_line: TLSv1.3 · DMARC
slug: hamistergroup
tags:
- Company
- Real Estate
- Hospitality
- Investment
- Senior Living
website: https://hamistergroup.com
---
