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
  href: https://artifacts.apis.io/promakhos-therapeutics/hosts/promakhos-therapeutics-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/promakhos-therapeutics-hosts.yml
- group: other
  href: https://artifacts.apis.io/promakhos-therapeutics/vendors/promakhos-therapeutics-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/promakhos-therapeutics-vendors.yml
- group: auth
  href: https://artifacts.apis.io/promakhos-therapeutics/security/promakhos-therapeutics-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/promakhos-therapeutics-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.promakhos.com/
coverage:
  checked: '2026-12-23'
  detail: Promakhos Therapeutics is a preclinical drug-discovery biotech whose only web presence is a single-page Webflow site (about, team, news, a founders@ mailto) with no developer, docs, API or integration links, no llms.txt or sitemap, and api.promakhos.com does not resolve.
  evidence:
  - status: 200
    url: https://www.promakhos.com/
  - status: 404
    url: https://www.promakhos.com/llms.txt
  - status: 404
    url: https://www.promakhos.com/sitemap.xml
  reason: not-a-software-company
  state: none
created: '2026-12-23'
description: Promakhos Therapeutics develops medicines that aim to restore the natural ability of the body to manage inflammation and heal, targeting the root cause of inflammatory diseases. The company focuses on conditions such as Crohn’s disease, ankylosing spondylitis and psoriasis, and is based in Boston, Massachusetts. It was founded in spring 2021 by a team of entrepreneurs, scientists and drug‑discovery professionals.
layout: provider
modified: '2026-12-23'
name: Promakhos Therapeutics
nav: Providers
network: true
overview: Promakhos Therapeutics is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Inflammatory Diseases, Therapeutics, Biotechnology, Drug Discovery, and Immunology.
random_paper: 2
score:
  band: minimal
  composite: 2.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.93
      facet: regulatory
      mean: 15.1
      score: 2.2
      weight: 0.15
    base: 4.46
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 2.53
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
    developer_ergonomics: 0.0
    discoverability: 44.6
    operational_transparency: 0.0
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 2.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Promakhos Therapeutics Domain Security
  slug: promakhos-therapeutics-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: promakhos-therapeutics
tags:
- Inflammatory Diseases
- Therapeutics
- Biotechnology
- Drug Discovery
- Immunology
website: https://www.promakhos.com/
---
