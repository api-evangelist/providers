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
  score: 4.6
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 1
common:
- group: agent
  href: https://artifacts.apis.io/exostemtech/llms/exostemtech-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/exostemtech-llms.txt
- group: agent
  href: https://artifacts.apis.io/exostemtech/well-known/exostemtech-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/exostemtech-well-known.yml
- group: other
  href: https://artifacts.apis.io/exostemtech/hosts/exostemtech-hosts.yml
  title: ''
  type: Hosts
  url: hosts/exostemtech-hosts.yml
- group: other
  href: https://artifacts.apis.io/exostemtech/vendors/exostemtech-vendors.yml
  title: ''
  type: Vendors
  url: vendors/exostemtech-vendors.yml
- group: company
  title: ''
  type: Newsroom
  url: https://www.exostemtech.com/news
- group: auth
  href: https://artifacts.apis.io/exostemtech/security/exostemtech-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/exostemtech-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.exostemtech.com
coverage:
  checked: '2026-12-01'
  detail: The provider website https://www.exostemtech.com offers no public API documentation or machine‑readable contract.
  evidence:
  - status: 200
    url: https://www.exostemtech.com
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-12-01'
description: Exostemtech is a biotechnology company based in Ansan, South Korea, focusing on exosome‑based therapeutics derived from adult stem cells. The firm develops platforms for large‑scale exosome production and offers pipelines targeting osteoarthritis, obesity, diabetes, liver disease, bone loss, lung fibrosis, and cancer. It collaborates with domestic and international research institutions and aims to commercialize exosome medicines and delivery technologies. The company’s website provides detailed information on its technology, pipeline, patents, and news releases.
image: https://static.wixstatic.com/media/4701ee_d7156d1e8578421ea7af6e1732b1dd8e%7Emv2.jpg/v1/fit/w_2500,h_1330,al_c/4701ee_d7156d1e8578421ea7af6e1732b1dd8e%7Emv2.jpg
layout: provider
modified: '2026-12-01'
name: Exostemtech
nav: Providers
network: true
overview: Exostemtech is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Biotechnology, Exosomes, Therapeutics, South Korea, and Healthcare.
random_paper: 33
score:
  band: minimal
  composite: 4.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.54
      facet: regulatory
      mean: 12.1
      score: 1.8
      weight: 0.15
    base: 5.71
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 4.17
  coverage:
    artifact_dirs: 8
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
    developer_ergonomics: 0.0
    discoverability: 57.1
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - south-korea
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - japan-korea
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 4.2
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 1.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Exostemtech Domain Security
  slug: exostemtech-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: exostemtech
tags:
- Biotechnology
- Exosomes
- Therapeutics
- South Korea
- Healthcare
website: https://www.exostemtech.com
---
