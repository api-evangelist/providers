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
  href: https://artifacts.apis.io/graviton-bioscience/hosts/graviton-bioscience-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/graviton-bioscience-hosts.yml
- group: other
  href: https://artifacts.apis.io/graviton-bioscience/vendors/graviton-bioscience-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/graviton-bioscience-vendors.yml
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://gravitoncorp.com/legal/privacy-policy
- group: company
  title: ''
  type: Newsroom
  url: https://gravitoncorp.com/news
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/forgeglobal
- group: auth
  href: https://artifacts.apis.io/graviton-bioscience/security/graviton-bioscience-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/graviton-bioscience-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://gravitoncorp.com
coverage:
  checked: '2026-12-03'
  detail: No OpenAPI, AsyncAPI, GraphQL, gRPC, or WSDL contracts were discovered on the provider's API host.
  evidence:
  - status: 0
    url: https://api.gravitoncorp.com/openapi.json
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-12-02'
description: Graviton BioScience is a biotechnology company focused on developing innovative therapies for metabolic and neurodegenerative diseases. The firm leverages cutting‑edge gene‑editing and synthetic biology platforms to create next‑generation treatments, aiming to address unmet medical needs and improve patient outcomes worldwide. Graviton BioScience operates from its headquarters in San Francisco and collaborates with academic institutions and industry partners to advance its pipeline.
layout: provider
modified: '2026-12-02'
name: Graviton BioScience
nav: Providers
network: true
overview: Graviton BioScience is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Biotechnology, Gene Editing, Synthetic Biology, and Therapeutics.
random_paper: 3
score:
  band: minimal
  composite: 5.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.21
      facet: regulatory
      mean: 15.1
      score: 7.0
      weight: 0.15
    base: 6.96
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 5.75
  coverage:
    artifact_dirs: 9
    catalog_earned: 25.0
    catalog_earned_first_party: 0.0
    catalog_gap: 90.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: -0.8
  facets:
    access_clarity: 8.5
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 46.4
    operational_transparency: 4.8
  previous_composite: 6.5
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 7.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/graviton-bioscience/graviton-bioscience-2026-12-08T213145.png
security:
- kind: domain-security
  name: Graviton BioScience Domain Security
  slug: graviton-bioscience-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: graviton-bioscience
tags:
- Company
- Biotechnology
- Gene Editing
- Synthetic Biology
- Therapeutics
website: https://gravitoncorp.com
---
