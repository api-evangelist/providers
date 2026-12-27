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
  href: https://artifacts.apis.io/mindrankai/hosts/mindrankai-hosts.yml
  title: ''
  type: Hosts
  url: hosts/mindrankai-hosts.yml
- group: company
  title: ''
  type: Newsroom
  url: https://www.mindrank.ai/en/news/all/all/page/1
- group: auth
  href: https://artifacts.apis.io/mindrankai/security/mindrankai-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/mindrankai-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.mindrank.ai/en
- group: docs
  title: ''
  type: Documentation
  url: https://www.mindrank.ai/en/pipeline
coverage:
  detail: the company publishes developer documentation but serves no machine-readable contract from it
  evidence:
  - status: 200
    url: https://www.mindrank.ai/en
  - status: 403
    url: https://equityzen.com/company/mindrankai
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-12-16'
description: MindRank is an AI‑powered drug discovery company that integrates machine learning, biology and chemistry to design small‑molecule, peptide, antibody and RNA therapeutics. It aims to accelerate the development of better medicines, treat more diseases and improve patient outcomes, leveraging its Intera foundation model and multimodal pipelines. The company reports collaborations, funding rounds and clinical progress across multiple therapeutic areas.
image: https://www.mindrank.ai/logo.png
layout: provider
modified: '2026-12-16'
name: MindRank
nav: Providers
network: true
overview: 'MindRank is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include AI Drug Discovery, Biopharma, Small Molecule, Peptide Therapeutics, and Antibody Therapeutics.


  MindRank''s developer surface includes documentation and 4 more developer resources.'
random_paper: 14
score:
  band: minimal
  composite: 5.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.48
      facet: regulatory
      mean: 12.1
      score: 2.2
      weight: 0.15
    base: 6.86
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 5.38
  coverage:
    artifact_dirs: 6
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
    developer_ergonomics: 9.3
    discoverability: 50.0
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 5.4
  provenance: null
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
  name: MindRank Domain Security
  slug: mindrankai-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: mindrankai
tags:
- AI Drug Discovery
- Biopharma
- Small Molecule
- Peptide Therapeutics
- Antibody Therapeutics
- RNA Therapeutics
- Clinical Research
website: https://www.mindrank.ai/en
---
