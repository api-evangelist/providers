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
  href: https://artifacts.apis.io/agape/hosts/agape-hosts.yml
  title: ''
  type: Hosts
  url: hosts/agape-hosts.yml
- group: other
  href: https://artifacts.apis.io/agape/vendors/agape-vendors.yml
  title: ''
  type: Vendors
  url: vendors/agape-vendors.yml
- group: auth
  href: https://artifacts.apis.io/agape/security/agape-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/agape-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.getdailyagape.com
- group: company
  title: ''
  type: Blog
  url: https://www.getdailyagape.com/blog
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://agapewellness.notion.site/Privacy-Policy-c274c99931924229a4540039abf1516d?pvs=4
- group: commercial
  title: ''
  type: TermsOfService
  url: https://agapewellness.notion.site/Terms-of-Service-a4b484b242a843d2934b2b2ded7d9145?pvs=4
coverage:
  detail: the company publishes no developer documentation host and no machine-readable contract on its own domain
  evidence:
  - status: 200
    url: https://www.getdailyagape.com
  reason: no-developer-program
  state: none
created: '2026-12-06'
description: Agapé provides a relationship wellness app that delivers daily personalized questions to couples, encouraging meaningful conversations and deeper connections. Users receive a new prompt each day, can earn points toward rewards, and access resources to strengthen their relationship. The platform is available via web and mobile apps for iOS and Android, and emphasizes privacy and user-friendly design.
image: https://cdn.prod.website-files.com/5e6126c70168605e1f969bac/5fcfad3cae94037ae8efcf4f_Open%20Graph%20(1).png
layout: provider
modified: '2026-12-06'
name: Agapé
nav: Providers
network: true
overview: 'Agapé is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Relationship, Wellness, Couples, and Mobile.


  Agapé''s developer surface includes engineering blog and 6 more developer resources.'
random_paper: 30
score:
  band: minimal
  composite: 7.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.99
      facet: regulatory
      mean: 15.1
      score: 8.5
      weight: 0.15
    base: 8.68
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 7.69
  coverage:
    artifact_dirs: 9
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
    developer_ergonomics: 2.3
    discoverability: 48.2
    operational_transparency: 0.0
  previous_composite: 7.7
  provenance:
    mcp: derived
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
screenshot: https://apis.io/screenshots/agape/agape-2026-12-08T091513.png
security:
- kind: domain-security
  name: Agapé Domain Security
  slug: agape-domain-security
  summary_line: TLSv1.3 · DMARC
slug: agape
tags:
- Company
- Relationship
- Wellness
- Couples
- Mobile
- App
website: https://www.getdailyagape.com
---
