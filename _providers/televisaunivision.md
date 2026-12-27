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
- group: other
  href: https://artifacts.apis.io/televisaunivision/hosts/televisaunivision-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/televisaunivision-hosts.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://corporate.televisaunivision.com/terms-of-use/
- group: start
  title: ''
  type: SignUp
  url: https://corporate.televisaunivision.com/press/2017/07/11/registering-year-year-audience-gains-unimas-attracted-total-viewers-2-adults-18-49-adults-18-34/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://corporate.televisaunivision.com/privacy-notice/
- group: company
  title: ''
  type: Newsroom
  url: https://corporate.televisaunivision.com/newsroom/
- group: other
  title: ''
  type: Leadership
  url: https://corporate.televisaunivision.com/our-company/leadership/
- group: company
  title: ''
  type: Blog
  url: https://corporate.televisaunivision.com/blog/2017/09/20/uefa/
- group: docs
  title: ''
  type: Documentation
  url: https://help.televisaunivision.com/
- group: auth
  href: https://artifacts.apis.io/televisaunivision/security/televisaunivision-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/televisaunivision-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://corporate.televisaunivision.com
coverage:
  checked: '2026-12-23'
  detail: TelevisaUnivision is a media and broadcasting company with no public developer API.
  evidence:
  - status: 200
    url: https://corporate.televisaunivision.com
  reason: not-a-software-company
  state: none
created: '2026-12-23'
description: TelevisaUnivision is a leading global Spanish‑language content and media company that creates, distributes, and monetizes premium television, digital, and streaming experiences. It operates a portfolio of broadcast and cable networks, digital platforms, and advertising solutions, serving Hispanic audiences worldwide. The company focuses on innovative ad formats, audience insights, and cross‑platform storytelling to connect brands with consumers across multiple languages and markets. TelevisaUnivision combines traditional broadcasting with cutting‑edge digital services to deliver culturally relevant content and advertising solutions.
image: https://corporate.televisaunivision.com/wp-content/uploads/sites/5/2022/01/televisaunivision-share.png
layout: provider
modified: '2026-12-23'
name: Televisaunivision
nav: Providers
network: true
overview: 'Televisaunivision is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Media, Broadcasting, Advertising, and Spanish Language.


  Televisaunivision''s developer surface includes signup flow, engineering blog, documentation, and 7 more developer resources.'
random_paper: 17
score:
  band: emerging
  composite: 12.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.66
      facet: regulatory
      mean: 15.1
      score: 10.7
      weight: 0.15
    base: 13.04
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 12.38
  coverage:
    artifact_dirs: 7
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 27.7
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 11.6
    discoverability: 51.8
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 10.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Televisaunivision Domain Security
  slug: televisaunivision-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: televisaunivision
tags:
- Company
- Media
- Broadcasting
- Advertising
- Spanish Language
website: https://corporate.televisaunivision.com
---
