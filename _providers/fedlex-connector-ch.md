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
api_count: 1
apis:
- description: Provides programmatic access to Swiss federal legislation via MCP server.
  name: Fedlex Connector API
  slug: fedlex-connector-api
artifact_total: 2
common:
- group: other
  href: https://artifacts.apis.io/fedlex-connector-ch/hosts/fedlex-connector-ch-hosts.yml
  title: ''
  type: Hosts
  url: hosts/fedlex-connector-ch-hosts.yml
- group: other
  href: https://artifacts.apis.io/fedlex-connector-ch/vendors/fedlex-connector-ch-vendors.yml
  title: ''
  type: Vendors
  url: vendors/fedlex-connector-ch-vendors.yml
- group: auth
  href: https://artifacts.apis.io/fedlex-connector-ch/security/fedlex-connector-ch-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/fedlex-connector-ch-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://fedlex-connector.ch/
- group: docs
  title: ''
  type: Documentation
  url: https://fedlex-connector.ch/docs
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/JayTheSkier/fedlex-connector
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://fedlex-connector.ch/privacy
created: '2026-11-07'
description: Fedlex Connector is an open‑source MCP server that provides Claude and other AI agents direct, programmatic access to Swiss federal legislation published on Fedlex. It queries the Fedlex SPARQL metadata endpoint and HTML filestore to retrieve full acts, articles, and amendment information in German, French, and Italian, returning structured results without requiring JavaScript. The service is free, hosted at https://mcp.fedlex-connector.ch, and built by Jeremy Bacharach. It aims to improve legal research accuracy and reduce reasoning overhead for AI applications handling Swiss law.
image: https://fedlex-connector.ch/apple-touch-icon.png
layout: provider
modified: '2026-11-07'
name: Fedlex Connector
nav: Providers
network: true
overview: 'Fedlex Connector is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, MCP, Legal Tech, Open Source, and Swiss Law.


  Fedlex Connector''s developer surface includes documentation and 6 more developer resources.'
random_paper: 16
score:
  band: minimal
  composite: 7.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.08
      facet: regulatory
      mean: 15.1
      score: 7.9
      weight: 0.15
    base: 8.03
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 6.95
  coverage:
    artifact_dirs: 9
    catalog_earned: 32.0
    catalog_earned_first_party: 0.0
    catalog_gap: 83.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 8.5
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 57.1
    operational_transparency: 4.8
  previous_composite: 7.0
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 7.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Fedlex Connector Domain Security
  slug: fedlex-connector-ch-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: fedlex-connector-ch
tags:
- Company
- MCP
- Legal Tech
- Open Source
- Swiss Law
website: https://fedlex-connector.ch/
---
