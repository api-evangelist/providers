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
- group: agent
  href: https://artifacts.apis.io/everest-medicines-hkg/well-known/everest-medicines-hkg-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/everest-medicines-hkg-well-known.yml
- group: agent
  href: https://artifacts.apis.io/everest-medicines-hkg/llms/everest-medicines-hkg-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/everest-medicines-hkg-llms.txt
- group: other
  href: https://artifacts.apis.io/everest-medicines-hkg/hosts/everest-medicines-hkg-hosts.yml
  title: ''
  type: Hosts
  url: hosts/everest-medicines-hkg-hosts.yml
- group: auth
  href: https://artifacts.apis.io/everest-medicines-hkg/security/everest-medicines-hkg-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/everest-medicines-hkg-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://everestmedicines.com
coverage:
  checked: '2026-12-14'
  detail: Provider website serves only a JavaScript shell with no machine‑readable API documentation.
  evidence:
  - status: 200
    url: https://everestmedicines.com
  reason: js-rendered-docs
  state: unreadable
created: '2026-12-14'
description: Everest Medicines is a Hong Kong‑listed biopharmaceutical company (HKEX 1952.HK) focused on discovering, developing, manufacturing and commercialising innovative pharmaceutical products that address critical unmet medical needs for patients in global markets. The company operates across product and science divisions, with pipelines in discovery, manufacturing and partnerships, and provides extensive investor relations information and corporate governance details on its website.
layout: provider
modified: '2026-12-14'
name: Everest Medicines
nav: Providers
network: true
overview: Everest Medicines is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Biopharma, Hong Kong, Healthcare, Pharmaceuticals, and Public Company.
random_paper: 35
score:
  band: minimal
  composite: 3.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.48
      facet: regulatory
      mean: 12.1
      score: 2.2
      weight: 0.15
    base: 5.18
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 3.7
  coverage:
    artifact_dirs: 8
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
    discoverability: 51.8
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - greater-china
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 3.7
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 2.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Everest Medicines Domain Security
  slug: everest-medicines-hkg-domain-security
  summary_line: TLSv1.3 · HSTS
slug: everest-medicines-hkg
tags:
- Biopharma
- Hong Kong
- Healthcare
- Pharmaceuticals
- Public Company
website: https://everestmedicines.com
---
