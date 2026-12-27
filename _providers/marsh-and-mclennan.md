---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - security
  - '{''url'': ''https://www.mmc.com'', ''status'': 301, ''note'': ''declared website redirects to https://www.marsh.com/en/home.html — a different registrable domain (mmc.com -> marsh.com), possible rename or acquisition (probed 2026-09-03, roadmap#169)''}'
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
  href: https://artifacts.apis.io/marsh-and-mclennan/hosts/marsh-and-mclennan-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/marsh-and-mclennan-hosts.yml
- group: other
  href: https://artifacts.apis.io/marsh-and-mclennan/vendors/marsh-and-mclennan-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/marsh-and-mclennan-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.marsh.com/en/terms-of-use-location.html
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.marsh.com/en/privacy-policies.html
- group: company
  title: ''
  type: Newsroom
  url: https://www.marsh.com/jp/ja/about/media/marsh_soken.html
- group: other
  title: ''
  type: Leadership
  url: https://www.marsh.com/tw/zh/about/leadership/alan-cheah.html
- group: company
  title: ''
  type: Blog
  url: https://careers.marsh.com/global/en/blog
- group: docs
  title: ''
  type: Documentation
  url: https://docs.mmc.com/
- group: auth
  href: https://artifacts.apis.io/marsh-and-mclennan/security/marsh-and-mclennan-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/marsh-and-mclennan-domain-security.yml
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/MarshMcLennan
- group: company
  title: ''
  type: Website
  url: https://www.marsh.com/en/home.html
coverage:
  checked: '2026-12-23'
  detail: Documentation pages require login and provide no machine-readable API specifications.
  evidence:
  - status: 200
    url: https://docs.mmc.com/login.action
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-03-21'
description: Marsh & McLennan Companies is a global professional services firm offering clients advice and solutions in risk, strategy, and people through Marsh, Guy Carpenter, Mercer, and Oliver Wyman. The firm does not currently publish a public developer portal or self-service APIs; data exchange with clients is conducted through engagement-specific integrations.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/marsh-and-mclennan.png
layout: provider
modified: '2026-04-28'
name: Marsh & McLennan
nav: Providers
network: true
overview: 'Marsh & McLennan is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Fortune 500, Insurance, Risk Management, Consulting, and Professional Services.


  Marsh & McLennan''s developer surface includes engineering blog, documentation, and 9 more developer resources.'
press:
- date: ''
  title: Search
  url: https://www.corporate.marsh.com/search.html
- date: ''
  title: 'AI in Insurance: Changing the Industry | MMA'
  url: https://www.marshmma.com/us/mma/ai-in-insurance.html
- date: ''
  title: Marsh McLennan launches AI tool
  url: https://www.captiveinternational.com/news/marsh-mclennan-launches-ai-tool
- date: ''
  title: Marsh Global
  url: https://www.facebook.com/MarshGlobal1/posts/new-release-today-marsh-announced-the-launch-of-risk-companion-the-next-iteratio/1420657280100474/
- date: ''
  title: 'Marsh & McLennan''s''s Glaser: Artificial Intelligence Should ...'
  url: https://www.ambest.com/v.asp?v=dglaser218
random_paper: 20
score:
  band: minimal
  composite: 10.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.89
      facet: regulatory
      mean: 16.6
      score: 10.7
      weight: 0.15
    base: 11.52
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 10.64
  coverage:
    artifact_dirs: 12
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 7.2
  facets:
    access_clarity: 17.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 11.6
    discoverability: 51.8
    operational_transparency: 4.8
  previous_composite: 3.4
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: tags
    regime: Insurance
    regime_id: insurance
    score: 10.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: rising
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Marsh & McLennan Domain Security
  slug: marsh-and-mclennan-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
slug: marsh-and-mclennan
tags:
- Fortune 500
- Insurance
- Risk Management
- Consulting
- Professional Services
website: https://www.marsh.com/en/home.html
---
