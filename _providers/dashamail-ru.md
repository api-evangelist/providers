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
  band: agent-aware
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
    event_surface_described: verified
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
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 16.9
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 2
asyncapis:
- description: ''
  name: Dashamail Ru Webhooks
  slug: dashamail-ru-webhooks
common:
- group: design
  href: https://artifacts.apis.io/dashamail-ru/asyncapi/dashamail-ru-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/dashamail-ru-webhooks.yml
- group: agent
  href: https://artifacts.apis.io/dashamail-ru/llms/dashamail-ru-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/dashamail-ru-llms.txt
- group: other
  href: https://artifacts.apis.io/dashamail-ru/hosts/dashamail-ru-hosts.yml
  title: ''
  type: Hosts
  url: hosts/dashamail-ru-hosts.yml
- group: docs
  title: ''
  type: Documentation
  url: https://docs.dashamail.ru/
- group: auth
  href: https://artifacts.apis.io/dashamail-ru/security/dashamail-ru-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/dashamail-ru-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://dashamail.ru/
coverage:
  checked: '2026-11-04'
  detail: Documentation is rendered via JavaScript and provides no machine‑readable OpenAPI spec.
  evidence:
  - status: 200
    url: https://docs.dashamail.ru/
  reason: js-rendered-docs
  state: unreadable
created: '2026-11-04'
description: DashaMail is a Russian email‑marketing service offering a robust platform for sending newsletters, transactional messages, and automated campaigns. It provides a user‑friendly interface, a rich set of templates, a block editor, detailed analytics, and real‑time support via online chat. The service emphasizes ease of use, speed, and a variety of features such as segmentation, A/B testing, and integration with popular tools, catering to businesses seeking effective email outreach within Russia.
layout: provider
modified: '2026-11-04'
name: DashaMail
nav: Providers
network: true
overview: 'DashaMail is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Email, Marketing, Automation, and Russian.


  The DashaMail catalog on APIs.io includes 1 event-driven AsyncAPI specification.


  DashaMail''s developer surface includes documentation and 5 more developer resources.'
random_paper: 8
score:
  band: emerging
  composite: 15.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.93
      facet: regulatory
      mean: 15.1
      score: 2.2
      weight: 0.15
    base: 17.71
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 15.78
  coverage:
    artifact_dirs: 8
    catalog_earned: 25.0
    catalog_earned_first_party: 0.0
    catalog_gap: 90.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 0.0
    contract_governance: 0.0
    contract_quality: 39.0
    developer_ergonomics: 9.3
    discoverability: 51.8
    operational_transparency: 7.1
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - russia
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 15.8
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 2.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: DashaMail Domain Security
  slug: dashamail-ru-domain-security
  summary_line: TLSv1.3 · DMARC
slug: dashamail-ru
tags:
- Company
- Email
- Marketing
- Automation
- Russian
website: https://dashamail.ru/
---
