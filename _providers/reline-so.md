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
    consent_identity: false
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
  score: 21.1
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Public API not documented; no machine‑readable specification found on provider sites.
  name: Reline API
  slug: reline-api
artifact_total: 4
common:
- group: auth
  title: ''
  type: Compliance
  url: https://www.reline.so/security
- group: auth
  href: https://artifacts.apis.io/reline-so/security/reline-so-vulnerability-disclosure.yml
  title: ''
  type: Security
  url: security/reline-so-vulnerability-disclosure.yml
- group: agent
  href: https://artifacts.apis.io/reline-so/llms/reline-so-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/reline-so-llms.txt
- group: agent
  href: https://artifacts.apis.io/reline-so/well-known/reline-so-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/reline-so-well-known.yml
- group: other
  href: https://artifacts.apis.io/reline-so/hosts/reline-so-hosts.yml
  title: ''
  type: Hosts
  url: hosts/reline-so-hosts.yml
- group: other
  href: https://artifacts.apis.io/reline-so/vendors/reline-so-vendors.yml
  title: ''
  type: Vendors
  url: vendors/reline-so-vendors.yml
- group: auth
  href: https://artifacts.apis.io/reline-so/security/reline-so-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/reline-so-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/reline-so/security/reline-so-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/reline-so-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/reline-so/security/reline-so-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/reline-so-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://reline.so/
coverage:
  checked: '2026-11-23'
  detail: No OpenAPI, AsyncAPI, GraphQL, or other machine‑readable contract found on any discovered host.
  evidence:
  - status: 404
    url: https://api.reline.so/openapi.json
  - status: 404
    url: https://api.reline.so/openapi.yaml
  - status: 404
    url: https://api.reline.so/swagger.json
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-22'
description: Reline (reline.so) is an AI-powered meeting notepad available on macOS, Windows, web, and Linux (beta). It records microphone and call audio, provides real‑time transcription, and lets users edit, search, and replay transcript lines. The platform emphasizes privacy—no bots join calls—and offers integrations for note‑taking workflows, making meetings more accessible and searchable.
image: https://www.reline.so/og-image.png
layout: provider
modified: '2026-11-22'
name: Reline
nav: Providers
network: true
overview: Reline is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Artificial Intelligence, Productivity, Meeting Notes, Note Taking, and Privacy.
random_paper: 30
score:
  band: minimal
  composite: 9.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.38
      facet: regulatory
      mean: 15.1
      score: 17.6
      weight: 0.15
    base: 8.95
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 9.32
  coverage:
    artifact_dirs: 7
    catalog_earned: 32.0
    catalog_earned_first_party: 0.0
    catalog_gap: 83.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 6.4
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 64.3
    operational_transparency: 9.5
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 9.3
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 17.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Reline Domain Security
  slug: reline-so-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Reline Vulnerability Disclosure
  slug: reline-so-vulnerability-disclosure
  summary_line: no policy recorded
- kind: trust-center
  name: Reline Trust Center
  slug: reline-so-trust-center
  summary_line: GDPR
slug: reline-so
tags:
- Artificial Intelligence
- Productivity
- Meeting Notes
- Note Taking
- Privacy
website: https://reline.so/
---
