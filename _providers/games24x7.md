---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - rate-limits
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
artifact_total: 3
common:
- group: company
  title: ''
  type: Website
  url: https://www.games24x7.com/
- group: operate
  title: ''
  type: Support
  url: https://www.games24x7.com/contact
- group: company
  title: ''
  type: Blog
  url: https://www.games24x7.com/resources
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.games24x7.com/privacy-policy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.games24x7.com/terms-and-conditions
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/games24x7-opensource
- group: auth
  title: ''
  type: Compliance
  url: https://cdn.prod.website-files.com/651cf07e5bb9107daafa9310/67c94cbbfe72bfd56632e216_ISO27001-Play%20Games24x7.pdf
- group: build
  href: https://artifacts.apis.io/games24x7/packages/games24x7-packages.yml
  title: ''
  type: Packages
  url: packages/games24x7-packages.yml
- group: agent
  href: https://artifacts.apis.io/games24x7/llms/games24x7-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/games24x7-llms.txt
- group: auth
  href: https://artifacts.apis.io/games24x7/security/games24x7-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/games24x7-domain-security.yml
- group: design
  href: https://artifacts.apis.io/games24x7/conformance/games24x7-conformance.yml
  title: ''
  type: Conformance
  url: conformance/games24x7-conformance.yml
- group: commercial
  href: https://artifacts.apis.io/games24x7/plans/games24x7-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/games24x7-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/games24x7/rate-limits/games24x7-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/games24x7-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/games24x7/terms/games24x7-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/games24x7-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/games24x7/privacy/games24x7-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/games24x7-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/games24x7/eligibility/games24x7-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/games24x7-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/games24x7/ai-preferences/games24x7-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/games24x7-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/games24x7/data-license/games24x7-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/games24x7-data-license.yml
coverage:
  checked: '2026-08-16'
  detail: Games24x7 is a business-to-consumer skill-gaming operator whose entire product surface is the RummyCircle, My11Circle and Wowzy apps; its published sitemap has no developer, API or pricing page, /developers and /api both 404, and 30 contract-discovery probes across games24x7.com, rummycircle.com and my11circle.com returned 404 on every path.
  evidence:
  - status: 200
    url: https://www.games24x7.com/sitemap.xml
  - status: 404
    url: https://www.games24x7.com/developers
  - status: 404
    url: https://www.games24x7.com/api
  - status: 404
    url: https://www.games24x7.com/openapi.json
  - status: 404
    url: https://www.games24x7.com/.well-known/agent-card.json
  - status: 404
    url: https://www.rummycircle.com/.well-known/agent-card.json
  - status: 404
    url: https://www.my11circle.com/openapi.json
  - status: 404
    url: https://www.games24x7.com/llms.txt
  reason: no-developer-program
  state: none
created: '2026-08-16'
description: Games24x7 is a Mumbai-headquartered Indian online skill-gaming company founded in 2006 by Bhavin Pandya and Trivikraman Thampy, operating consumer real-money and casual gaming platforms rather than a developer API business. Its portfolio spans RummyCircle (online rummy), My11Circle (fantasy cricket, football, kabaddi and ludo) and Wowzy (a three-dice ludo variant), backed by Tiger Global, The Raine Group and Malabar Investment. The company publishes engineering writing on distributed systems, Cassandra, Amazon Aurora, ksqlDB and React Native through its Resources section, runs the TechXpedite accelerator, and maintains a small public GitHub organization (games24x7-opensource) plus one first-party npm package for AI-assisted Appium test automation. As of August 2026 it publishes no developer portal, no API documentation, no machine-readable specification, and no partner or affiliate API of its own.
image: https://cdn.prod.website-files.com/651cf07e5bb9107daafa9310/651cf8a23d4234857765a701_Webclip.png
layout: provider
modified: '2026-08-16'
name: Games24x7
nav: Providers
network: true
overview: 'Games24x7 is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Gaming, Online Gaming, Skill Gaming, and Fantasy Sports.


  Games24x7''s developer surface includes support, engineering blog, and 16 more developer resources.'
plans:
- name: Games24x7 Plans Pricing
  plan_count: 0
  slug: games24x7-plans-pricing
random_paper: 2
rate_limits:
- limit_count: 0
  name: Games24x7 Rate Limits
  slug: games24x7-rate-limits
score:
  band: emerging
  composite: 17.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.74
      facet: regulatory
      mean: 15.1
      score: 20.0
      weight: 0.15
    base: 16.69
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 17.42
  coverage:
    artifact_dirs: 16
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 38.3
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 7.0
    discoverability: 48.2
    operational_transparency: 4.8
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - india
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - india-south-asia
  previous_composite: 17.4
  provenance:
    conformance: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 20.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/games24x7/games24x7-2026-09-02T145548.png
security:
- kind: domain-security
  name: Games24x7 Domain Security
  slug: games24x7-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: games24x7
tags:
- Company
- Gaming
- Online Gaming
- Skill Gaming
- Fantasy Sports
- Real Money Gaming
- Consumer Applications
- Entertainment
- Mobile Games
- India
website: https://www.games24x7.com/
---
