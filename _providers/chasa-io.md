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
    well_known_catalog: true
  schema_version: '0.2'
  score: 2.8
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 1
common:
- group: auth
  href: https://artifacts.apis.io/chasa-io/well-known/chasa-io-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/chasa-io-security.txt
- group: agent
  href: https://artifacts.apis.io/chasa-io/well-known/chasa-io-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/chasa-io-well-known.yml
- group: other
  href: https://artifacts.apis.io/chasa-io/hosts/chasa-io-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/chasa-io-hosts.yml
- group: auth
  href: https://artifacts.apis.io/chasa-io/security/chasa-io-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/chasa-io-domain-security.yml
- group: other
  title: ''
  type: Successor
  url: https://docstoc.io/
coverage:
  checked: '2026-12-24'
  detail: chasa.io now serves HTTP 410 ("Η σελίδα δεν είναι πλέον διαθέσιμη") and its registered MCP endpoint api.chasa.io/mcp 301-redirects to api.docstoc.io/mcp, because the product was renamed docstoc per its own GitHub README.
  evidence:
  - status: 410
    url: https://chasa.io/
  - status: 410
    url: https://www.chasa.io/
  - status: 301
    url: https://api.chasa.io/mcp
  - status: 301
    url: https://api.chasa.io/
  reason: defunct
  state: none
created: '2026-12-24'
description: 'chasa (chasa.io) was an AI invoice follow-up tool for freelancers, published to the official MCP Registry as io.github.docracy1/chasa with a remote streamable-http MCP server at https://api.chasa.io/mcp that drafted chase emails without sending them. As of 2026-12-24 chasa.io answers HTTP 410 Gone, and api.chasa.io permanently redirects (301) to api.docstoc.io: the product''s own GitHub README states that the legacy chasa.io and api.chasa.io hosts 301 to docstoc, the renamed product. The chasa brand is retired; its surface now lives under docstoc.io.'
layout: provider
modified: '2026-12-24'
name: chasa
nav: Providers
network: true
overview: chasa is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Invoicing, Freelancers, Email, and MCP.
random_paper: 13
score:
  band: minimal
  composite: 5.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.26
      facet: regulatory
      mean: 15.1
      score: 6.7
      weight: 0.15
    base: 6.78
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 5.52
  coverage:
    artifact_dirs: 5
    catalog_earned: 25.0
    catalog_earned_first_party: 0.0
    catalog_gap: 90.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 0.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 55.4
    operational_transparency: 9.5
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: no_resolvable_host
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 6.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: chasa Domain Security
  slug: chasa-io-domain-security
  summary_line: TLSv1.3 · DNSSEC · DMARC
slug: chasa-io
tags:
- Company
- Invoicing
- Freelancers
- Email
- MCP
- Renamed
---
