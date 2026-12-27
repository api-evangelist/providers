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
artifact_total: 2
common:
- group: company
  title: ''
  type: Website
  url: https://instaagent.com/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://instaagent.com/terms-and-condition
- group: other
  href: https://artifacts.apis.io/instaagent/well-known/instaagent-robots.txt
  title: ''
  type: ContentSignal
  url: well-known/instaagent-robots.txt
- group: auth
  href: https://artifacts.apis.io/instaagent/security/instaagent-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/instaagent-domain-security.yml
- group: agent
  href: https://artifacts.apis.io/instaagent/llms/instaagent-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/instaagent-llms.txt
- group: commercial
  href: https://artifacts.apis.io/instaagent/plans/instaagent-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/instaagent-plans-pricing.yml
- group: operate
  title: ''
  type: Contact
  url: https://instaagent.com/#contact
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/112974856/
- group: other
  title: ''
  type: X
  url: https://x.com/InstaAgentAI
- group: company
  title: ''
  type: Instagram
  url: https://www.instagram.com/instaagent.ai
- group: company
  title: ''
  type: Facebook
  url: https://www.facebook.com/profile.php?id=61575219352924
- group: commercial
  href: https://artifacts.apis.io/instaagent/terms/instaagent-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/instaagent-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/instaagent/eligibility/instaagent-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/instaagent-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/instaagent/data-license/instaagent-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/instaagent-data-license.yml
coverage:
  checked: '2026-08-12'
  detail: 'InstaAgent ships only an end-user marketing product: instaagent.com is a three-URL Next.js site whose sitemap lists just /, /zh and /terms-and-condition, no api./docs./developer./app. subdomain resolves in DNS, there is no GitHub organization, and the sole conversion path is a "Request Demo" CTA with a mailto to kyle@instaagent.com.'
  evidence:
  - status: 200
    url: https://instaagent.com/
  - status: 404
    url: https://instaagent.com/openapi.json
  - status: 404
    url: https://instaagent.com/docs
  - status: 404
    url: https://instaagent.com/developers
  - status: 404
    url: https://instaagent.com/.well-known/agent-card.json
  - status: 404
    url: https://instaagent.com/llms.txt
  - status: 404
    url: https://api.github.com/orgs/instaagent
  reason: no-developer-program
  state: none
created: '2026-07-17'
description: InstaAgent is a Y Combinator-backed AI marketing platform that turns a single campaign brief into hundreds of audience-specific creatives. It generates persona-, trend-, and format-grounded ad variants, distributes them across Meta, TikTok, and niche social accounts built for specific audiences, then tests which personas, hooks, formats, and channels drive performance and scales the winners into the next campaign. The company reports serving 500+ clients across 10+ countries with 10x ad variants and 30%+ ROI improvement. InstaAgent operates a marketing product surface only and does not currently publish a public developer API, SDKs, or developer documentation; this profile captures its public identity and domain-security posture.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/instaagent.png
layout: provider
modified: '2026-08-12'
name: InstaAgent
nav: Providers
network: true
overview: InstaAgent is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Marketing, Advertising, Artificial Intelligence, and Social Media.
plans:
- name: InstaAgent Plans Pricing
  plan_count: 0
  slug: instaagent-plans-pricing
random_paper: 30
score:
  band: minimal
  composite: 7.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.28
      facet: regulatory
      mean: 15.1
      score: 6.6
      weight: 0.15
    base: 8.94
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 7.67
  coverage:
    artifact_dirs: 10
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
    developer_ergonomics: 0.0
    discoverability: 55.4
    operational_transparency: 0.0
  previous_composite: 7.7
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 6.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/instaagent/instaagent-2026-07-25T222557.png
security:
- kind: domain-security
  name: InstaAgent Domain Security
  slug: instaagent-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: instaagent
tags:
- Company
- Marketing
- Advertising
- Artificial Intelligence
- Social Media
- Campaigns
- Content Generation
- Y Combinator
website: https://instaagent.com/
---
