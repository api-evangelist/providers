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
- description: Farmnote provides a platform connecting farmers with service providers; API details are not publicly documented.
  name: Farmnote API
  slug: farmnote-api
artifact_total: 2
common:
- group: other
  href: https://artifacts.apis.io/farmnote/hosts/farmnote-hosts.yml
  title: ''
  type: Hosts
  url: hosts/farmnote-hosts.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://farmnote.jp/terms
- group: start
  title: ''
  type: SignUp
  url: https://farmnote.jp/signup
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://farmnote.jp/privacy
- group: company
  title: ''
  type: Newsroom
  url: https://farmnote.jp/info/news
- group: auth
  href: https://artifacts.apis.io/farmnote/security/farmnote-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/farmnote-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://farmnote.jp
coverage:
  checked: '2026-12-01'
  detail: Farmnote's website provides no developer portal or API documentation, only marketing pages.
  evidence:
  - status: 200
    url: https://farmnote.jp
  reason: no-developer-program
  state: none
created: '2026-12-01'
description: Farmnote provides a platform that connects farmers with agricultural service providers, enabling streamlined communication, data sharing, and transaction management. The service aims to improve farm productivity by offering tools for crop monitoring, resource allocation, and market access, while also supporting service providers in reaching a broader client base. This description reflects the company’s publicly stated mission and offerings as found on its official website and marketing materials.
image: https://farmnote.jp/wp_sys/wp-content/themes/fn/common/img/favicons/ogimage_top.png
layout: provider
modified: '2026-12-01'
name: Farmnote
nav: Providers
network: true
overview: 'Farmnote is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Agriculture, Farm Management, Software-as-a-Service, Data Platform, and Japanese.


  Farmnote''s developer surface includes signup flow and 6 more developer resources.'
random_paper: 20
score:
  band: minimal
  composite: 10.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.99
      facet: regulatory
      mean: 15.1
      score: 8.5
      weight: 0.15
    base: 11.43
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 10.44
  coverage:
    artifact_dirs: 8
    catalog_earned: 32.0
    catalog_earned_first_party: 0.0
    catalog_gap: 83.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 27.7
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 58.9
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 10.4
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 8.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Farmnote Domain Security
  slug: farmnote-domain-security
  summary_line: TLSv1.3 · DMARC
slug: farmnote
tags:
- Agriculture
- Farm Management
- Software-as-a-Service
- Data Platform
- Japanese
website: https://farmnote.jp
---
