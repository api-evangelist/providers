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
artifact_total: 2
common:
- group: company
  title: ''
  type: Website
  url: https://kuraseru.co.jp
- group: company
  title: ''
  type: Blog
  url: https://kuraseru.co.jp/news
- group: operate
  title: ''
  type: Support
  url: https://kuraseru.co.jp/contact
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://kuraseru.co.jp/privacypolicy
- group: auth
  title: ''
  type: Compliance
  url: https://kuraseru.co.jp/security
- group: company
  title: ''
  type: Careers
  url: https://open.talentio.com/r/1/c/kuraseru/homes/2007
- group: auth
  href: https://artifacts.apis.io/kuraseru/security/kuraseru-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/kuraseru-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/kuraseru/security/kuraseru-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/kuraseru-domain-security.yml
- group: agent
  href: https://artifacts.apis.io/kuraseru/llms/kuraseru-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/kuraseru-llms.txt
created: '2026-07-17'
description: KURASERU, INC. (株式会社KURASERU) is a Kobe-based Japanese technology company building digital-transformation software for the elderly-care industry. Founded in October 2017 by Taiki Kawahara, a former care worker and hospital medical social worker, the company describes its business as DX promotion for care-related services and system development. Its stated mission is to use technology to lift the administrative burden off care work so that caregivers can spend more of their time with the people they care for, addressing Japan's super-aging society, chronic caregiver shortages, and high turnover. KURASERU is ISO/IEC 27001 certified (IS 716039) and is backed by 500 Global. As of this enrichment pass the company publishes no public API, developer portal, SDKs, or documentation surface, so this is a company profile rather than an API profile.
image: https://kuraseru.co.jp/images/ogp.png
layout: provider
modified: '2026-07-19'
name: Kuraseru
nav: Providers
network: true
overview: 'Kuraseru is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Healthcare, Elder Care, Nursing Care, and Long-Term Care.


  Kuraseru''s developer surface includes engineering blog, support, and 7 more developer resources.'
random_paper: 2
score:
  band: minimal
  composite: 9.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.53
      facet: regulatory
      mean: 12.1
      score: 8.6
      weight: 0.15
    base: 10.1
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 9.58
  coverage:
    artifact_dirs: 7
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 17.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 5.8
    discoverability: 55.4
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - japan
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - japan-korea
  previous_composite: 9.6
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 8.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/kuraseru/kuraseru-2026-07-25T224330.png
security:
- kind: domain-security
  name: Kuraseru Domain Security
  slug: kuraseru-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
- kind: trust-center
  name: Kuraseru Trust Center
  slug: kuraseru-trust-center
  summary_line: ISO/IEC 27001
slug: kuraseru
tags:
- Company
- Healthcare
- Elder Care
- Nursing Care
- Long-Term Care
- Digital Transformation
- System Development
- Japan
website: https://kuraseru.co.jp
---
