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
  href: https://artifacts.apis.io/kumbuka-ai/hosts/kumbuka-ai-hosts.yml
  title: ''
  type: Hosts
  url: hosts/kumbuka-ai-hosts.yml
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/kumbuka-ai
- group: docs
  title: ''
  type: APIReference
  url: https://docs.kumbuka.ai/reference/mcp-tools/
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.kumbuka.ai/get-started/quickstart/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.kumbuka.ai/
- group: auth
  href: https://artifacts.apis.io/kumbuka-ai/security/kumbuka-ai-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/kumbuka-ai-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://kumbuka.ai/
coverage:
  detail: the company publishes no developer documentation host and no machine-readable contract on its own domain
  evidence:
  - status: 200
    url: https://kumbuka.ai/
  reason: no-developer-program
  state: none
created: '2026-11-14'
description: Kumbuka AI provides a governed, auditable source of truth for AI assistants. It offers a shared, curated memory layer where teams store decisions, conventions, constraints, and glossaries. Accessible via a single MCP endpoint, it ensures consistent behavior across sessions and supports OAuth 2.1 authentication. The platform is open‑source, self‑hosted via Docker Compose, and targets teams needing reliable, private knowledge governance for AI assistants.
image: https://www.kumbuka.ai/assets/kumbuka-og.png
layout: provider
modified: '2026-11-14'
name: Kumbuka AI
nav: Providers
network: true
overview: 'Kumbuka AI is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Artificial Intelligence, Governance, Memory, Open Source, and Team Collaboration.


  Kumbuka AI''s developer surface includes API reference, getting-started guide, documentation, and 4 more developer resources.'
random_paper: 39
score:
  band: minimal
  composite: 9.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.8
      facet: regulatory
      mean: 15.1
      score: 3.1
      weight: 0.15
    base: 11.02
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 9.22
  coverage:
    artifact_dirs: 9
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
    developer_ergonomics: 27.9
    discoverability: 48.2
    operational_transparency: 4.8
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 9.2
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 3.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/kumbuka-ai/kumbuka-ai-2026-12-08T223558.png
security:
- kind: domain-security
  name: Kumbuka AI Domain Security
  slug: kumbuka-ai-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
slug: kumbuka-ai
tags:
- Artificial Intelligence
- Governance
- Memory
- Open Source
- Team Collaboration
website: https://kumbuka.ai/
---
