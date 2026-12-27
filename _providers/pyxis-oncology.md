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
- description: API reference not publicly documented; no machine‑readable contract discovered.
  name: Pyxis Oncology API
  slug: pyxis-oncology-api
artifact_total: 2
common:
- group: other
  href: https://artifacts.apis.io/pyxis-oncology/hosts/pyxis-oncology-hosts.yml
  title: ''
  type: Hosts
  url: hosts/pyxis-oncology-hosts.yml
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://pyxisoncology.com/privacy-policy/
- group: auth
  href: https://artifacts.apis.io/pyxis-oncology/security/pyxis-oncology-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/pyxis-oncology-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://pyxisoncology.com
coverage:
  checked: '2026-12-17'
  detail: No OpenAPI, AsyncAPI, GraphQL, or other contract found despite probing known hosts.
  evidence:
  - status: 0
    url: https://api.pyxisoncology.com/openapi.json
  - status: 404
    url: https://pyxisoncology.com/openapi.json
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-12-17'
description: Pyxis Oncology is a biotechnology company focused on developing innovative therapies for difficult-to-treat cancers. Leveraging cutting‑edge research in oncology, the firm aims to bring novel treatment options to patients through advanced drug discovery and clinical development programs. The company’s mission is to improve outcomes and quality of life for those facing aggressive malignancies, collaborating with academic institutions and industry partners to accelerate therapeutic breakthroughs.
image: https://pyxisoncology.com/wp-content/uploads/Pyxis-OG-FB.jpg
layout: provider
modified: '2026-12-17'
name: Pyxis Oncology
nav: Providers
network: true
overview: Pyxis Oncology is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Biotechnology, Oncology, Therapeutics, and Clinical Trials.
random_paper: 12
score:
  band: minimal
  composite: 6.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.1
      facet: regulatory
      mean: 12.1
      score: 4.8
      weight: 0.15
    base: 7.41
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 6.32
  coverage:
    artifact_dirs: 7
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
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 6.3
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
  name: Pyxis Oncology Domain Security
  slug: pyxis-oncology-domain-security
  summary_line: TLSv1.3 · DMARC
slug: pyxis-oncology
tags:
- Company
- Biotechnology
- Oncology
- Therapeutics
- Clinical Trials
website: https://pyxisoncology.com
---
