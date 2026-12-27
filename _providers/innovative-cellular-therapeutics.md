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
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.ictbio.com/privacy-policy/
- group: company
  title: ''
  type: Newsroom
  url: https://www.ictbio.com/news/
- group: other
  href: https://artifacts.apis.io/innovative-cellular-therapeutics/hosts/innovative-cellular-therapeutics-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/innovative-cellular-therapeutics-hosts.yml
- group: auth
  href: https://artifacts.apis.io/innovative-cellular-therapeutics/security/innovative-cellular-therapeutics-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/innovative-cellular-therapeutics-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://ictbio.com
coverage:
  checked: '2026-12-23'
  detail: OpenAPI spec endpoints on api.ictbio.com returned no data
  evidence:
  - status: 0
    url: https://api.ictbio.com/openapi.json
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-12-04'
description: Innovative Cellular Therapeutics develops proprietary CAR‑T immunotherapy platforms, including CoupledCAR®, INSTACAR™ and ARMOREDCAR™, to create cellular therapies for solid tumors. Its lead product, GCC19CART, is in Phase 1 trials for relapsed/refractory metastatic colorectal cancer and is being expanded to other solid tumor indications such as prostate cancer. The company targets oncology researchers, clinicians and patients seeking advanced cellular cancer treatments.
layout: provider
modified: '2026-12-04'
name: Innovative Cellular Therapeutics
nav: Providers
network: true
overview: Innovative Cellular Therapeutics is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Cart, Immunotherapy, Oncology, Cellular Therapy, and Solid Tumor.
random_paper: 10
score:
  band: minimal
  composite: 5.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.1
      facet: regulatory
      mean: 12.1
      score: 4.8
      weight: 0.15
    base: 6.34
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 5.25
  coverage:
    artifact_dirs: 7
    catalog_earned: 25.0
    catalog_earned_first_party: 0.0
    catalog_gap: 90.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 4.6
  facets:
    access_clarity: 8.5
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 46.4
    operational_transparency: 0.0
  previous_composite: 0.6
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 4.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Innovative Cellular Therapeutics Domain Security
  slug: innovative-cellular-therapeutics-domain-security
  summary_line: TLSv1.3 · DMARC
slug: innovative-cellular-therapeutics
tags:
- Cart
- Immunotherapy
- Oncology
- Cellular Therapy
- Solid Tumor
- Clinical Trials
website: https://ictbio.com
---
