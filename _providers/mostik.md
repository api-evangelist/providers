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
- group: other
  href: https://artifacts.apis.io/mostik/hosts/mostik-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/mostik-hosts.yml
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://mostik.ai/privacy
- group: auth
  href: https://artifacts.apis.io/mostik/security/mostik-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/mostik-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://mostik.ai/
coverage:
  checked: '2026-12-22'
  detail: Home page provides only marketing content and no machine‑readable API specification.
  evidence:
  - status: 404
    url: https://mostik.ai/openapi.json
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-12-22'
description: Mostik builds a communication protocol that lets AI models run inference together by exchanging internal representations in latent space. The platform connects multiple models behind the text layer, enabling a single input to produce a combined output that leverages each model’s strengths. Founded by a team of 15 researchers, engineers, and mathematicians with backgrounds from Google X, NVIDIA, Perplexity, and FAR.AI, Mostik aims to reduce costs and improve performance by avoiding the need for larger single models. It offers a latent communication layer for AI model collaboration, targeting developers and enterprises seeking multi‑model solutions.
image: https://framerusercontent.com/assets/exjscbTgyQjZrdu8MtIciBbPVs.png
layout: provider
modified: '2026-12-22'
name: Mostik
nav: Providers
network: true
overview: Mostik is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Artificial Intelligence, Machine Learning, Latent-Communication, and Multi-Model.
random_paper: 23
score:
  band: minimal
  composite: 5.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.44
      facet: regulatory
      mean: 15.1
      score: 5.5
      weight: 0.15
    base: 6.52
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 5.08
  coverage:
    artifact_dirs: 7
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 8.5
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 48.2
    operational_transparency: 0.0
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 5.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Mostik Domain Security
  slug: mostik-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: mostik
tags:
- Company
- Artificial Intelligence
- Machine Learning
- Latent-Communication
- Multi-Model
website: https://mostik.ai/
---
