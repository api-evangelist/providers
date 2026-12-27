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
  href: https://artifacts.apis.io/hypermode/hosts/hypermode-hosts.yml
  title: ''
  type: Hosts
  url: hosts/hypermode-hosts.yml
- group: other
  href: https://artifacts.apis.io/hypermode/vendors/hypermode-vendors.yml
  title: ''
  type: Vendors
  url: vendors/hypermode-vendors.yml
- group: auth
  href: https://artifacts.apis.io/hypermode/security/hypermode-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/hypermode-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://hypermode.com/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/hypermodeinc
coverage:
  checked: '2026-12-09'
  detail: hypermode.com renders only 'Hypermode. (fka Dgraph)' linking to Istari Digital's October 2025 acquisition of Dgraph from Hypermode, Inc., docs.hypermode.com no longer resolves, and the hypermodeinc GitHub repos including modus and hyp-cli are archived.
  evidence:
  - status: 200
    url: https://hypermode.com/
  - status: 404
    url: https://hypermode.com/llms.txt
  - status: 404
    url: https://hypermode.com/docs
  - status: 0
    url: https://docs.hypermode.com/
  - status: 200
    url: https://github.com/hypermodeinc
  reason: defunct
  state: none
created: '2026-12-09'
description: Hypermode, Inc. built AI developer infrastructure (the Modus serverless framework, Hypermode Agents and a hosted platform) and was the steward of the open-source Dgraph graph database. In October 2025 Istari Digital announced it had acquired Dgraph from Hypermode, Inc.; hypermode.com now serves only a one-line 'Hypermode (fka Dgraph)' placeholder linking to that announcement, its docs host no longer resolves, and nearly every repository in its GitHub organization is archived. Dgraph continues as its own provider in this catalog.
layout: provider
modified: '2026-12-09'
name: Hypermode
nav: Providers
network: true
overview: Hypermode is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Artificial Intelligence, Agents, Graph Database, and Serverless.
random_paper: 13
score:
  band: minimal
  composite: 0.0
  coverage:
    artifact_dirs: 6
    catalog_earned: 25.0
    catalog_earned_first_party: 0.0
    catalog_gap: 90.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 0.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 0.0
    operational_transparency: 0.0
  lifecycle: defunct
  previous_composite: 0.0
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 5.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Hypermode Domain Security
  slug: hypermode-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
slug: hypermode
tags:
- Company
- Artificial Intelligence
- Agents
- Graph Database
- Serverless
- Defunct
website: https://hypermode.com/
---
