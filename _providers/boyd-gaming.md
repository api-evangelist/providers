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
- group: auth
  href: https://artifacts.apis.io/boyd-gaming/security/boyd-gaming-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/boyd-gaming-domain-security.yml
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/boyd-gaming
- group: company
  title: ''
  type: Website
  url: https://www.boydgaming.com
- group: other
  title: ''
  type: LoyaltyProgram
  url: https://rewards.boydgaming.com
- group: other
  title: ''
  type: SportsBetting
  url: https://sports.boydgaming.com
- group: company
  title: ''
  type: InvestorRelations
  url: https://investors.boydgaming.com
- group: company
  title: ''
  type: Careers
  url: https://careers.boydgaming.com
- group: other
  title: ''
  type: Suppliers
  url: https://boydgaming.supplier.bid
- group: other
  title: ''
  type: Media
  url: https://media.boydgaming.com
- group: auth
  title: ''
  type: Security
  url: https://www.boydgaming.com/security-policy
- group: auth
  href: https://artifacts.apis.io/boyd-gaming/security/boyd-gaming-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/boyd-gaming-vulnerability-disclosure.yml
- group: agent
  href: https://artifacts.apis.io/boyd-gaming/llms/boyd-gaming-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/boyd-gaming-llms.txt
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.boydgaming.com/privacy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.boydgaming.com/terms-of-use
- group: operate
  title: ''
  type: Support
  url: https://www.boydgaming.com/contact-us
- group: company
  title: ''
  type: Blog
  url: https://www.boydgaming.com/company/news
- group: commercial
  href: https://artifacts.apis.io/boyd-gaming/terms/boyd-gaming-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/boyd-gaming-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/boyd-gaming/privacy/boyd-gaming-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/boyd-gaming-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/boyd-gaming/eligibility/boyd-gaming-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/boyd-gaming-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/boyd-gaming/ai-preferences/boyd-gaming-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/boyd-gaming-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/boyd-gaming/data-license/boyd-gaming-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/boyd-gaming-data-license.yml
coverage:
  checked: '2026-09-04'
  detail: Boyd Gaming is a casino operator whose software ships only as end-user apps (Boyd Rewards, Boyd Sports, Stardust Social Casino) - no api./developer./developers. subdomain resolves, the 368-URL corporate sitemap contains no API, developer or integration page, and every OpenAPI/GraphQL/MCP/agent-card probe across nine Boyd hosts either 404d or returned an HTML catch-all shell.
  evidence:
  - status: 200
    url: https://www.boydgaming.com/sitemap.xml
  - status: 404
    url: https://rewards.boydgaming.com/openapi.json
  - status: 404
    url: https://www.stardustsocialcasino.com/.well-known/agent-card.json
  - status: 403
    url: https://www.boydgaming.com/.well-known/security.txt
  reason: no-developer-program
  state: none
created: '2026-03-23'
description: Boyd Gaming is a multi-jurisdictional casino entertainment company that owns and operates 28+ gaming properties across 10 U.S. states. The company offers casino gaming, hotel accommodations, dining, entertainment, and sports betting through its Boyd Sports platform. Boyd Rewards is the company's loyalty program spanning all properties, accessible via web portal and mobile app.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/boyd-gaming.png
layout: provider
modified: '2026-09-04'
name: Boyd Gaming
nav: Providers
network: true
overview: 'Boyd Gaming is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Gaming, Casinos, Hospitality, Sports Betting, and Loyalty Programs.


  Boyd Gaming''s developer surface includes support, engineering blog, and 19 more developer resources.'
press:
- date: ''
  title: Hotels, Casinos, & Shows | Boyd
  url: https://www.boydgaming.com/
- date: ''
  title: Matthew Boyd Stats, Height, Weight, Position, Rookie ...
  url: https://www.baseball-reference.com/players/b/boydma01.shtml
- date: ''
  title: Boyd Gaming
  url: https://en.wikipedia.org/wiki/Boyd_Gaming
- date: ''
  title: City of Boyd | Boyd TX
  url: https://www.cityofboyd.com/
- date: ''
  title: Home - Boyd | Trusted Innovation
  url: https://www.boydcorp.com/
random_paper: 22
score:
  band: minimal
  composite: 7.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.27
      facet: regulatory
      mean: 15.1
      score: 13.3
      weight: 0.15
    base: 7.8
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 7.53
  coverage:
    artifact_dirs: 14
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 14.9
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 48.2
    operational_transparency: 0.0
  previous_composite: 7.5
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 13.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/boyd-gaming/boyd-gaming-2026-06-20T173622.png
security:
- kind: domain-security
  name: Boyd Gaming Domain Security
  slug: boyd-gaming-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Boyd Gaming Vulnerability Disclosure
  slug: boyd-gaming-vulnerability-disclosure
  summary_line: Bugcrowd · contact published
slug: boyd-gaming
tags:
- Gaming
- Casinos
- Hospitality
- Sports Betting
- Loyalty Programs
- Fortune 1000
website: https://www.boydgaming.com
---
