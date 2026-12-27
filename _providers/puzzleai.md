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
    auth_clarity: served
    cli: na
    consent_identity: signal
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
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
    protected_resource_metadata: verified
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 22.2
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 1
common:
- group: agent
  href: https://artifacts.apis.io/puzzleai/llms/puzzleai-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/puzzleai-llms.txt
- group: agent
  href: https://artifacts.apis.io/puzzleai/well-known/puzzleai-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/puzzleai-well-known.yml
- group: company
  title: ''
  type: Newsroom
  url: https://www.puzzle-ai.com/en/newsroom
- group: docs
  title: ''
  type: Documentation
  url: https://dev.puzzle-ai.com/
- group: other
  href: https://artifacts.apis.io/puzzleai/hosts/puzzleai-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/puzzleai-hosts.yml
- group: other
  href: https://artifacts.apis.io/puzzleai/vendors/puzzleai-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/puzzleai-vendors.yml
- group: auth
  href: https://artifacts.apis.io/puzzleai/security/puzzleai-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/puzzleai-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://puzzle-ai.com
created: '2026-12-20'
description: Puzzle AI offers an AI‑powered clinical documentation assistant that converts spoken clinician input into complete medical records, including SOAP notes and discharge summaries. The solution runs on standard PCs, smartphones and tablets without expensive GPUs and integrates with EMR systems to automatically fill forms. It is marketed to hospitals, university medical centers, general clinics and dental practices for use in consultations, rounds, emergency and nursing environments.
image: https://static.wixstatic.com/media/c85f56_e35544abe97d47838ec30ae70fc4b9ef%7Emv2.png/v1/fit/w_2500,h_1330,al_c/c85f56_e35544abe97d47838ec30ae70fc4b9ef%7Emv2.png
layout: provider
modified: '2026-12-20'
name: Puzzleai
nav: Providers
network: true
overview: 'Puzzleai is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include AI Medical Voice Recognition, Clinical Documentation, Speech Recognition, and Medical AI.


  Puzzleai''s developer surface includes documentation and 7 more developer resources.'
random_paper: 4
score:
  band: minimal
  composite: 7.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.6
      facet: regulatory
      mean: 12.1
      score: 8.1
      weight: 0.15
    base: 7.75
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 7.15
  coverage:
    artifact_dirs: 8
    catalog_earned: 22.0
    catalog_earned_first_party: 0.0
    catalog_gap: 93.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 0.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 9.3
    discoverability: 58.9
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 8.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Puzzleai Domain Security
  slug: puzzleai-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: puzzleai
tags:
- AI Medical Voice Recognition
- Clinical Documentation
- Speech Recognition
- Medical AI
website: https://puzzle-ai.com
---
