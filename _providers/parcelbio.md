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
  href: https://artifacts.apis.io/parcelbio/hosts/parcelbio-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/parcelbio-hosts.yml
- group: other
  href: https://artifacts.apis.io/parcelbio/vendors/parcelbio-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/parcelbio-vendors.yml
- group: auth
  href: https://artifacts.apis.io/parcelbio/security/parcelbio-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/parcelbio-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://parcelbio.com/
coverage:
  checked: '2026-12-23'
  detail: ParcelBio is an mRNA therapeutics company (APEXm platform, in vivo CAR-T pipeline) whose single-page Webflow site carries no developer, docs or API links; llms.txt and sitemap.xml 404, api.parcelbio.com does not resolve, and the ParcelBio GitHub org has no public repositories.
  evidence:
  - status: 200
    url: https://parcelbio.com/
  - status: 404
    url: https://parcelbio.com/llms.txt
  - status: 404
    url: https://parcelbio.com/sitemap.xml
  - status: 200
    url: https://api.github.com/orgs/ParcelBio/repos
  reason: not-a-software-company
  state: none
created: '2026-12-23'
description: ParcelBio is a Y Combinator-backed biotechnology company developing APEXm (Amplified and Prolonged EXpression mRNA), a modular mRNA platform that uses proprietary RNA domains to recruit the cell's native stabilizing machinery for higher and more durable protein expression. Its pipeline targets in vivo CAR-T for autoimmune disease and oncology, plus therapeutic proteins. ParcelBio is a drug-development company and publishes no public API, developer documentation or machine-readable contract.
image: https://cdn.prod.website-files.com/69f8a62bb8c502bca5c32548/69f99af4d59a34f079045867_d4a704e4ff08620e10ad8904513b4baf_OG%20Image.png
layout: provider
modified: '2026-12-23'
name: ParcelBio
nav: Providers
network: true
overview: ParcelBio is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Biotechnology, mRNA, Therapeutics, and Cell Therapy.
random_paper: 25
score:
  band: minimal
  composite: 3.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.54
      facet: regulatory
      mean: 12.1
      score: 1.8
      weight: 0.15
    base: 4.82
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 3.28
  coverage:
    artifact_dirs: 5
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
    score: 1.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: ParcelBio Domain Security
  slug: parcelbio-domain-security
  summary_line: TLSv1.3 · HSTS
slug: parcelbio
tags:
- Company
- Biotechnology
- mRNA
- Therapeutics
- Cell Therapy
- Life Sciences
website: https://parcelbio.com/
---
