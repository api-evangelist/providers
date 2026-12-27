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
  href: https://artifacts.apis.io/olio-labs/hosts/olio-labs-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/olio-labs-hosts.yml
- group: other
  href: https://artifacts.apis.io/olio-labs/vendors/olio-labs-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/olio-labs-vendors.yml
- group: company
  title: ''
  type: Website
  url: https://oliolabs.com/
- group: auth
  href: https://artifacts.apis.io/olio-labs/security/olio-labs-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/olio-labs-domain-security.yml
- group: company
  title: ''
  type: Blog
  url: https://oliolabs.substack.com/
coverage:
  checked: '2026-12-23'
  detail: Olio Labs is a drug-discovery biotech whose site (platform, about, publications, partner-with-us) offers only partnering by email at partnering@oliolabs.com; no docs host, llms.txt, OpenAPI, GitHub repositories or packages exist, and oliolabs.com answers every unknown path with the same SPA shell.
  evidence:
  - status: 200
    url: https://oliolabs.com/partner-with-us
  - status: 404
    url: https://oliolabs.com/llms.txt
  - status: 301
    url: https://oliolabs.co/
  reason: not-a-software-company
  state: none
created: '2026-12-23'
description: Olio Labs, Inc. is a San Francisco biotechnology company that designs combination therapies. Its Combination Design Engine models multiple interacting layers of human biology to predict a drug's efficacy, safety and tolerability, ranks candidate combinations by expected benefit and side-effect burden, and validates predictions with in vivo data from automated home-cage monitoring. It partners with drug developers by email and publishes no public API, SDK or developer program.
layout: provider
modified: '2026-12-23'
name: Olio Labs
nav: Providers
network: true
overview: 'Olio Labs is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Biotechnology, Drug Discovery, Artificial Intelligence, and Combination Therapy.


  Olio Labs'' developer surface includes engineering blog and 4 more developer resources.'
random_paper: 18
score:
  band: minimal
  composite: 3.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.82
      facet: regulatory
      mean: 12.1
      score: 0.0
      weight: 0.15
    base: 4.92
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 3.11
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
    developer_ergonomics: 2.3
    discoverability: 44.6
    operational_transparency: 0.0
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 0.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Olio Labs Domain Security
  slug: olio-labs-domain-security
  summary_line: TLSv1.3
slug: olio-labs
tags:
- Company
- Biotechnology
- Drug Discovery
- Artificial Intelligence
- Combination Therapy
- Life Sciences
website: https://oliolabs.com/
---
