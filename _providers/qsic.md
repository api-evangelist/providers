---
access_model:
  confidence: low
  label: Requires approval
  onboarding: approval
  pricing: unknown
  public: false
  source:
  - plans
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
artifact_total: 4
common:
- group: auth
  href: https://artifacts.apis.io/qsic/security/qsic-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/qsic-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.getqsic.com/
- group: company
  title: ''
  type: About
  url: https://www.getqsic.com/about-us
- group: company
  title: ''
  type: Blog
  url: https://www.getqsic.com/blog
- group: operate
  title: ''
  type: Support
  url: https://www.getqsic.com/contact
- group: operate
  title: ''
  type: HelpCenter
  url: https://www.getqsic.com/faqs
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.getqsic.com/terms-conditions
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.getqsic.com/privacy-policy-26
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/getqsic
- group: operate
  title: ''
  type: StatusPage
  url: https://status.getqsic.com/
- group: auth
  title: ''
  type: TrustCenter
  url: https://trust.getqsic.com/
- group: design
  href: https://artifacts.apis.io/qsic/lifecycle/qsic-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/qsic-lifecycle.yml
- group: agent
  href: https://artifacts.apis.io/qsic/llms/qsic-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/qsic-llms.txt
- group: commercial
  href: https://artifacts.apis.io/qsic/plans/qsic-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/qsic-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/qsic/rate-limits/qsic-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/qsic-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/qsic/terms/qsic-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/qsic-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/qsic/privacy/qsic-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/qsic-privacy-policy.yml
- group: commercial
  href: https://artifacts.apis.io/qsic/data-license/qsic-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/qsic-data-license.yml
coverage:
  checked: '2026-08-26'
  detail: 'Qsic sells a managed in-store audio and retail media service, not a developer product: the Webflow marketing site has no developer, docs or API route (/developers, /docs and /api all 404), no docs or developer subdomain resolves, and the one live API host, api.getqsic.com, is the product''s own undocumented backend that answers anonymous requests with a bare JSON error envelope.'
  evidence:
  - status: 404
    url: https://www.getqsic.com/developers
  - status: 404
    url: https://www.getqsic.com/docs
  - status: 404
    url: https://api.getqsic.com/openapi.json
  - status: 200
    url: https://api.getqsic.com/health
  - status: 404
    url: https://www.getqsic.com/llms.txt
  - status: 404
    url: https://www.getqsic.com/.well-known/agent-card.json
  reason: no-developer-program
  state: none
created: '2026-08-26'
description: Qsic (styled QSIC) is an Australian-founded, AI-driven in-store audio and retail media platform, headquartered in Melbourne with a North American office in Dallas, Texas. The platform blends curated music, targeted audio advertising and store-level intelligence, deploying either over a retailer's existing speaker infrastructure or over premium smart speakers, and adapting playback to ambient conditions, dayparts and shopper behaviour. Qsic sells three connected products — In-Store Audio, Ads and Intelligence — and positions the combination as a way to turn physical stores into measurable retail media networks with store-level performance reporting and demand-side platform integration. Publicly reported deployments include 7-Eleven ("Gulp Radio"), Dollar General, Coles Liquor and Mecca. Qsic runs a live JSON API host at api.getqsic.com and a Vanta-hosted trust center, but publishes no public developer portal, API reference or machine-readable specification as of this profile.
image: https://cdn.prod.website-files.com/67dd6fe7bd7e331b5970b9a2/67e163850b12009683e71450_Webclip.png
layout: provider
modified: '2026-08-26'
name: Qsic
nav: Providers
network: true
overview: 'Qsic is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Retail Media, In-Store Audio, Advertising, and Audio.


  Qsic''s developer surface includes engineering blog, support, and 16 more developer resources.'
plans:
- name: Qsic Plans Pricing
  plan_count: 0
  slug: qsic-plans-pricing
random_paper: 32
rate_limits:
- limit_count: 0
  name: Qsic Rate Limits
  slug: qsic-rate-limits
score:
  band: emerging
  composite: 13.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.83
      facet: regulatory
      mean: 15.1
      score: 9.6
      weight: 0.15
    base: 13.93
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 13.11
  coverage:
    artifact_dirs: 15
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 27.7
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 7.0
    discoverability: 48.2
    operational_transparency: 16.7
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - australia
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - anz
  previous_composite: 13.1
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 9.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/qsic/qsic-2026-09-02T152542.png
security:
- kind: domain-security
  name: Qsic Domain Security
  slug: qsic-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: trust-center
  name: Qsic Trust Center
  slug: qsic-trust-center
  summary_line: trust center published
slug: qsic
tags:
- Company
- Retail Media
- In-Store Audio
- Advertising
- Audio
- Retail
- Music
- Media
- Marketing
- AdTech
website: https://www.getqsic.com/
---
