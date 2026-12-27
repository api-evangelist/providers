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
- group: agent
  href: https://artifacts.apis.io/envirospark/llms/envirospark-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/envirospark-llms.txt
- group: other
  href: https://artifacts.apis.io/envirospark/hosts/envirospark-hosts.yml
  title: ''
  type: Hosts
  url: hosts/envirospark-hosts.yml
- group: other
  href: https://artifacts.apis.io/envirospark/vendors/envirospark-vendors.yml
  title: ''
  type: Vendors
  url: vendors/envirospark-vendors.yml
- group: start
  title: ''
  type: GettingStarted
  url: https://envirosparkenergy.com/get-started/
- group: auth
  href: https://artifacts.apis.io/envirospark/security/envirospark-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/envirospark-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://envirosparkenergy.com/
coverage:
  detail: the company publishes no developer documentation host and no machine-readable contract on its own domain
  evidence:
  - status: 200
    url: https://envirosparkenergy.com/
  - status: 200
    url: https://www.nasdaqprivatemarket.com/
  reason: no-developer-program
  state: none
created: '2026-12-01'
description: EnviroSpark designs, builds, and operates electric vehicle (EV) charging infrastructure for property owners, municipalities, fleets, developers, and charge point operators in the United States and Canada. It offers funding‑as‑a‑service, subscription‑based charging‑as‑a‑service, and customer‑owned models, handling site assessment, design, permitting, installation, and ongoing operations and support. The company leverages over 11 years of experience and a network that includes partners such as Tesla, Georgia Power, and Shell.
image: https://envirosparkenergy.com/wp-content/uploads/2025/09/prop.png
layout: provider
modified: '2026-12-01'
name: EnviroSpark
nav: Providers
network: true
overview: 'EnviroSpark is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include EV Charging, Infrastructure, Installations, Charging-as-a-Service, and Property Management.


  EnviroSpark''s developer surface includes getting-started guide and 5 more developer resources.'
random_paper: 4
score:
  band: minimal
  composite: 6.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.84
      facet: regulatory
      mean: 13.2
      score: 0.9
      weight: 0.15
    base: 7.86
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 6.02
  coverage:
    artifact_dirs: 7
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
    developer_ergonomics: 11.6
    discoverability: 55.4
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 6.0
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: tags
    regime: Energy & Utilities
    regime_id: energy_utilities
    score: 0.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: EnviroSpark Domain Security
  slug: envirospark-domain-security
  summary_line: TLSv1.3 · DMARC
slug: envirospark
tags:
- EV Charging
- Infrastructure
- Installations
- Charging-as-a-Service
- Property Management
- Municipalities
- Fleet Services
- Charge Point Operators
website: https://envirosparkenergy.com/
---
