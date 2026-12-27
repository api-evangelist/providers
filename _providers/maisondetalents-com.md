---
access_model:
  confidence: low
  label: Freemium
  onboarding: unknown
  pricing: freemium
  public: false
  source:
  - plans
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
- group: commercial
  href: https://artifacts.apis.io/maisondetalents-com/plans/maisondetalents-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/maisondetalents-com-plans-pricing.yml
- group: agent
  href: https://artifacts.apis.io/maisondetalents-com/llms/maisondetalents-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/maisondetalents-com-llms.txt
- group: other
  href: https://artifacts.apis.io/maisondetalents-com/hosts/maisondetalents-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/maisondetalents-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/maisondetalents-com/vendors/maisondetalents-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/maisondetalents-com-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://maisondetalents.com/terms
- group: start
  title: ''
  type: SignUp
  url: https://maisondetalents.com/register?next=%2F
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://maisondetalents.com/privacy
- group: commercial
  title: ''
  type: Pricing
  url: https://maisondetalents.com/pricing
- group: company
  title: ''
  type: Newsroom
  url: https://maisondetalents.com/press
- group: auth
  href: https://artifacts.apis.io/maisondetalents-com/security/maisondetalents-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/maisondetalents-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://maisondetalents.com/
coverage:
  checked: '2026-11-17'
  detail: The provider's site returns a minimal JavaScript shell with no machine‑readable API documentation.
  evidence:
  - status: 200
    url: https://maisondetalents.com/
  reason: js-rendered-docs
  state: unreadable
created: '2026-11-17'
description: 메종 드 탤런트는 백화점·면세점·명품 매장 판매·서비스 직종을 위한 전문 채용 플랫폼으로, 구직자에게 채용 공고, 연봉 정보, 면접 팁 등을 제공하며, 기업에게는 인재 채용 솔루션을 제공합니다. 한국에 정식 등록된 사업체이며, 럭셔리 리테일 산업에 특화된 데이터 큐레이션을 수행합니다.
image: https://maisondetalents.com/opengraph-image?c84b9ea88e212b7b
layout: provider
modified: '2026-11-17'
name: 메종 드 탤런트
nav: Providers
network: true
overview: '메종 드 탤런트 is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Recruiting, Luxury Retail, South Korea, and Job Platform.


  메종 드 탤런트''s developer surface includes signup flow, pricing, and 9 more developer resources.'
plans:
- name: 메종 드 탤런트 Plans Pricing
  plan_count: 13
  slug: maisondetalents-com-plans-pricing
random_paper: 15
score:
  band: emerging
  composite: 16.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.66
      facet: regulatory
      mean: 15.1
      score: 10.7
      weight: 0.15
    base: 17.16
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 16.5
  coverage:
    artifact_dirs: 11
    catalog_earned: 34.0
    catalog_earned_first_party: 12.0
    catalog_gap: 81.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 61.7
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 48.2
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - south-korea
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - japan-korea
  previous_composite: 16.5
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 10.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/maisondetalents-com/maisondetalents-com-2026-12-08T225835.png
security:
- kind: domain-security
  name: 메종 드 탤런트 Domain Security
  slug: maisondetalents-com-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: maisondetalents-com
tags:
- Company
- Recruiting
- Luxury Retail
- South Korea
- Job Platform
website: https://maisondetalents.com/
---
