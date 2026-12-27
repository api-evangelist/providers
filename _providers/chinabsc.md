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
  href: https://artifacts.apis.io/chinabsc/security/chinabsc-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/chinabsc-domain-security.yml
- group: agent
  href: https://artifacts.apis.io/chinabsc/llms/chinabsc-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/chinabsc-llms.txt
- group: company
  title: ''
  type: Website
  url: https://www.bsc1.cn/BSCTelmed/frontend/index
- group: start
  title: ''
  type: Login
  url: https://www.bsc1.cn/BSCManage/manage/system/toIndex
- group: company
  title: ''
  type: Blog
  url: https://www.bsc1.cn/BSCTelmed/frontend/news/news2?colid=CCE08408038E46A2A3C52A16140FA7DA
created: '2026-07-17'
description: Beijing Lanweitong Technology Co., Ltd. (北京蓝卫通科技有限公司), branded BSC, operates one of China's longest-running telemedicine networks — the 蓝卫通远程医学服务平台 (Lanweitong Remote Medical Service Platform). Founded in 1998 and headquartered in Beijing, the company connects thousands of member hospitals and clinics to specialist physicians at Grade-A tertiary hospitals for remote consultation (远程会诊), remote outpatient clinics, multidisciplinary MDT consultations, remote imaging and DICOM cloud reading, remote ECG, remote pathology, remote ultrasound, remote ward rounds, and continuing medical education. The platform is delivered as hospital-facing web applications (BSCTelmed, DicomCloud, BSCEcg, BSCUltrasound, BSCEdu) plus a mobile app, and is sold to health systems and medical alliances (医联体) rather than exposed as a public developer API. The company reports 19 patents and 199 software copyrights and has been recognized as a national-level "little giant" specialized enterprise. It was surfaced
  in the API Evangelist network as a Qiming Venture Partners portfolio company. Its original domain chinabsc.com is still registered but no longer resolves; the live platform runs on bsc1.cn / bscm.cn.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/chinabsc.png
layout: provider
modified: '2026-07-20'
name: Beijing Lanweitong Technology (蓝卫通 / BSC)
nav: Providers
network: true
overview: 'Beijing Lanweitong Technology (蓝卫通 / BSC) is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Healthcare, Telehealth, Remote Consultation, and Medical Imaging.


  Beijing Lanweitong Technology (蓝卫通 / BSC)''s developer surface includes engineering blog and 4 more developer resources.'
random_paper: 27
score:
  band: minimal
  composite: 6.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.82
      facet: regulatory
      mean: 12.1
      score: 0.0
      weight: 0.15
    base: 8.12
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 6.31
  coverage:
    artifact_dirs: 6
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 10.6
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 2.3
    discoverability: 55.4
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - china
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - greater-china
  previous_composite: 6.3
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 0.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/chinabsc/chinabsc-2026-07-25T205230.png
security:
- kind: domain-security
  name: Beijing Lanweitong Technology (蓝卫通 / BSC) Domain Security
  slug: chinabsc-domain-security
  summary_line: TLSv1.3
slug: chinabsc
tags:
- Company
- Healthcare
- Telehealth
- Remote Consultation
- Medical Imaging
- DICOM
- Hospitals
- China
website: https://www.bsc1.cn/BSCTelmed/frontend/index
---
