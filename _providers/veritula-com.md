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
    well_known_catalog: false
  schema_version: '0.2'
  score: 18.3
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 1
common:
- group: agent
  href: https://artifacts.apis.io/veritula-com/well-known/veritula-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/veritula-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/veritula-com/hosts/veritula-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/veritula-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/veritula-com/vendors/veritula-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/veritula-com-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://veritula.com/pages/terms
- group: auth
  href: https://artifacts.apis.io/veritula-com/security/veritula-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/veritula-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://veritula.com/
coverage:
  checked: '2026-11-28'
  detail: The provider's site returns a JavaScript shell with no machine‑readable documentation.
  evidence:
  - status: 200
    url: https://veritula.com/
  reason: js-rendered-docs
  state: unreadable
created: '2026-11-27'
description: Veritula is an online community platform that hosts public discussions and chronicles where ideas are proposed, critiqued, and evolved. Users can create and follow topics ranging from scientific theories to social issues, engage in structured debates, and vote on the merit of arguments. The site emphasizes rational criticism, allowing ideas to be refined through community feedback and collaborative reasoning. It serves as a modern forum for intellectual exchange, encouraging curiosity and evidence‑based discourse across a wide array of subjects.
image: https://veritula.com/assets/og-image-cf2668fa38a87864f84e3a1c60fb5e06819f1a7c5ba53c3a1827725b0acadad7.png
layout: provider
modified: '2026-11-27'
name: Veritula
nav: Providers
network: true
overview: Veritula is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Community, Discussions, Forums, Ideas, and Collaboration.
random_paper: 0
score:
  band: minimal
  composite: 6.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.21
      facet: regulatory
      mean: 15.1
      score: 13.7
      weight: 0.15
    base: 6.52
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 6.31
  coverage:
    artifact_dirs: 7
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 8.5
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 48.2
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 6.3
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 13.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Veritula Domain Security
  slug: veritula-com-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
slug: veritula-com
tags:
- Community
- Discussions
- Forums
- Ideas
- Collaboration
website: https://veritula.com/
---
