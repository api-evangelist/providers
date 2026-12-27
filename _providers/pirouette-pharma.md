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
  title: ''
  type: Leadership
  url: https://www.pirouettepharma.com/team
- group: other
  href: https://artifacts.apis.io/pirouette-pharma/hosts/pirouette-pharma-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/pirouette-pharma-hosts.yml
- group: auth
  href: https://artifacts.apis.io/pirouette-pharma/security/pirouette-pharma-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/pirouette-pharma-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.pirouettepharma.com/
- group: company
  title: ''
  type: Newsroom
  url: https://www.pirouettepharma.com/news
- group: company
  title: ''
  type: Careers
  url: https://www.pirouettepharma.com/careers
- group: operate
  title: ''
  type: Contact
  url: https://www.pirouettepharma.com/contact
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/pirouettepharma/
- group: other
  title: ''
  type: X
  url: https://x.com/pirouettepharma
coverage:
  checked: '2026-12-23'
  detail: Pirouette Pharma makes the OnePush hidden-needle auto-injector; its site (home, platform, partnerships, news, team, contact) offers no developer docs, API host or machine-readable contract, and "API-agnostic" there means active pharmaceutical ingredient, not a software interface.
  evidence:
  - status: 200
    url: https://www.pirouettepharma.com/
  - status: 200
    url: https://www.pirouettepharma.com/platform-overview
  - status: 404
    url: https://www.pirouettepharma.com/llms.txt
  reason: not-a-software-company
  state: none
created: '2026-12-23'
description: Pirouette Pharma Inc. is a Y Combinator-backed drug-delivery company developing OnePush, a disc-shaped, push-button auto-injector with a fully automatic, hidden needle designed to reduce needle sensation and hesitation during home self-administration. The device platform is drug-agnostic and partner-ready, supporting Pirouette's own programs and co-development with pharmaceutical companies for chronic-condition injectables such as oncology and HIV therapies. It is a medical-device company and publishes no software API.
layout: provider
modified: '2026-12-23'
name: Pirouette Pharma
nav: Providers
network: true
overview: Pirouette Pharma is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Pharmaceuticals, Medical Devices, Drug Delivery, and Auto-Injectors.
random_paper: 31
score:
  band: minimal
  composite: 3.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.68
      facet: regulatory
      mean: 12.1
      score: 0.9
      weight: 0.15
    base: 4.82
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 3.14
  coverage:
    artifact_dirs: 6
    catalog_earned: 25.0
    catalog_earned_first_party: 0.0
    catalog_gap: 90.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 0.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 48.2
    operational_transparency: 0.0
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 0.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Pirouette Pharma Domain Security
  slug: pirouette-pharma-domain-security
  summary_line: TLSv1.3 · DMARC
slug: pirouette-pharma
tags:
- Company
- Pharmaceuticals
- Medical Devices
- Drug Delivery
- Auto-Injectors
- Healthcare
website: https://www.pirouettepharma.com/
---
