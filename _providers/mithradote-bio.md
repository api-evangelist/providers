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
  href: https://artifacts.apis.io/mithradote-bio/llms/mithradote-bio-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/mithradote-bio-llms.txt
- group: other
  href: https://artifacts.apis.io/mithradote-bio/hosts/mithradote-bio-hosts.yml
  title: ''
  type: Hosts
  url: hosts/mithradote-bio-hosts.yml
- group: company
  title: ''
  type: Newsroom
  url: https://mithradote.com/media
- group: other
  title: ''
  type: Leadership
  url: https://mithradote.com/management
- group: auth
  href: https://artifacts.apis.io/mithradote-bio/security/mithradote-bio-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/mithradote-bio-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://mithradote.com/
coverage:
  detail: the company publishes no developer documentation host and no machine-readable contract on its own domain
  evidence:
  - status: 200
    url: https://mithradote.com/
  - status: 200
    url: https://www.nasdaqprivatemarket.com/
  reason: no-developer-program
  state: none
created: '2026-12-16'
description: Mithradote Bio is a biotechnology company developing a novel sublingual pan‑antidote medication (M‑101) to prevent drug‑facilitated sexual assault by rapidly reversing the effects of benzodiazepines and other GABA‑agonist “drink‑spiking” substances. The company focuses on self‑administered solutions, offering rapid‑action, portable treatment for emergency situations, and provides strategic advisory and pipeline information through its public website.
image: https://img1.wsimg.com/isteam/ip/24716764-029f-4334-983e-d060a94ed4bb/blob-1904477.png
layout: provider
modified: '2026-12-16'
name: Mithradote Bio
nav: Providers
network: true
overview: Mithradote Bio is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Biotechnology, Health, Antidote, and Drug Safety.
random_paper: 32
score:
  band: minimal
  composite: 4.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.48
      facet: regulatory
      mean: 12.1
      score: 2.2
      weight: 0.15
    base: 5.89
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 4.41
  coverage:
    artifact_dirs: 7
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
    discoverability: 58.9
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 4.4
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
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
  name: Mithradote Bio Domain Security
  slug: mithradote-bio-domain-security
  summary_line: TLSv1.3 · HSTS
slug: mithradote-bio
tags:
- Company
- Biotechnology
- Health
- Antidote
- Drug Safety
website: https://mithradote.com/
---
