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
  score: 8.0
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 2
common:
- group: auth
  title: ''
  type: Security
  url: https://clarity.com/vdp
- group: agent
  href: https://artifacts.apis.io/neurosync/well-known/neurosync-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/neurosync-well-known.yml
- group: other
  href: https://artifacts.apis.io/neurosync/hosts/neurosync-hosts.yml
  title: ''
  type: Hosts
  url: hosts/neurosync-hosts.yml
- group: other
  href: https://artifacts.apis.io/neurosync/vendors/neurosync-vendors.yml
  title: ''
  type: Vendors
  url: vendors/neurosync-vendors.yml
- group: operate
  title: ''
  type: Support
  url: https://support.neurosync.health
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.neurosync.health/privacy-policy/
- group: company
  title: ''
  type: Blog
  url: https://www.neurosync.health/blog/
- group: auth
  href: https://artifacts.apis.io/neurosync/security/neurosync-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/neurosync-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/neurosync/security/neurosync-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/neurosync-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.neurosync.health/
coverage:
  checked: '2026-12-17'
  detail: No OpenAPI, AsyncAPI, GraphQL, or other machine‑readable contract found at any probed host.
  evidence:
  - status: 0
    url: https://api.neurosync.health/openapi.json
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-12-16'
description: NeuroSync Inc. provides digital health solutions that assess brain health and optimize performance using AI‑driven analytics and XR‑based platforms. Their FDA‑cleared EYE‑SYNC technology offers fast, accurate, and reliable diagnostics for neuro health conditions, serving healthcare, biopharma, sports, and military sectors. The company emphasizes objective data, rapid assessments, and customizable reports to support clinicians, researchers, and high‑performance specialists.
layout: provider
modified: '2026-12-16'
name: NeuroSync Inc.
nav: Providers
network: true
overview: 'NeuroSync Inc. is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Digital Health, Neurotechnology, Artificial Intelligence, Extended Reality, and Healthcare.


  NeuroSync Inc.''s developer surface includes support, engineering blog, and 8 more developer resources.'
random_paper: 38
score:
  band: minimal
  composite: 9.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.99
      facet: regulatory
      mean: 12.1
      score: 18.7
      weight: 0.15
    base: 8.8
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 9.79
  coverage:
    artifact_dirs: 7
    catalog_earned: 25.0
    catalog_earned_first_party: 0.0
    catalog_gap: 90.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 8.5
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 7.0
    discoverability: 44.6
    operational_transparency: 9.5
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 9.8
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 18.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: NeuroSync Inc. Domain Security
  slug: neurosync-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
- kind: vulnerability-disclosure
  name: NeuroSync Inc. Vulnerability Disclosure
  slug: neurosync-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: neurosync
tags:
- Digital Health
- Neurotechnology
- Artificial Intelligence
- Extended Reality
- Healthcare
website: https://www.neurosync.health/
---
