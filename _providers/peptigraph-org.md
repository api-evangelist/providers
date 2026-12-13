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
    consent_identity: signal
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: false
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_server: false
    mcp_tool_quality: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: na
    oss_agent_tooling: na
    pagination_ratio: na
    protected_resource_metadata: false
    rate_limit_signal: false
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 1.1
  scored_at: '2026-12-12'
api_count: 0
artifact_total: 1
common:
- group: other
  href: https://artifacts.apis.io/peptigraph-org/hosts/peptigraph-org-hosts.yml
  title: ''
  type: Hosts
  url: hosts/peptigraph-org-hosts.yml
- group: other
  href: https://artifacts.apis.io/peptigraph-org/vendors/peptigraph-org-vendors.yml
  title: ''
  type: Vendors
  url: vendors/peptigraph-org-vendors.yml
- group: company
  title: ''
  type: Newsroom
  url: https://peptigraph.org/de/news
- group: auth
  href: https://artifacts.apis.io/peptigraph-org/security/peptigraph-org-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/peptigraph-org-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://peptigraph.org/
coverage:
  checked: '2026-11-20'
  detail: Access to https://peptigraph.org/de returned HTTP 403, indicating bot protection preventing doc retrieval.
  evidence:
  - status: 403
    url: https://peptigraph.org/de
  reason: js-rendered-docs
  state: unreadable
created: '2026-11-20'
description: 'peptigraph-org is a company surfaced via the API Evangelist harvest backlog (source: mcp-registry) and added to the network as a stub for full-pipeline profiling.'
image: https://peptigraph.org/assets/og-image-de.jpg?v=1789986936
layout: provider
modified: '2026-11-20'
name: Peptigraph
nav: Providers
network: true
overview: Peptigraph is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Peptides, Market Data, Price Comparison, Lab Reports, and Community Feedback.
random_paper: 21
score:
  band: minimal
  composite: 1.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -3.09
      facet: regulatory
      mean: 20.6
      score: 0.0
      weight: 0.15
    base: 4.11
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 1.02
  coverage:
    artifact_dirs: 8
    catalog_earned: 22.0
    catalog_earned_first_party: 0.0
    catalog_gap: 93.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 0.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 41.1
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 1.0
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: tags
    regime: Securities & Market Data
    regime_id: securities_market_data
    score: 0.0
  schema_version: 0.35.0
  scored_at: '2026-12-12'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Peptigraph Domain Security
  slug: peptigraph-org-domain-security
  summary_line: TLSv1.3 · DNSSEC · DMARC
slug: peptigraph-org
tags:
- Peptides
- Market Data
- Price Comparison
- Lab Reports
- Community Feedback
- Grey-Market
website: https://peptigraph.org/
---
