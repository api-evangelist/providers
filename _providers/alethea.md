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
- group: operate
  href: https://artifacts.apis.io/alethea/rate-limits/alethea-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/alethea-rate-limits.yml
- group: company
  title: ''
  type: BlogRSS
  url: https://alethea.com/insights/rss.xml
- group: company
  title: ''
  type: Website
  url: https://alethea.com/
- group: company
  title: ''
  type: Blog
  url: https://alethea.com/insights
- group: operate
  title: ''
  type: Support
  url: https://alethea.com/contact
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://alethea.com/privacy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://alethea.com/disclosures
- group: auth
  href: https://artifacts.apis.io/alethea/security/alethea-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/alethea-domain-security.yml
- group: agent
  href: https://artifacts.apis.io/alethea/llms/alethea-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/alethea-llms.txt
- group: commercial
  href: https://artifacts.apis.io/alethea/plans/alethea-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/alethea-plans-pricing.yml
- group: other
  title: ''
  type: Application
  url: https://artemis.alethea.com/
- group: commercial
  href: https://artifacts.apis.io/alethea/terms/alethea-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/alethea-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/alethea/privacy/alethea-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/alethea-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/alethea/eligibility/alethea-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/alethea-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/alethea/data-license/alethea-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/alethea-data-license.yml
coverage:
  checked: '2026-08-13'
  detail: Alethea's own Artemis page advertises "a robust external API" for integrating Artemis data into customer workflows, but publishes no reference, no spec and no developer portal for it — every platform page terminates in a "Request a Demo" form, and the only live API, the Artemis app backend at artemis.alethea.com/api/v2 and /api/v3, answers 401 to every unauthenticated request.
  evidence:
  - status: 200
    url: https://alethea.com/platform/artemis
  - status: 401
    url: https://artemis.alethea.com/api/v2/user/current
  - status: 401
    url: https://artemis.alethea.com/api/v3/insights
  - note: HTTP 200 but the body is the 3,468-byte React SPA shell, not a spec — recorded as a miss. docs./api./developer./developers.alethea.com do not resolve in DNS.
    status: 200
    url: https://artemis.alethea.com/openapi.json
  - status: 404
    url: https://alethea.com/llms.txt
  - status: 404
    url: https://alethea.com/.well-known/api-catalog
  reason: sales-gate
  state: gated
created: '2026-07-17'
description: Alethea is an AI-powered risk intelligence company that operates a proactive narrative and disinformation risk management platform. Its flagship product, Artemis, is a threat intelligence and narrative-risk mitigation platform that detects coordinated inauthentic behavior, influence operations, and emerging online narratives before they escalate into reputational or operational crises. Complementary offerings include Risk Radar (a threat-visibility dashboard), an agentic AI takedown agent for automated mitigation, and Alethea Insights macro threat analysis. The company was surfaced as a portfolio company of GV and Multicoin Capital and added to the API Evangelist network. Alethea is an enterprise, engagement-led platform and does not currently publish a public developer API, SDKs, or a self-service developer portal.
image: https://alethea.com/hubfs/raw_assets/public/alethea-theme/images/social-sharing.png
layout: provider
modified: '2026-10-06'
name: Alethea
nav: Providers
network: true
overview: 'Alethea is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Artificial Intelligence, Threat Intelligence, Narrative Risk, and Disinformation Detection.


  Alethea''s developer surface includes engineering blog, support, and 13 more developer resources.'
plans:
- name: Alethea Plans Pricing
  plan_count: 0
  slug: alethea-plans-pricing
random_paper: 4
rate_limits:
- limit_count: 0
  name: Alethea Rate Limits
  slug: alethea-rate-limits
score:
  band: emerging
  composite: 11.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.76
      facet: regulatory
      mean: 15.1
      score: 10.0
      weight: 0.15
    base: 12.18
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 11.42
  coverage:
    artifact_dirs: 14
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 29.8
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 7.0
    discoverability: 48.2
    operational_transparency: 0.0
  previous_composite: 11.4
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 10.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/alethea/alethea-2026-07-25T195600.png
security:
- kind: domain-security
  name: Alethea Domain Security
  slug: alethea-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: alethea
tags:
- Company
- Artificial Intelligence
- Threat Intelligence
- Narrative Risk
- Disinformation Detection
- Risk Management
- Reputation Management
- Cybersecurity
website: https://alethea.com/
---
