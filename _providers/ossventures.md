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
  href: https://artifacts.apis.io/ossventures/llms/ossventures-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/ossventures-llms.txt
- group: other
  href: https://artifacts.apis.io/ossventures/hosts/ossventures-hosts.yml
  title: ''
  type: Hosts
  url: hosts/ossventures-hosts.yml
- group: other
  href: https://artifacts.apis.io/ossventures/vendors/ossventures-vendors.yml
  title: ''
  type: Vendors
  url: vendors/ossventures-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.oss.ventures/terms-and-conditions
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.oss.ventures/privacy-policy
- group: company
  title: ''
  type: Newsroom
  url: https://www.oss.ventures/blog-categories/news
- group: other
  title: ''
  type: Leadership
  url: https://www.oss.ventures/team/renan
- group: company
  title: ''
  type: Blog
  url: https://www.oss.ventures/blog
- group: auth
  href: https://artifacts.apis.io/ossventures/security/ossventures-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/ossventures-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://oss.ventures
coverage:
  checked: '2026-12-18'
  detail: No public API documentation or OpenAPI spec was found on the provider's hosts
  evidence:
  - status: 0
    url: https://api.oss.ventures/openapi.json
  reason: no-developer-program
  state: none
created: '2026-12-18'
description: OSS Ventures is an industrial AI venture studio that co‑builds and scales startups focused on transforming factories and manufacturing. It partners with over 600 operators, has launched more than 22 companies, and its solutions are deployed across thousands of industrial sites worldwide, driving AI‑powered efficiency and innovation in the manufacturing sector.
image: https://www.oss.ventures/images/site/pages/69452df99b350c9f51208ef4_on-___-bg-grey-text-yes.png
layout: provider
modified: '2026-12-18'
name: Ossventures
nav: Providers
network: true
overview: 'Ossventures is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Industrial AI, Venture Studio, Manufacturing, and Artificial Intelligence.


  Ossventures'' developer surface includes engineering blog and 9 more developer resources.'
random_paper: 33
score:
  band: minimal
  composite: 9.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.61
      facet: regulatory
      mean: 15.1
      score: 11.0
      weight: 0.15
    base: 9.75
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 9.14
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
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 9.1
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 11.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Ossventures Domain Security
  slug: ossventures-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
slug: ossventures
tags:
- Company
- Industrial AI
- Venture Studio
- Manufacturing
- Artificial Intelligence
- Startups
website: https://oss.ventures
---
