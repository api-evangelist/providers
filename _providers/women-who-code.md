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
  href: https://artifacts.apis.io/women-who-code/hosts/women-who-code-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/women-who-code-hosts.yml
- group: auth
  href: https://artifacts.apis.io/women-who-code/security/women-who-code-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/women-who-code-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://womenwhocode.com/
- group: company
  title: ''
  type: About
  url: https://womenwhocode.com/about/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://womenwhocode.com/tos/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://womenwhocode.com/privacy-policy/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/WomenWhoCode
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/women-who-code/
- group: learn
  title: ''
  type: YouTube
  url: https://www.youtube.com/@WomenWhoCode
coverage:
  checked: '2026-12-24'
  detail: Women Who Code is a nonprofit community brand (closed April 2024, now a TechFutures event brand running the WomenWhoCode Summit); womenwhocode.com is a summit marketing site behind a SiteGround captcha, with no docs host, no contract on api.womenwhocode.com, and only archived workshop repos in github.com/WomenWhoCode.
  evidence:
  - status: 202
    url: https://womenwhocode.com/
  - status: 202
    url: https://womenwhocode.com/about/
  - status: 520
    url: https://www.womenwhocode.com/
  - status: 200
    url: https://api.github.com/orgs/WomenWhoCode/repos
  reason: not-a-software-company
  state: none
created: '2026-12-24'
description: Women Who Code (WWCode) is a global 501(c)(3) nonprofit founded in 2011 to advance women in technology careers, which grew into a worldwide community of technologists delivering community-led technical trainings and scholarships. It closed in April 2024 due to funding challenges; the brand is now part of TechFutures' family of brands and runs the WomenWhoCode Summit, an in-person leadership and applied-AI event. It publishes no public API, SDK or developer program.
layout: provider
modified: '2026-12-24'
name: Women Who Code
nav: Providers
network: true
overview: 'Women Who Code is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Non-Profit, Women In Technology, Community, and Event.


  Women Who Code''s developer surface includes YouTube channel and 8 more developer resources.'
random_paper: 25
score:
  band: minimal
  composite: 7.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.32
      facet: regulatory
      mean: 18.4
      score: 9.6
      weight: 0.15
    base: 8.48
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 7.16
  coverage:
    artifact_dirs: 5
    catalog_earned: 25.0
    catalog_earned_first_party: 0.0
    catalog_gap: 90.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 17.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 44.6
    operational_transparency: 4.8
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Education & Research
    regime_id: education
    score: 9.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Women Who Code Domain Security
  slug: women-who-code-domain-security
  summary_line: TLSv1.3 · DMARC
slug: women-who-code
tags:
- Company
- Non-Profit
- Women In Technology
- Community
- Event
- Education
- Diversity
website: https://womenwhocode.com/
---
