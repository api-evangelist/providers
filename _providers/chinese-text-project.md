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
- description: 'Chinese Text Project is an online open-access digital library of pre‑modern Chinese texts, offering searchable full‑text, translations, and scholarly tools for researchers, educators, and enthusiasts '
  name: Chinese Text Project
  slug: chinese-text-project
artifact_total: 2
common:
- group: other
  href: https://artifacts.apis.io/chinese-text-project/hosts/chinese-text-project-hosts.yml
  title: ''
  type: Hosts
  url: hosts/chinese-text-project-hosts.yml
- group: company
  title: ''
  type: Blog
  url: https://ctext.org/blog/
- group: auth
  href: https://artifacts.apis.io/chinese-text-project/security/chinese-text-project-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/chinese-text-project-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://ctext.org/tools/api
- group: other
  title: ''
  type: PublicAPIsListing
  url: https://github.com/public-apis/public-apis
coverage:
  checked: '2026-12-08'
  detail: Documentation page provides HTML but no machine‑readable OpenAPI, AsyncAPI, GraphQL, or other contract.
  evidence:
  - status: 200
    url: https://ctext.org/tools/api
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-05-28'
description: Online open-access digital library for pre-modern Chinese texts
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/chinese-text-project.png
layout: provider
modified: '2026-10-06'
name: Chinese Text Project
nav: Providers
network: true
overview: 'Chinese Text Project is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Dictionaries and Public APIs.


  Chinese Text Project''s developer surface includes engineering blog and 4 more developer resources.'
random_paper: 37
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
    base: 4.39
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 2.46
  coverage:
    artifact_dirs: 9
    catalog_earned: 22.0
    catalog_earned_first_party: 0.0
    catalog_gap: 93.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 0.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 2.3
    discoverability: 39.3
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - greater-china
  previous_composite: 2.5
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 2.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/chinese-text-project/chinese-text-project-2026-06-20T174316.png
security:
- kind: domain-security
  name: Chinese Text Project Domain Security
  slug: chinese-text-project-domain-security
  summary_line: TLSv1.3 · DMARC
slug: chinese-text-project
tags:
- Dictionaries
- Public APIs
website: https://ctext.org/tools/api
---
