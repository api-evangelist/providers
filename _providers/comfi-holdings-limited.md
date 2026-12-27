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
- group: auth
  href: https://artifacts.apis.io/comfi-holdings-limited/security/comfi-holdings-limited-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/comfi-holdings-limited-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://comfi.ai
- group: operate
  title: ''
  type: Support
  url: https://help.comfi.ai/en/
- group: company
  title: ''
  type: Blog
  url: https://comfi.ai/blog
- group: start
  title: ''
  type: SignUp
  url: https://comfi.ai/get-started
- group: commercial
  title: ''
  type: TermsOfService
  url: https://comfi.ai/terms-and-conditions
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://comfi.ai/privacy-policy
- group: agent
  href: https://artifacts.apis.io/comfi-holdings-limited/llms/comfi-holdings-limited-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/comfi-holdings-limited-llms.txt
- group: other
  href: https://artifacts.apis.io/comfi-holdings-limited/privacy/comfi-holdings-limited-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/comfi-holdings-limited-privacy-policy.yml
created: '2026-07-17'
description: Comfi (Comfi Holdings Limited) is a UAE-based financial technology company providing B2B working capital solutions for small and medium enterprises and trading businesses. Its three core products are invoice discounting (turning outstanding invoices into immediate cash), Buy Now Pay Later (BNPL) for flexible B2B credit terms, and automotive dealer inventory financing. Comfi positions itself around speed — "capital in hours, not weeks" — and reports 1,000+ SMEs served, 15,000+ invoices financed, and $100M+ capital deployed across the UAE market. Eligibility requires a UAE-registered B2B business with at least six months of operating history and AED 100,000+ monthly revenue. Backed by 500 Global. No public API, OpenAPI, SDK, or developer portal was found at the time of this profile.
image: https://cdn.prod.website-files.com/68e5ae1f4cc044a7c41c7cb9/69de3c00499a1e8c59f62b5c_Image%20Wrapper%20(1).png
layout: provider
modified: '2026-07-18'
name: Comfi
nav: Providers
network: true
overview: 'Comfi is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Fintech, Working Capital, Invoice Discounting, and Buy Now Pay Later.


  Comfi''s developer surface includes support, engineering blog, signup flow, and 6 more developer resources.'
random_paper: 16
score:
  band: emerging
  composite: 12.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.83
      facet: regulatory
      mean: 15.1
      score: 9.6
      weight: 0.15
    base: 13.32
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 12.5
  coverage:
    artifact_dirs: 7
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 31.9
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 7.0
    discoverability: 55.4
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-arab-emirates
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - mena
    - middle-east
  previous_composite: 12.5
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 9.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/comfi-holdings-limited/comfi-holdings-limited-2026-07-25T210117.png
security:
- kind: domain-security
  name: Comfi Domain Security
  slug: comfi-holdings-limited-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: comfi-holdings-limited
tags:
- Company
- Fintech
- Working Capital
- Invoice Discounting
- Buy Now Pay Later
- SME Financing
- Lending
- Embedded Finance
- United Arab Emirates
website: https://comfi.ai
---
