---
access_model:
  confidence: low
  gated: private
  gated_source:
  - x-api-posture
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
- group: company
  title: ''
  type: Website
  url: https://www.ansr.com
- group: company
  title: ''
  type: Blog
  url: https://ansr.com/blog/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://ansr.com/privacy-policy/
- group: operate
  title: ''
  type: Support
  url: https://ansr.com/contact-us/
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/ansr-global/
- group: company
  title: ''
  type: Twitter
  url: https://x.com/ansrglobal/
- group: agent
  href: https://artifacts.apis.io/ansr/llms/ansr-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/ansr-llms.txt
- group: auth
  href: https://artifacts.apis.io/ansr/security/ansr-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/ansr-domain-security.yml
- group: other
  href: https://artifacts.apis.io/ansr/privacy/ansr-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/ansr-privacy-policy.yml
created: '2026-07-17'
description: 'ANSR Global is a workforce and operations company that helps enterprises build, manage, and scale Global Capability Centers (GCCs) — captive technology and shared-services hubs, most often in India and other emerging markets. Its end-to-end offering spans four areas: Talent Solutions (AI-driven recruiting, sourcing, onboarding, and talent management), Workspace (managed, customized office space and workplace strategy), Business Operations (payroll, HR, employer-of-record, compliance, legal, and finance/tax), and Research & Advisory (organizational design, capability planning, and market intelligence). ANSR engages clients through Global Capability Center subscriptions, Build-Operate-Transfer arrangements, and Managed Teams, and operates a proprietary workforce platform, 1Wrk. The company reports 20+ years of operations, 210+ global centers established, 225,000+ professionals hired, and 14M+ square feet of managed workspace. ANSR is a portfolio company of Accel. It is a business-services
  provider and does not publish a public API, developer portal, or developer documentation; this profile captures its public web surface and web-domain security posture.'
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/ansr.png
layout: provider
modified: '2026-07-17'
name: ANSR
nav: Providers
network: true
overview: 'ANSR is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Enterprise, Global Capability Centers, Workforce, and Talent.


  ANSR''s developer surface includes engineering blog, support, and 7 more developer resources.'
random_paper: 36
score:
  band: minimal
  composite: 7.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.94
      facet: regulatory
      mean: 18.8
      score: 5.9
      weight: 0.15
    base: 9.5
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 7.57
  coverage:
    artifact_dirs: 8
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 12.8
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 7.0
    discoverability: 55.4
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - india
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - india-south-asia
  previous_composite: 7.6
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Employment & Payroll
    regime_id: employment_payroll
    score: 5.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/ansr/ansr-2026-07-25T200319.png
security:
- kind: domain-security
  name: ANSR Domain Security
  slug: ansr-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: ansr
tags:
- Company
- Enterprise
- Global Capability Centers
- Workforce
- Talent
- Business Operations
- Employer of Record
- Offshoring
- India
website: https://www.ansr.com
---
