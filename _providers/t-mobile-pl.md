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
    agent_skills: documented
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
  score: 1.3
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 1
common:
- group: agent
  href: https://artifacts.apis.io/t-mobile-pl/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: agent
  href: https://artifacts.apis.io/t-mobile-pl/llms/t-mobile-pl-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/t-mobile-pl-llms.txt
- group: other
  href: https://artifacts.apis.io/t-mobile-pl/hosts/t-mobile-pl-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/t-mobile-pl-hosts.yml
- group: company
  title: ''
  type: Blog
  url: https://www.t-mobile.pl/blog
- group: auth
  href: https://artifacts.apis.io/t-mobile-pl/security/t-mobile-pl-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/t-mobile-pl-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.t-mobile.pl
coverage:
  checked: '2026-12-20'
  detail: No OpenAPI or other machine-readable contract discovered despite probing API host.
  evidence:
  - status: 0
    url: https://api.t-mobile.pl/openapi.json
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-12-20'
description: T-Mobile PL is the Polish branch of T-Mobile, offering mobile telecommunications, broadband internet, and device sales to consumers and businesses in Poland. The company provides a range of plans, smartphones, tablets, and accessories, along with digital services such as mobile banking and cloud solutions.
layout: provider
modified: '2026-12-20'
name: T-Mobile PL
nav: Providers
network: true
overview: 'T-Mobile PL is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Telecommunications, Mobile, Broadband, and Poland.


  T-Mobile PL''s developer surface includes engineering blog and 5 more developer resources.'
random_paper: 18
score:
  band: minimal
  composite: 4.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -2.63
      facet: regulatory
      mean: 20.4
      score: 2.9
      weight: 0.15
    base: 6.9
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 4.27
  coverage:
    artifact_dirs: 9
    catalog_earned: 25.0
    catalog_earned_first_party: 0.0
    catalog_gap: 90.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 0.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 8.6
    discoverability: 51.8
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  provenance:
    mcp: derived
    skills: unknown
  regulatory:
    applies: true
    matched_via: tags
    regime: Telecommunications
    regime_id: telecommunications
    score: 2.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: T-Mobile PL Domain Security
  slug: t-mobile-pl-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: t-mobile-pl
tags:
- Company
- Telecommunications
- Mobile
- Broadband
- Poland
- Consumer
website: https://www.t-mobile.pl
---
