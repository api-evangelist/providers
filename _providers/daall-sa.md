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
- description: Public API documented on the Daall website (no machine-readable spec found).
  name: Daall API
  slug: daall-api
artifact_total: 2
common:
- group: agent
  href: https://artifacts.apis.io/daall-sa/llms/daall-sa-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/daall-sa-llms.txt
- group: other
  href: https://artifacts.apis.io/daall-sa/hosts/daall-sa-hosts.yml
  title: ''
  type: Hosts
  url: hosts/daall-sa-hosts.yml
- group: other
  href: https://artifacts.apis.io/daall-sa/vendors/daall-sa-vendors.yml
  title: ''
  type: Vendors
  url: vendors/daall-sa-vendors.yml
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://daall.sa/privacy
- group: auth
  href: https://artifacts.apis.io/daall-sa/security/daall-sa-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/daall-sa-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://daall.sa/
coverage:
  checked: '2026-11-04'
  detail: No OpenAPI, AsyncAPI, GraphQL, or other contract discovered despite public documentation.
  evidence:
  - status: 200
    url: https://daall.sa/
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-04'
description: 'دال شركة تحليل للسوق السعودي تقرأه من سجلّاته الأوّلية: مؤشر Daall Index للطلب الحكومي، ومنصة المناقصات لمستودع المنافسات والترسيات، وأبحاث واستشارات كلّ رقم فيها بمصدره وتاريخه. تقدم دال تحليلات شاملة للبيانات الحكومية، وتوفر أدوات للباحثين والمستثمرين لفهم الاتجاهات الاقتصادية في المملكة العربية السعودية. تشمل خدماتها منصة مناقصات للمؤسسات وتطبيقات للمتابعة المالية، مع تركيز على الشفافية والموثوقية. هدفنا هو تمكين اتخاذ قرارات مبنية على بيانات دقيقة ومحدثة.'
image: https://daall.sa/assets/share.png
layout: provider
modified: '2026-11-04'
name: دال
nav: Providers
network: true
overview: دال is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Data Analytics, Government, Saudi Arabia, and Market Research.
random_paper: 7
score:
  band: minimal
  composite: 6.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.28
      facet: regulatory
      mean: 13.3
      score: 4.8
      weight: 0.15
    base: 8.13
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 6.85
  coverage:
    artifact_dirs: 7
    catalog_earned: 32.0
    catalog_earned_first_party: 0.0
    catalog_gap: 83.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 8.5
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 64.3
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - saudi-arabia
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - mena
    - middle-east
  previous_composite: 6.9
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: tags
    regime: Government & Public Sector
    regime_id: government
    score: 4.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: دال Domain Security
  slug: daall-sa-domain-security
  summary_line: TLSv1.3 · DMARC
slug: daall-sa
tags:
- Company
- Data Analytics
- Government
- Saudi Arabia
- Market Research
website: https://daall.sa/
---
