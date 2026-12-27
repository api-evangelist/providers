---
access_model:
  confidence: low
  label: Enterprise
  onboarding: unknown
  pricing: enterprise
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
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 2.5
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 4
common:
- group: auth
  href: https://artifacts.apis.io/stradvision/security/stradvision-vulnerability-disclosure.yml
  title: ''
  type: Security
  url: security/stradvision-vulnerability-disclosure.yml
- group: other
  href: https://artifacts.apis.io/stradvision/hosts/stradvision-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/stradvision-hosts.yml
- group: company
  title: ''
  type: Website
  url: https://stradvision.com/_ENG/
- group: auth
  href: https://artifacts.apis.io/stradvision/security/stradvision-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/stradvision-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/stradvision/security/stradvision-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/stradvision-domain-security.yml
- group: company
  title: ''
  type: Blog
  url: https://stradvision.com/_ENG/dh_board/lists/newsroom
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://stradvision.com/_ENG/dh/policy
- group: operate
  title: ''
  type: Support
  url: https://stradvision.com/_ENG/dh/contact
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/stradvision
- group: other
  title: ''
  type: X
  url: https://x.com/stradvision
- group: company
  title: ''
  type: Careers
  url: https://stradvision.career.greetinghr.com/
coverage:
  checked: '2026-12-24'
  detail: STRADVISION ships SVNet as embedded perception software licensed to automakers and SoC partners (TI, Renesas); its rendered site has no developer/API pages, portal.stradvision.com is an internal groupware login, and the StradVision GitHub org holds only an lcov repo with no OpenAPI, AsyncAPI, GraphQL, proto or WSDL.
  evidence:
  - status: 200
    url: https://stradvision.com/_ENG/
  - status: 200
    url: https://stradvision.com/_ENG/dh/technology
  - status: 200
    url: https://portal.stradvision.com/
  - status: 200
    url: https://github.com/StradVision
  reason: no-developer-program
  state: none
created: '2026-12-22'
description: STRADVISION is a South Korean automotive AI company building deep-learning camera perception software for advanced driver assistance systems (ADAS) and autonomous driving. Its core SVNet perception network powers the FrontVision, SurroundVision and MultiVision products, which detect vehicles, pedestrians, lanes, traffic lights, signs, parking slots and curbs from vehicle camera input while running efficiently on the automaker's choice of SoC. No public developer API or developer portal is published on its website.
image: https://media.licdn.com/dms/image/v2/D560BAQGo8AnsD5t7rQ/company-logo_200_200/B56aJZSmF8IwAI-/0/1796794376816/stradvision_logo?e=2147483647&v=beta&t=SjmQsjC_rEklcUtw3SkZXkv748WpIodmW_FpFCBUKqc
layout: provider
modified: '2026-12-24'
name: STRADVISION
nav: Providers
network: true
overview: 'STRADVISION is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Automotive, Artificial Intelligence, Computer Vision, and Autonomous Driving.


  STRADVISION''s developer surface includes engineering blog, support, and 9 more developer resources.'
plans:
- name: STRADVISION Plans Pricing
  plan_count: 0
  slug: stradvision-plans-pricing
random_paper: 6
rate_limits:
- limit_count: 0
  name: STRADVISION Rate Limits
  slug: stradvision-rate-limits
score:
  band: minimal
  composite: 9.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.12
      facet: regulatory
      mean: 15.1
      score: 15.9
      weight: 0.15
    base: 9.16
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 9.28
  coverage:
    artifact_dirs: 10
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 8.5
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 7.0
    discoverability: 48.2
    operational_transparency: 9.5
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
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 15.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: STRADVISION Domain Security
  slug: stradvision-domain-security
  summary_line: TLSv1.2 · DMARC
- kind: vulnerability-disclosure
  name: STRADVISION Vulnerability Disclosure
  slug: stradvision-vulnerability-disclosure
  summary_line: no policy recorded
slug: stradvision
tags:
- Company
- Automotive
- Artificial Intelligence
- Computer Vision
- Autonomous Driving
- ADAS
- Deep Learning
website: https://stradvision.com/_ENG/
---
