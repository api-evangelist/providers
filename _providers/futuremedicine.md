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
  href: https://artifacts.apis.io/futuremedicine/llms/futuremedicine-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/futuremedicine-llms.txt
- group: other
  href: https://artifacts.apis.io/futuremedicine/hosts/futuremedicine-hosts.yml
  title: ''
  type: Hosts
  url: hosts/futuremedicine-hosts.yml
- group: other
  href: https://artifacts.apis.io/futuremedicine/vendors/futuremedicine-vendors.yml
  title: ''
  type: Vendors
  url: vendors/futuremedicine-vendors.yml
- group: auth
  href: https://artifacts.apis.io/futuremedicine/security/futuremedicine-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/futuremedicine-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://futuremedicine.com
coverage:
  checked: '2026-12-02'
  detail: Futuremedicine offers advisory services and has no public API surface.
  evidence:
  - status: 200
    url: https://www.futuremedicine.com
  reason: not-a-software-company
  state: none
created: '2026-12-02'
description: Future Medicine provides strategic communications and narrative advisory services for the healthcare and life sciences sectors. They specialize in influencing key decision‑makers through curated conversations, bespoke studios, and high‑signal invitation‑only events, helping pharma, biotech, medtech and health policy organizations shape market narratives and build influence among the few who decide. Their services include studio‑grade thought‑leadership series, private convenings, and tailored advisory to amplify client voices in critical industry dialogues.
image: https://pub-bb2e103a32db4e198524a2e9ed8f35b4.r2.dev/lovp_74e3x391qv8a9ras518xa5k2jz/19746f0e8999bae1510dd11968ebb082_1792492394040.png
layout: provider
modified: '2026-12-02'
name: Futuremedicine
nav: Providers
network: true
overview: Futuremedicine is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Healthcare, Communications, Advisory, and Life Sciences.
random_paper: 17
score:
  band: minimal
  composite: 4.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.54
      facet: regulatory
      mean: 12.1
      score: 1.8
      weight: 0.15
    base: 5.54
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 4.0
  coverage:
    artifact_dirs: 8
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 0.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 55.4
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 4.0
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 1.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/futuremedicine/futuremedicine-2026-12-08T211142.png
security:
- kind: domain-security
  name: Futuremedicine Domain Security
  slug: futuremedicine-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: futuremedicine
tags:
- Company
- Healthcare
- Communications
- Advisory
- Life Sciences
website: https://futuremedicine.com
---
