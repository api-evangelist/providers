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
  href: https://artifacts.apis.io/progenity/vendors/progenity-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/progenity-vendors.yml
- group: other
  href: https://artifacts.apis.io/progenity/hosts/progenity-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/progenity-hosts.yml
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.bioratherapeutics.com/privacy
- group: company
  title: ''
  type: Newsroom
  url: https://www.bioratherapeutics.com/news
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/forgeglobal
- group: company
  title: ''
  type: Website
  url: https://www.bioratherapeutics.com/
- group: auth
  href: https://artifacts.apis.io/progenity/security/progenity-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/progenity-domain-security.yml
coverage:
  checked: '2026-12-20'
  detail: No OpenAPI, AsyncAPI, GraphQL, or other machine-readable contract found at expected endpoints.
  evidence:
  - status: 0
    url: https://api.bioratherapeutics.com/openapi.json
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-12-20'
description: Progenity is a privately held company whose equity is traded on secondary markets through platforms such as Forge. The firm offers services related to genetic testing and reproductive health, enabling patients and clinicians to access advanced diagnostics. While detailed public information is limited, Progenity’s presence on private‑market listings indicates it operates in the biotech and health‑technology sector, providing tools for prenatal screening and carrier detection. This profile reflects the company’s market activity and its role in the emerging landscape of personalized medicine.
layout: provider
modified: '2026-12-20'
name: Progenity
nav: Providers
network: true
overview: Progenity is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Biotechnology, Health Tech, Genetic Testing, and Reproductive Health.
random_paper: 33
score:
  band: minimal
  composite: 6.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.23
      facet: regulatory
      mean: 12.1
      score: 3.9
      weight: 0.15
    base: 7.68
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 6.45
  coverage:
    artifact_dirs: 6
    catalog_earned: 25.0
    catalog_earned_first_party: 0.0
    catalog_gap: 90.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 8.5
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 53.6
    operational_transparency: 4.8
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 3.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Progenity Domain Security
  slug: progenity-domain-security
  summary_line: TLSv1.3 · DMARC
slug: progenity
tags:
- Company
- Biotechnology
- Health Tech
- Genetic Testing
- Reproductive Health
website: https://www.bioratherapeutics.com/
---
