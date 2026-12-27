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
    agent_card: conformant
    agent_skills: false
    agentic_access: false
    agentic_commerce: false
    auth_clarity: false
    cli: na
    consent_identity: signal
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
  score: 6.7
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: API for Dokimo, the cryptographic revenue platform offered by Augaster.
  name: Dokimo Service API
  slug: dokimo-service-api
artifact_total: 2
common:
- group: design
  href: https://artifacts.apis.io/augaster-com/conformance/augaster-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/augaster-com-conformance.yml
- group: other
  href: https://artifacts.apis.io/augaster-com/a2a/augaster-com-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/augaster-com-a2a.yml
- group: other
  href: https://artifacts.apis.io/augaster-com/hosts/augaster-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/augaster-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/augaster-com/vendors/augaster-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/augaster-com-vendors.yml
- group: auth
  href: https://artifacts.apis.io/augaster-com/security/augaster-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/augaster-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://augaster.com/
- group: other
  title: ''
  type: Founder
  url: https://augaster.com/founder/
created: '2026-11-02'
description: Augaster provides enterprise transformation services focused on Oracle Cloud, ERP, and AI governance. They guide organizations through complex migrations, program leadership, and AI strategy, offering verifiable revenue infrastructure and AI job‑application assistance. Their offerings include Dokimo, a cryptographic revenue platform, and Rhapto, an AI‑driven recruitment tool, emphasizing transparency and compliance.
layout: provider
modified: '2026-11-02'
name: Augaster
nav: Providers
network: true
overview: Augaster is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Enterprise, Transformation, Oracle Cloud, AI Governance, and Consulting.
random_paper: 24
score:
  band: minimal
  composite: 5.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.23
      facet: regulatory
      mean: 15.1
      score: 6.9
      weight: 0.15
    base: 6.79
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 5.56
  coverage:
    artifact_dirs: 10
    catalog_earned: 35.0
    catalog_earned_first_party: 0.0
    catalog_gap: 80.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 0.0
    contract_governance: 4.5
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 62.5
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 5.6
  provenance:
    conformance: derived
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 6.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/augaster-com/augaster-com-2026-12-08T193257.png
security:
- kind: domain-security
  name: Augaster Domain Security
  slug: augaster-com-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: augaster-com
tags:
- Enterprise
- Transformation
- Oracle Cloud
- AI Governance
- Consulting
website: https://augaster.com/
---
