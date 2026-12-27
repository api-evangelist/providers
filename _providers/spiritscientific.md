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
- group: agent
  href: https://artifacts.apis.io/spiritscientific/llms/spiritscientific-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/spiritscientific-llms.txt
- group: other
  href: https://artifacts.apis.io/spiritscientific/hosts/spiritscientific-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/spiritscientific-hosts.yml
- group: auth
  href: https://artifacts.apis.io/spiritscientific/security/spiritscientific-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/spiritscientific-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.sslab.com/en/home/
- group: company
  title: ''
  type: Blog
  url: https://www.sslab.com/en/news/
- group: operate
  title: ''
  type: Support
  url: https://www.sslab.com/en/about/contact/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.sslab.com/en/terms/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.sslab.com/en/privacy-policy/
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/spirit-scientific/
coverage:
  checked: '2026-12-24'
  detail: Spirit Scientific's WordPress site www.sslab.com (platelet lyophilization biotech) links no API, developer docs or portal, and no OpenAPI/AsyncAPI/GraphQL/MCP contract answered on sslab.com, www.sslab.com or api.sslab.com.
  evidence:
  - status: 200
    url: https://www.sslab.com/en/home/
  - status: 200
    url: https://sslab.com
  reason: no-developer-program
  state: none
created: '2026-12-22'
description: Spirit Scientific Co., Ltd. (思必瑞特生技股份有限公司, SSLab) is a Taiwanese biotechnology company headquartered in Xizhi, New Taipei City, specializing in platelet lyophilization (PLT) technology. It offers personalized freeze-dried platelet preparation services (PLT, PLT Hydraglow, PLTgel, PLT-AE), the R3DN bio-material product, Biofoundry CDMO services and laboratory consulting, works with partner clinics in orthopedics, dermatology, gynecology and urology, and operates a Japanese subsidiary, Spirit Scientific Japan. No public developer API was observed on its website.
image: https://www.sslab.com/wp-content/uploads/logo.svg
layout: provider
modified: '2026-12-24'
name: Spirit Scientific
nav: Providers
network: true
overview: 'Spirit Scientific is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Biotechnology, Healthcare, Platelet Lyophilization, and Regenerative Medicine.


  Spirit Scientific''s developer surface includes engineering blog, support, and 7 more developer resources.'
random_paper: 4
score:
  band: minimal
  composite: 9.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.64
      facet: regulatory
      mean: 12.1
      score: 7.8
      weight: 0.15
    base: 10.34
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 9.7
  coverage:
    artifact_dirs: 9
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 17.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 7.0
    discoverability: 55.4
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 7.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Spirit Scientific Domain Security
  slug: spiritscientific-domain-security
  summary_line: TLSv1.3 · HSTS
slug: spiritscientific
tags:
- Company
- Biotechnology
- Healthcare
- Platelet Lyophilization
- Regenerative Medicine
- CDMO
- Taiwan
website: https://www.sslab.com/en/home/
---
