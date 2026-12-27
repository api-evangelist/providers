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
  href: https://artifacts.apis.io/solstice-oncology/hosts/solstice-oncology-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/solstice-oncology-hosts.yml
- group: other
  href: https://artifacts.apis.io/solstice-oncology/vendors/solstice-oncology-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/solstice-oncology-vendors.yml
- group: auth
  href: https://artifacts.apis.io/solstice-oncology/security/solstice-oncology-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/solstice-oncology-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.solsticeoncology.com/
coverage:
  checked: '2026-12-23'
  detail: 'Solstice Oncology is a clinical-stage immuno-oncology drug developer whose only web presence is a Squarespace brochure site (17 sitemap pages: pipeline, leadership, press releases) with no developer docs, no llms.txt, and an api.solsticeoncology.com name that does not resolve.'
  evidence:
  - status: 200
    url: https://www.solsticeoncology.com/
  - status: 200
    url: https://www.solsticeoncology.com/sitemap.xml
  - status: 404
    url: https://www.solsticeoncology.com/llms.txt
  - status: 200
    url: https://www.solsticeoncology.com/press-release
  reason: not-a-software-company
  state: none
created: '2026-12-23'
description: Solstice Oncology is a Boston-based clinical-stage immuno-oncology company developing porustobart, a second-generation, Fc-enhanced CTLA-4 antibody given with anti-PD-1 therapy in the neoadjuvant setting (before surgery), starting with MSS stage II-III colon cancer. It launched in September 2026 with a Series A led by RA Capital Management and joined by Canaan Partners and Forbion. It is a drug developer, not a software company, and publishes no developer program or API.
image: http://static1.squarespace.com/static/6a6c9ce51d9c4447456022a0/t/6a846a0b762f55650d9d78e5/1787062795429/Soltice+Social+Image.png?format=1500w
layout: provider
modified: '2026-12-23'
name: Solstice Oncology
nav: Providers
network: true
overview: Solstice Oncology is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Biotechnology, Oncology, Immunotherapy, and Clinical Stage.
random_paper: 29
score:
  band: minimal
  composite: 3.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.41
      facet: regulatory
      mean: 12.1
      score: 2.7
      weight: 0.15
    base: 4.82
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 3.41
  coverage:
    artifact_dirs: 6
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 0.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 48.2
    operational_transparency: 0.0
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 2.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Solstice Oncology Domain Security
  slug: solstice-oncology-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: solstice-oncology
tags:
- Company
- Biotechnology
- Oncology
- Immunotherapy
- Clinical Stage
- Life Sciences
website: https://www.solsticeoncology.com/
---
