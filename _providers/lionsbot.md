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
  href: https://artifacts.apis.io/lionsbot/llms/lionsbot-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/lionsbot-llms.txt
- group: other
  href: https://artifacts.apis.io/lionsbot/hosts/lionsbot-hosts.yml
  title: ''
  type: Hosts
  url: hosts/lionsbot-hosts.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.lionsbot.com/terms-of-use
- group: operate
  title: ''
  type: Support
  url: https://www.lionsbot.com/support
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.lionsbot.com/privacy-policy
- group: company
  title: ''
  type: Newsroom
  url: https://www.lionsbot.com/news
- group: docs
  title: ''
  type: Documentation
  url: https://www.lionsbot.com/guides/sweeper-vs-scrubber-vs-vacuum
- group: auth
  href: https://artifacts.apis.io/lionsbot/security/lionsbot-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/lionsbot-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.lionsbot.com
coverage:
  checked: '2026-12-06'
  detail: Attempted to fetch OpenAPI spec at https://api.lionsbot.com/openapi.json but received only a 302 redirect with no spec content.
  evidence:
  - status: 302
    url: https://api.lionsbot.com/openapi.json
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-12-05'
description: Lionsbot designs and manufactures autonomous commercial cleaning robots for a variety of industries, including airports, healthcare, hospitality, manufacturing, offices, retail, and warehousing. Based in Singapore, the company provides AI‑driven floor‑cleaning solutions that improve efficiency and reduce labor costs for facility managers and cleaning contractors. Their product line includes the S3 Sweeper, R5 Scrubber, R3 Scrub Pro, and R3 Vac vacuum robots, each equipped with advanced navigation and remote monitoring capabilities.
image: https://www.lionsbot.com/media/share-image/3ce0-md927e-og-s3-card.jpg
layout: provider
modified: '2026-12-05'
name: Lionsbot
nav: Providers
network: true
overview: 'Lionsbot is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Robotics, Automation, Cleaning, and Singapore.


  Lionsbot''s developer surface includes support, documentation, and 7 more developer resources.'
random_paper: 34
score:
  band: emerging
  composite: 11.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.66
      facet: regulatory
      mean: 15.1
      score: 10.7
      weight: 0.15
    base: 11.91
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 11.25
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
    developer_ergonomics: 14.0
    discoverability: 57.1
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - singapore
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - southeast-asia
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 11.3
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 10.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/lionsbot/lionsbot-2026-12-08T224901.png
security:
- kind: domain-security
  name: Lionsbot Domain Security
  slug: lionsbot-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: lionsbot
tags:
- Company
- Robotics
- Automation
- Cleaning
- Singapore
website: https://www.lionsbot.com
---
