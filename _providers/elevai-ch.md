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
    agentic_commerce: self
    auth_clarity: served
    cli: na
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: false
    event_surface_described: documented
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
    well_known_catalog: false
  schema_version: '0.2'
  score: 22.8
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 1
common:
- group: agent
  href: https://artifacts.apis.io/elevai-ch/llms/elevai-ch-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/elevai-ch-llms.txt
- group: agent
  href: https://artifacts.apis.io/elevai-ch/well-known/elevai-ch-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/elevai-ch-well-known.yml
- group: other
  href: https://artifacts.apis.io/elevai-ch/hosts/elevai-ch-hosts.yml
  title: ''
  type: Hosts
  url: hosts/elevai-ch-hosts.yml
- group: design
  title: ''
  type: Webhooks
  url: https://elevai.ch/demos/webhook/
- group: auth
  href: https://artifacts.apis.io/elevai-ch/security/elevai-ch-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/elevai-ch-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://elevai.ch/
coverage:
  checked: '2026-11-06'
  detail: No OpenAPI, AsyncAPI, GraphQL, gRPC, or WSDL files were found on the provider's domain.
  evidence:
  - status: 200
    url: https://elevai.ch/
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-06'
description: elevai ist ein Schweizer AI Lab. Wir zeigen, dass Ideen mit KI schnell Realität werden — mit Vibe Coding, ohne Programmierkenntnisse, mit mehr Zeit für das, was zählt. Das Labor entwickelt KI‑gestützte Tools und Prototypen, unterstützt Unternehmen beim schnellen Prototyping und bietet Workshops, um KI‑Ideen in marktreife Produkte zu verwandeln.
image: https://elevai.ch/og-de.png
layout: provider
modified: '2026-11-06'
name: elevai
nav: Providers
network: true
overview: elevai is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Artificial Intelligence, Lab, Switzerland, Machine Learning, and Innovation.
random_paper: 38
score:
  band: minimal
  composite: 5.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.87
      facet: regulatory
      mean: 15.1
      score: 9.3
      weight: 0.15
    base: 6.46
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 5.59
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
    operational_transparency: 7.1
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - switzerland
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - dach
    - europe
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 5.6
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 9.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: elevai Domain Security
  slug: elevai-ch-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
slug: elevai-ch
tags:
- Artificial Intelligence
- Lab
- Switzerland
- Machine Learning
- Innovation
website: https://elevai.ch/
---
