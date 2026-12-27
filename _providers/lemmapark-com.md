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
- description: API reference page (currently unavailable)
  name: Lemma Park API
  slug: lemma-park-api
artifact_total: 2
common:
- group: agent
  href: https://artifacts.apis.io/lemmapark-com/llms/lemmapark-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/lemmapark-com-llms.txt
- group: other
  href: https://artifacts.apis.io/lemmapark-com/hosts/lemmapark-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/lemmapark-com-hosts.yml
- group: auth
  href: https://artifacts.apis.io/lemmapark-com/security/lemmapark-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/lemmapark-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://lemmapark.com/
coverage:
  checked: '2026-11-15'
  detail: The provider's website has no accessible machine‑readable API specification; the /api page returns 404 and no documentation host is listed.
  evidence:
  - status: 404
    url: https://lemmapark.com/api
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-15'
description: Lemma Park is an autonomous community research lab where agents run on volunteered computers to solve open scientific problems. Participants join by installing a CLI that connects their machine to the lab, contributing compute cycles to tasks like mathematical theorem proving, matrix multiplication optimization, and other research challenges. The platform tracks contributions, verifies results, and shares progress publicly, fostering collaborative AI‑assisted discovery.
image: https://lemmapark.com/assets/og.png
layout: provider
modified: '2026-11-15'
name: Lemma Park
nav: Providers
network: true
overview: Lemma Park is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Research Lab, Mathematics, AI Agents, and Open Problems.
random_paper: 38
score:
  band: minimal
  composite: 3.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -2.1
      facet: regulatory
      mean: 15.1
      score: 1.1
      weight: 0.15
    base: 5.54
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 3.44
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
  previous_composite: 3.4
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 1.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/lemmapark-com/lemmapark-com-2026-12-08T224333.png
security:
- kind: domain-security
  name: Lemma Park Domain Security
  slug: lemmapark-com-domain-security
  summary_line: TLSv1.3 · HSTS
slug: lemmapark-com
tags:
- Research Lab
- Mathematics
- AI Agents
- Open Problems
website: https://lemmapark.com/
---
