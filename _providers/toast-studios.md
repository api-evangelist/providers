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
  href: https://artifacts.apis.io/toast-studios/hosts/toast-studios-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/toast-studios-hosts.yml
- group: other
  href: https://artifacts.apis.io/toast-studios/vendors/toast-studios-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/toast-studios-vendors.yml
- group: auth
  href: https://artifacts.apis.io/toast-studios/security/toast-studios-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/toast-studios-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://playtoast.com/
- group: operate
  title: ''
  type: Support
  url: https://topdog.games/support/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://topdog.games/terms-of-service/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://topdog.games/privacy-policy/
- group: other
  title: ''
  type: DataSubjectRequest
  url: https://topdog.games/support/
- group: commercial
  title: ''
  type: GlobalPrivacyControl
  url: https://topdog.games/privacy-policy/
- group: other
  title: ''
  type: AgeAssurance
  url: https://topdog.games/privacy-policy/
coverage:
  checked: '2026-12-24'
  detail: Toast Studios ships only the consumer Topdog iPhone skill-gaming app; playtoast.com redirects to the topdog.games marketing site, whose sitemap lists only home, terms, privacy, responsible-gaming and support pages, and no OpenAPI, GraphQL, MCP, llms.txt, GitHub org or package was found on its hosts.
  evidence:
  - status: 200
    url: https://playtoast.com/
  - status: 200
    url: https://topdog.games/sitemap.xml
  - status: 404
    url: https://topdog.games/llms.txt
  - status: 404
    url: https://topdog.games/developers
  reason: no-developer-program
  state: none
created: '2026-12-24'
description: Toast Studios, Inc. is a New York based game studio (17 State Street, New York) backed by Lightspeed Venture Partners. Its product is Topdog (topdog.games), a real-money, skill-based mobile gaming app for iPhone where players compete head-to-head or in tournaments in games such as 21 Hustle, Basketball Hustle, Pinfall, Tilt and 21 Royale, depositing and cashing out via Apple Pay, Visa and Mastercard. The company publishes no developer program, public API or SDK; its web presence is a consumer marketing site with support, responsible-gaming, terms and privacy pages.
image: https://topdog.games/og.png
layout: provider
modified: '2026-12-24'
name: Toast Studios
nav: Providers
network: true
overview: 'Toast Studios is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Gaming, Mobile Games, Skill Gaming, and Real Money Gaming.


  Toast Studios'' developer surface includes support and 9 more developer resources.'
random_paper: 19
score:
  band: minimal
  composite: 9.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.68
      facet: regulatory
      mean: 15.1
      score: 19.6
      weight: 0.15
    base: 9.16
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 9.84
  coverage:
    artifact_dirs: 6
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 17.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 4.7
    discoverability: 48.2
    operational_transparency: 0.0
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 19.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Toast Studios Domain Security
  slug: toast-studios-domain-security
  summary_line: TLSv1.3 · DMARC
slug: toast-studios
tags:
- Company
- Gaming
- Mobile Games
- Skill Gaming
- Real Money Gaming
- Consumer
website: https://playtoast.com/
---
