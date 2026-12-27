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
  href: https://artifacts.apis.io/cheiron/hosts/cheiron-hosts.yml
  title: ''
  type: Hosts
  url: hosts/cheiron-hosts.yml
- group: auth
  href: https://artifacts.apis.io/cheiron/security/cheiron-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/cheiron-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://cheiron.bio
coverage:
  checked: '2026-12-14'
  detail: No OpenAPI, AsyncAPI, GraphQL, or other machine‑readable contract found on any discovered host.
  evidence:
  - status: 404
    url: https://api.cheiron.bio/openapi.json
  - status: 404
    url: https://www.cheiron.bio/openapi.json
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-12-13'
description: Cheiron is a domain‑tuned AI engine for biomedical and pharmaceutical professionals, delivering fast, verifiable, and context‑aware insights across research, clinical, medical affairs, and regulatory workflows. It helps users accelerate discovery, improve decision‑making, and streamline regulatory compliance with AI‑driven analysis of scientific literature, clinical trial data, and market information.
image: https://d2o7kacj2kn56s.cloudfront.net/og-image.png
layout: provider
modified: '2026-12-13'
name: Cheiron
nav: Providers
network: true
overview: Cheiron is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Artificial Intelligence, Biomedical Intelligence, Pharmaceutical Intelligence, Drug Discovery, and Clinical Research.
random_paper: 24
score:
  band: minimal
  composite: 3.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.33
      facet: regulatory
      mean: 12.1
      score: 3.2
      weight: 0.15
    base: 4.82
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 3.49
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
    discoverability: 48.2
    operational_transparency: 0.0
  previous_composite: 3.5
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 3.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Cheiron Domain Security
  slug: cheiron-domain-security
  summary_line: TLSv1.3 · DMARC
slug: cheiron
tags:
- Artificial Intelligence
- Biomedical Intelligence
- Pharmaceutical Intelligence
- Drug Discovery
- Clinical Research
- Regulatory Intelligence
- Medical Affairs
website: https://cheiron.bio
---
