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
  url: https://www.philo.com/
- group: company
  title: ''
  type: About
  url: https://www.philo.com/about
- group: operate
  title: ''
  type: Support
  url: https://help.philo.com/
- group: operate
  title: ''
  type: HelpCenter
  url: https://help.philo.com/
- group: company
  title: ''
  type: Blog
  url: https://www.philo.com/blog
- group: commercial
  title: ''
  type: Pricing
  url: https://www.philo.com/go/pricing
- group: start
  title: ''
  type: SignUp
  url: https://www.philo.com/login/subscribe
- group: start
  title: ''
  type: Login
  url: https://www.philo.com/login
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.philo.com/about/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.philo.com/about/privacy
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/PhiloInc
- group: operate
  title: ''
  type: StatusPage
  url: https://status.philo.com/
- group: auth
  title: ''
  type: Security
  url: https://www.philo.com/.well-known/security.txt
- group: auth
  href: https://artifacts.apis.io/philo/well-known/philo-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/philo-security.txt
- group: agent
  href: https://artifacts.apis.io/philo/well-known/philo-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/philo-well-known.yml
- group: auth
  href: https://artifacts.apis.io/philo/security/philo-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/philo-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/philo/security/philo-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/philo-domain-security.yml
- group: design
  href: https://artifacts.apis.io/philo/conformance/philo-conformance.yml
  title: ''
  type: Conformance
  url: conformance/philo-conformance.yml
- group: design
  href: https://artifacts.apis.io/philo/lifecycle/philo-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/philo-lifecycle.yml
- group: agent
  href: https://artifacts.apis.io/philo/llms/philo-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/philo-llms.txt
- group: other
  title: ''
  type: SecondaryMarket
  url: https://forgeglobal.com/philo_stock/
- group: commercial
  href: https://artifacts.apis.io/philo/terms/philo-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/philo-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/philo/privacy/philo-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/philo-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/philo/eligibility/philo-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/philo-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/philo/ai-preferences/philo-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/philo-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/philo/data-license/philo-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/philo-data-license.yml
coverage:
  checked: '2026-08-05'
  detail: Philo ships only a consumer streaming product — there is no developer.philo.com or api.philo.com (neither hostname resolves), and the one API-shaped surface, the Apollo GraphQL endpoint its own apps call at www.philo.com/graphql, answers 200 but rejects introspection with "GraphQL introspection has been disabled".
  evidence:
  - status: 200
    url: https://www.philo.com/graphql
  - status: 404
    url: https://www.philo.com/openapi.json
  - status: 404
    url: https://www.philo.com/.well-known/api-catalog
  - status: 200
    url: https://www.philo.com/.well-known/security.txt
  reason: no-developer-program
  state: none
created: '2026-08-05'
description: 'Philo is a US live-television streaming service founded at Harvard in 2010 as Tivli, renamed in 2013 after television inventor Philo T. Farnsworth, and launched to the public in 2017. Headquartered at 225 Green Street in San Francisco, it delivers 70+ entertainment and lifestyle channels, 75,000+ on-demand titles, 120+ free ad-supported channels, and unlimited one-year DVR from $25/month across web, iOS, Android, Roku, Fire TV, Apple TV and Chromecast, with TV Everywhere sign-in to partner network apps. Philo publishes no public developer program: its product GraphQL endpoint at www.philo.com/graphql is live but has introspection disabled, and the only machine-readable documents it serves are IAB Tech Lab advertising-transparency files (ads.txt, app-ads.txt, sellers.json), an RFC 9116 security.txt, and an Instatus status page with a JSON API.'
image: https://prod-s.cdn-cf.philo.com/storage/images/maestro/web/philo-opengraph.png
layout: provider
modified: '2026-08-05'
name: Philo
nav: Providers
network: true
overview: 'Philo is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Streaming, Television, Video, and Media.


  Philo''s developer surface includes support, engineering blog, pricing, signup flow, and 22 more developer resources.'
random_paper: 20
score:
  band: emerging
  composite: 23.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.71
      facet: regulatory
      mean: 15.1
      score: 26.5
      weight: 0.15
    base: 21.41
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 23.12
  coverage:
    artifact_dirs: 16
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 51.1
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 7.0
    discoverability: 48.2
    operational_transparency: 21.4
  previous_composite: 23.1
  provenance:
    conformance: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 26.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/philo/philo-2026-09-02T151142.png
security:
- kind: domain-security
  name: Philo Domain Security
  slug: philo-domain-security
  summary_line: TLSv1.2 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Philo Vulnerability Disclosure
  slug: philo-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: philo
tags:
- Company
- Streaming
- Television
- Video
- Media
- Entertainment
- Live TV
- Advertising
- Consumer
website: https://www.philo.com/
---
