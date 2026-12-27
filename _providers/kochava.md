---
access_model:
  confidence: low
  label: Freemium
  onboarding: unknown
  pricing: freemium
  public: false
  source:
  - plans
  - security
  trial: false
  try_now: false
agent_readiness:
  band: human-only
  dimensions:
    agent_card: false
    agent_skills: documented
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
  score: 1.3
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Kochava provides measurement and attribution APIs documented at their support site.
  name: Kochava API
  slug: kochava-api
artifact_total: 3
common:
- group: start
  title: ''
  type: DeveloperPortal
  url: https://support.kochava.com/article-categories/developers/
- group: commercial
  href: https://artifacts.apis.io/kochava/plans/kochava-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/kochava-plans-pricing.yml
- group: agent
  href: https://artifacts.apis.io/kochava/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: agent
  href: https://artifacts.apis.io/kochava/llms/kochava-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/kochava-llms.txt
- group: other
  href: https://artifacts.apis.io/kochava/hosts/kochava-hosts.yml
  title: ''
  type: Hosts
  url: hosts/kochava-hosts.yml
- group: build
  href: https://artifacts.apis.io/kochava/packages/kochava-packages.yml
  title: ''
  type: SDKs
  url: packages/kochava-packages.yml
- group: build
  href: https://artifacts.apis.io/kochava/packages/kochava-packages.yml
  title: ''
  type: Packages
  url: packages/kochava-packages.yml
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.kochava.com/blog/privacy-enhancing-technologies-pets-and-the-future-of-advertising-measurement/
- group: company
  title: ''
  type: Newsroom
  url: https://www.kochava.com/category/press/?int-link=menu-press
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/Kochava
- group: auth
  href: https://artifacts.apis.io/kochava/security/kochava-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/kochava-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.kochava.com
- group: docs
  title: ''
  type: Documentation
  url: https://support.kochava.com/
- group: docs
  title: ''
  type: APIReference
  url: https://support.kochava.com/api/
- group: start
  title: ''
  type: GettingStarted
  url: https://www.kochava.com/getting-started
- group: operate
  title: ''
  type: Support
  url: https://support.kochava.com/
- group: company
  title: ''
  type: Blog
  url: https://www.kochava.com/blog
coverage:
  checked: '2026-12-05'
  detail: Support site lists API reference but no OpenAPI/AsyncAPI/GraphQL spec is publicly available.
  evidence:
  - status: 400
    url: https://api.kochava.com/openapi.json
  - status: 404
    url: https://www.kochava.com/openapi.json
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-12-05'
description: Kochava provides an omnichannel measurement platform for advertisers and publishers, offering solutions such as mobile app analytics, attribution, marketing mix modeling, connected TV measurement, fraud prevention, and deep linking. Their services enable marketers to unify data across channels, optimize campaigns, and gain actionable insights into performance and ROI.
image: https://s34035.pcdn.co/wp-content/uploads/2024/09/KOCHAVA-Social-v1.jpg
layout: provider
modified: '2026-12-05'
name: Kochava
nav: Providers
network: true
overview: 'Kochava is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Advertising, Analytics, Marketing, Attribution, and Mobile.


  Kochava''s developer surface includes documentation, API reference, getting-started guide, support, engineering blog, and 12 more developer resources.'
plans:
- name: Kochava Plans Pricing
  plan_count: 7
  slug: kochava-plans-pricing
random_paper: 13
score:
  band: emerging
  composite: 24.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.55
      facet: regulatory
      mean: 15.1
      score: 4.8
      weight: 0.15
    base: 25.51
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 23.97
  coverage:
    artifact_dirs: 14
    catalog_earned: 44.0
    catalog_earned_first_party: 12.0
    catalog_gap: 71.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 34.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 57.4
    discoverability: 66.1
    operational_transparency: 4.8
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 24.0
  provenance:
    mcp: derived
    skills: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 4.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/kochava/kochava-2026-12-08T223201.png
security:
- kind: domain-security
  name: Kochava Domain Security
  slug: kochava-domain-security
  summary_line: TLSv1.3 · DMARC
slug: kochava
tags:
- Advertising
- Analytics
- Marketing
- Attribution
- Mobile
website: https://www.kochava.com
---
