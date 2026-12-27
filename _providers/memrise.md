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
  type: BlogRSS
  url: https://www.memrise.com/blog/rss.xml
- group: company
  title: ''
  type: Website
  url: https://www.memrise.com/
- group: company
  title: ''
  type: About
  url: https://www.memrise.com/about
- group: company
  title: ''
  type: Blog
  url: https://www.memrise.com/blog
- group: operate
  title: ''
  type: Support
  url: https://memrise.zendesk.com
- group: operate
  title: ''
  type: HelpCenter
  url: https://memrise.zendesk.com
- group: commercial
  title: ''
  type: Pricing
  url: https://www.memrise.com/premium
- group: start
  title: ''
  type: Login
  url: https://www.memrise.com/login
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.memrise.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.memrise.com/privacy
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/memrise
- group: company
  title: ''
  type: Twitter
  url: https://x.com/memrise
- group: agent
  href: https://artifacts.apis.io/memrise/llms/memrise-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/memrise-llms.txt
- group: auth
  href: https://artifacts.apis.io/memrise/well-known/memrise-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/memrise-security.txt
- group: agent
  href: https://artifacts.apis.io/memrise/well-known/memrise-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/memrise-well-known.yml
- group: auth
  href: https://artifacts.apis.io/memrise/security/memrise-vulnerability-disclosure.yml
  title: ''
  type: Security
  url: security/memrise-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/memrise/security/memrise-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/memrise-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/memrise/security/memrise-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/memrise-domain-security.yml
- group: commercial
  href: https://artifacts.apis.io/memrise/terms/memrise-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/memrise-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/memrise/privacy/memrise-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/memrise-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/memrise/eligibility/memrise-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/memrise-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/memrise/ai-preferences/memrise-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/memrise-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/memrise/data-license/memrise-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/memrise-data-license.yml
created: '2026-07-17'
description: Memrise is a language-learning app founded in 2010 and headquartered in London, UK, trusted by 80 million learners across iOS, Android, and web. It is built around real native-speaker video, goal-based specialised courses (exams, work, relationships, travel), a spaced-repetition memory-science engine created by co-founder and Princeton neuroscientist Greg Detre, and AI conversation practice. Memrise offers courses in 149+ languages and has been profitable since 2016. It was surfaced as a portfolio company of Balderton Capital and Techstars and added to the API Evangelist network. Memrise is a consumer product and publishes no public developer API; this profile captures its public web, security, and machine-readable (llms.txt) surface.
image: https://www.memrise.com/favicon.ico
layout: provider
modified: '2026-10-06'
name: memrise
nav: Providers
network: true
overview: 'memrise is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Language Learning, Education, EdTech, and Mobile App.


  memrise''s developer surface includes engineering blog, support, pricing, and 20 more developer resources.'
random_paper: 34
score:
  band: emerging
  composite: 18.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.29
      facet: regulatory
      mean: 18.4
      score: 20.3
      weight: 0.15
    base: 18.4
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 18.68
  coverage:
    artifact_dirs: 13
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 51.1
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 7.0
    discoverability: 55.4
    operational_transparency: 9.5
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-kingdom
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - europe
    - united-kingdom-ireland
  previous_composite: 18.7
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Education & Research
    regime_id: education
    score: 20.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/memrise/memrise-2026-08-07T172507.png
security:
- kind: domain-security
  name: memrise Domain Security
  slug: memrise-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: memrise Vulnerability Disclosure
  slug: memrise-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: memrise
tags:
- Company
- Language Learning
- Education
- EdTech
- Mobile App
- Consumer
- Artificial Intelligence
website: https://www.memrise.com/
---
