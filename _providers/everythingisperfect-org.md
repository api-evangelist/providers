---
access_model:
  confidence: low
  gated: none
  gated_source:
  - onboarding
  label: Open access
  onboarding: open
  pricing: unknown
  public: true
  source:
  - authentication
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
    well_known_catalog: true
  schema_version: '0.2'
  score: 2.8
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: API for the Perfect World Project civic‑transparency platform, exposing meeting records, documents, and public data.
  name: Everything Is Perfect API
  slug: everything-is-perfect-api
artifact_total: 3
common:
- group: agent
  href: https://artifacts.apis.io/everythingisperfect-org/llms/everythingisperfect-org-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/everythingisperfect-org-llms.txt
- group: agent
  href: https://artifacts.apis.io/everythingisperfect-org/well-known/everythingisperfect-org-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/everythingisperfect-org-well-known.yml
- group: other
  href: https://artifacts.apis.io/everythingisperfect-org/hosts/everythingisperfect-org-hosts.yml
  title: ''
  type: Hosts
  url: hosts/everythingisperfect-org-hosts.yml
- group: company
  title: ''
  type: Newsroom
  url: https://everythingisperfect.org/news/
- group: start
  title: ''
  type: Login
  url: https://everythingisperfect.org/login
- group: auth
  href: https://artifacts.apis.io/everythingisperfect-org/security/everythingisperfect-org-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/everythingisperfect-org-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://everythingisperfect.org/
- group: operate
  title: ''
  type: Support
  url: https://everythingisperfect.org/
created: '2026-11-07'
description: Perfect World Project is a civic‑transparency platform that provides a public inbox for communities, aggregating meeting videos, agendas, and plain‑language digests into a single accessible place. It offers tools for local government visibility, community messaging, document forensics, and data dashboards, enabling citizens to explore public records, energy data, environmental information, and more through an open web interface.
image: https://everythingisperfect.org/og-card.png
layout: provider
modified: '2026-11-07'
name: Perfect World Project
nav: Providers
network: true
overview: 'Perfect World Project is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Civic Tech, Transparency, Public Data, Community, and Open Source.


  Perfect World Project''s developer surface includes support and 7 more developer resources.'
random_paper: 31
score:
  band: minimal
  composite: 10.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.67
      facet: regulatory
      mean: 13.3
      score: 2.2
      weight: 0.15
    base: 11.63
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 9.96
  coverage:
    artifact_dirs: 18
    catalog_earned: 37.0
    catalog_earned_first_party: 0.0
    catalog_gap: 78.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 10.6
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 4.7
    discoverability: 85.7
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 10.0
  provenance:
    conformance: unknown
    mcp: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Government & Public Sector
    regime_id: government
    score: 2.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: Perfect World Project Authentication
  slug: everythingisperfect-org-authentication
  summary_line: 0 schemes
- kind: domain-security
  name: Perfect World Project Domain Security
  slug: everythingisperfect-org-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: everythingisperfect-org
tags:
- Civic Tech
- Transparency
- Public Data
- Community
- Open Source
website: https://everythingisperfect.org/
---
