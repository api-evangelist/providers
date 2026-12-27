---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - security
  - '{''url'': ''http://www.ynap.com/'', ''status'': 301, ''note'': ''declared website redirects to https://investors.luxexperience.com/overview/ — a different registrable domain (ynap.com -> luxexperience.com), possible rename or acquisition (probed 2026-09-03, roadmap#169)''}'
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
- group: auth
  href: https://artifacts.apis.io/ynap/security/ynap-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/ynap-domain-security.yml
- group: company
  title: ''
  type: Website
  url: http://www.ynap.com/
- group: company
  title: ''
  type: Blog
  url: https://medium.com/ynap-tech
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/net-a-porter-mobile
created: '2026-07-17'
description: YOOX NET-A-PORTER (YNAP) is a leading digital multi-brand luxury fashion group operating the online stores NET-A-PORTER, MR PORTER, YOOX, and THE OUTNET. Following the 2025 acquisition by Mytheresa, the group operates under the parent LuxExperience B.V. (NYSE ticker "LUXE"), pairing full-price curated luxury with off-price destinations. YNAP was surfaced as a portfolio company of balderton-capital and added to the API Evangelist network. The group runs an engineering organization (YNAP Tech) and maintains public GitHub open-source tooling, but publishes no public developer API, OpenAPI specification, or partner developer portal at this time.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/ynap.png
layout: provider
modified: '2026-07-21'
name: YOOX NET-A-PORTER (YNAP)
nav: Providers
network: true
overview: 'YOOX NET-A-PORTER (YNAP) is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Luxury, Fashion, E-Commerce, and Retail.


  YOOX NET-A-PORTER (YNAP)''s developer surface includes engineering blog and 3 more developer resources.'
random_paper: 0
score:
  band: minimal
  composite: 3.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.6
      facet: regulatory
      mean: 15.1
      score: 4.4
      weight: 0.15
    base: 5.44
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 3.84
  coverage:
    artifact_dirs: 6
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
    discoverability: 48.2
    operational_transparency: 4.8
  previous_composite: 3.8
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 4.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/ynap/ynap-2026-10-11T194728.png
security:
- kind: domain-security
  name: YOOX NET-A-PORTER (YNAP) Domain Security
  slug: ynap-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
slug: ynap
tags:
- Company
- Luxury
- Fashion
- E-Commerce
- Retail
- Marketplace
website: http://www.ynap.com/
---
