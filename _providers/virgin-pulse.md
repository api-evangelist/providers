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
- group: company
  title: ''
  type: BlogRSS
  url: https://personifyhealth.com/press-room/feed/
- group: company
  title: ''
  type: Website
  url: https://personifyhealth.com/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://developer.personifyhealth.com/
- group: operate
  title: ''
  type: StatusPage
  url: https://status.personifyhealth.com/
- group: company
  title: ''
  type: Blog
  url: https://personifyhealth.com/press-room/
- group: operate
  title: ''
  type: Support
  url: https://personifyhealth.com/contact-us-solutions/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://personifyhealth.com/terms-of-use/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://personifyhealth.com/general-privacy-notice/
- group: other
  title: ''
  type: Marketplace
  url: https://marketplace.personifyhealth.com/
- group: company
  title: ''
  type: Partners
  url: https://personifyhealth.com/partners/technology-partners/
- group: agent
  href: https://artifacts.apis.io/virgin-pulse/llms/virgin-pulse-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/virgin-pulse-llms.txt
- group: auth
  href: https://artifacts.apis.io/virgin-pulse/security/virgin-pulse-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/virgin-pulse-domain-security.yml
- group: commercial
  href: https://artifacts.apis.io/virgin-pulse/terms/virgin-pulse-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/virgin-pulse-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/virgin-pulse/eligibility/virgin-pulse-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/virgin-pulse-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/virgin-pulse/data-license/virgin-pulse-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/virgin-pulse-data-license.yml
created: '2026-07-17'
description: Virgin Pulse is a corporate health and employee wellbeing platform that in 2024 merged with HealthComp and rebranded as Personify Health, operating today at personifyhealth.com. The company delivers a personalized health platform that unites wellbeing, healthcare navigation and advocacy, benefits administration, third-party administration (TPA), and rewards into a single employee experience for enterprises, health plans, and health systems. Integration with Personify Health is handled through an authentication-gated developer portal (developer.personifyhealth.com) and a partner marketplace (marketplace.personifyhealth.com); there is no publicly documented, open API specification. This profile was seeded as an Insight Partners portfolio lead and enriched from the company's live public surface (llms.txt, status page, developer portal, and DNS/TLS probes).
image: https://personifyhealth.com/wp-content/uploads/2024/05/personify_health_logo-1.webp
layout: provider
modified: '2026-10-06'
name: Virgin Pulse
nav: Providers
network: true
overview: 'Virgin Pulse is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Healthcare, Wellbeing, Employee Wellness, and Health Navigation.


  Virgin Pulse''s developer surface includes engineering blog, support, and 13 more developer resources.'
random_paper: 13
score:
  band: emerging
  composite: 13.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.38
      facet: regulatory
      mean: 12.1
      score: 9.6
      weight: 0.15
    base: 13.88
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 13.51
  coverage:
    artifact_dirs: 10
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 25.5
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 11.6
    discoverability: 55.4
    operational_transparency: 7.1
  previous_composite: 13.5
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 9.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/virgin-pulse/virgin-pulse-2026-09-02T170005.png
security:
- kind: domain-security
  name: Virgin Pulse Domain Security
  slug: virgin-pulse-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
slug: virgin-pulse
tags:
- Company
- Healthcare
- Wellbeing
- Employee Wellness
- Health Navigation
- Benefits Administration
- Digital Health
- Personify Health
website: https://personifyhealth.com/
---
