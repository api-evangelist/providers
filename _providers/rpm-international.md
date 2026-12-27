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
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: false
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: false
    delegated_identity: served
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
  score: 10.6
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 4
common:
- group: auth
  href: https://artifacts.apis.io/rpm-international/security/rpm-international-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/rpm-international-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.rpminc.com
- group: company
  title: ''
  type: InvestorRelations
  url: https://ir.rpminc.com
- group: other
  title: ''
  type: Sustainability
  url: https://www.rpminc.com/sustainability
- group: design
  title: ''
  type: Vocabulary
  url: https://raw.githubusercontent.com/api-evangelist/rpm-international/refs/heads/main/vocabulary/rpm-international-vocabulary.yml
- group: design
  title: ''
  type: JSONLDContext
  url: https://raw.githubusercontent.com/api-evangelist/rpm-international/refs/heads/main/json-ld/rpm-international-context.jsonld
- group: company
  title: ''
  type: Blog
  url: https://www.rpminc.com/sustainability/sustainability-news/
created: '2025-01-01'
description: 'RPM International Inc. is a multinational specialty coatings and sealants company headquartered in Medina, Ohio, with annual revenues of approximately $7.4 billion. RPM operates a portfolio of over 100 leading brands across three segments: Consumer (Rust-Oleum, DAP, Zinsser), Construction (Tremco, Dryvit, Flowcrete), and Performance Coatings (Carboline, Stonhard, Plasite). RPM International does not currently offer a public developer API, but its subsidiaries and brands serve the construction, maintenance, and protective coatings markets globally.'
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/rpm-international.png
json_schemas:
- name: RPM International Coatings Product
  property_count: 12
  slug: rpm-international-product
jsonld:
- class_count: 0
  name: Rpm International Context
  property_count: 17
  slug: rpm-international-context
layout: provider
modified: '2026-05-02'
name: RPM International
nav: Providers
network: true
overview: 'RPM International is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Coatings, Specialty Chemicals, Construction, Manufacturing, and Fortune 500.


  The RPM International catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  RPM International''s developer surface includes engineering blog and 6 more developer resources.'
press:
- date: ''
  title: RPM International is pleased to announce key leadership ...
  url: https://www.linkedin.com/posts/rpm-international-inc._rpm-international-is-pleased-to-announce-activity-7447629916541468674-vz9m
- date: ''
  title: RPM Reports Fiscal 2026 Second-Quarter Results
  url: https://www.rpminc.com/news/news-release/?workflowid=2a2230d9-0e7b-422b-b3eb-1b64a6aef8a4
- date: ''
  title: RPM Reports Record Fiscal 2025 Fourth-Quarter and Full- ...
  url: https://www.rpminc.com/media/6508/q4-25-rpm-earnings-release-final.pdf
- date: ''
  title: RPM Reports Record Fiscal 2026 Third-Quarter Results
  url: https://www.rpminc.com/news/news-release/?workflowid=b9d8b9f1-8caa-4333-b776-b240a777e2c7
- date: ''
  title: RPM completes Kalzip acquisition for Tremco unit
  url: https://www.stocktitan.net/news/RPM/rpm-completes-acquisition-of-cc1zaqwdo451.html
random_paper: 20
rules:
- authorship: generated
  effective_rule_count: 5
  extends: []
  name: RPM International — jsonschema rules
  rule_count: 5
  severity_counts:
    error: 0
    hint: 0
    info: 2
    warn: 3
  slug: rpm-international-jsonschema-spectral-rules
score:
  band: minimal
  composite: 8.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.23
      facet: regulatory
      mean: 15.1
      score: 6.9
      weight: 0.15
    base: 9.63
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 8.4
  coverage:
    artifact_dirs: 11
    catalog_earned: 38.3
    catalog_earned_first_party: 0.0
    catalog_gap: 76.8
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 0.0
    contract_governance: 9.8
    contract_quality: 12.7
    developer_ergonomics: 2.3
    discoverability: 48.2
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-states
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - north-america
  previous_composite: 8.4
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 6.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/rpm-international/rpm-international-2026-06-20T193235.png
security:
- kind: domain-security
  name: RPM International Domain Security
  slug: rpm-international-domain-security
  summary_line: TLSv1.2 · DMARC
slug: rpm-international
tags:
- Coatings
- Specialty Chemicals
- Construction
- Manufacturing
- Fortune 500
website: https://www.rpminc.com
---
