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
    markdown_negotiation: true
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
  score: 0.7
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 1
common:
- group: agent
  href: https://artifacts.apis.io/montaihealth/llms/montaihealth-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/montaihealth-llms.txt
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.montai.com/terms-of-use/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.montai.com/privacy-policy/
- group: company
  title: ''
  type: Newsroom
  url: https://www.montai.com/news/
- group: other
  href: https://artifacts.apis.io/montaihealth/hosts/montaihealth-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/montaihealth-hosts.yml
- group: auth
  href: https://artifacts.apis.io/montaihealth/security/montaihealth-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/montaihealth-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.montai.com
coverage:
  checked: '2026-12-19'
  detail: Montaihealth provides drug discovery services and does not expose a public API.
  evidence:
  - status: 404
    url: https://api.montai.com/openapi.json
  reason: not-a-software-company
  state: none
created: '2026-12-16'
description: Montai leverages artificial intelligence and nature’s chemistry to discover breakthrough oral medicines for chronic inflammatory diseases. The company focuses on AI‑powered drug discovery for complex biology, aiming to develop novel oral therapeutics for chronic inflammatory conditions.
image: https://www.montai.com/wp-content/uploads/2026/09/Montai-1.jpg
layout: provider
modified: '2026-12-16'
name: Montai
nav: Providers
network: true
overview: Montai is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Artificial Intelligence, Drug Discovery, Biotechnology, Healthcare, and Therapeutics.
random_paper: 38
score:
  band: minimal
  composite: 8.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.72
      facet: regulatory
      mean: 12.1
      score: 7.3
      weight: 0.15
    base: 9.11
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 8.39
  coverage:
    artifact_dirs: 8
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 6.9
  facets:
    access_clarity: 17.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 57.1
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 1.5
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 7.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: rising
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Montai Domain Security
  slug: montaihealth-domain-security
  summary_line: TLSv1.3 · DMARC
slug: montaihealth
tags:
- Artificial Intelligence
- Drug Discovery
- Biotechnology
- Healthcare
- Therapeutics
website: https://www.montai.com
---
