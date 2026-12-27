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
  url: https://www.jitjatjo.com/
- group: operate
  title: ''
  type: Support
  url: https://help.jitjatjo.com/en/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://terms.jitjatjo.com/terms/terms-client.html
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://terms.jitjatjo.com/terms/privacy.html
- group: start
  title: ''
  type: SignUp
  url: https://ondemand.jitjatjo.com/signin
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/Jitjatjo-Technology
- group: agent
  href: https://artifacts.apis.io/jitjatjo/llms/jitjatjo-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/jitjatjo-llms.txt
- group: auth
  href: https://artifacts.apis.io/jitjatjo/security/jitjatjo-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/jitjatjo-domain-security.yml
- group: design
  href: https://artifacts.apis.io/jitjatjo/lifecycle/jitjatjo-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/jitjatjo-lifecycle.yml
- group: commercial
  href: https://artifacts.apis.io/jitjatjo/plans/jitjatjo-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/jitjatjo-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/jitjatjo/rate-limits/jitjatjo-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/jitjatjo-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/jitjatjo/terms/jitjatjo-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/jitjatjo-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/jitjatjo/eligibility/jitjatjo-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/jitjatjo-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/jitjatjo/data-license/jitjatjo-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/jitjatjo-data-license.yml
coverage:
  checked: '2026-08-23'
  detail: 'Jitjatjo ships software only as an end-user product — the Ondemand, Flex and Network apps — and publishes no developer surface of any kind: the production API host read out of its own JavaScript bundle, ondemandapi.dayforceflexwork.com, returns {"error":"Resource not found."} for /openapi.json, /swagger.json, /graphql, /api-docs, /docs and /redoc alike, and no developer portal, API reference, SDK or webhook catalog exists on any of the hosts enumerated from Certificate Transparency for jitjatjo.com, jjj.work or networkplatform.com.'
  evidence:
  - status: 404
    url: https://ondemandapi.dayforceflexwork.com/openapi.json
  - status: 404
    url: https://ondemandapi.dayforceflexwork.com/api-docs
  - status: 404
    url: https://ondemandapi.dayforceflexwork.com/graphql
  - status: 200
    url: https://help.jitjatjo.com/llms.txt
  - status: 0
    url: https://www.jitjatjo.com/
  reason: no-developer-program
  state: none
created: '2026-08-23'
description: 'Jitjatjo is a New York City based on-demand staffing and workforce management platform operated by JJJ International, matching hospitality, healthcare, education, facilities, retail and logistics businesses with W2 temporary talent in real time. The company runs two consumer-facing products — "Ondemand by Jitjatjo" for businesses booking shifts and "Flex by Jitjatjo" for talent picking up gigs — alongside "Network", a frontline vendor management system (VMS) for contingent labor that is integrated with SAP Fieldglass. JJJ International was acquired by Dayforce in September 2025 and the platform is being rebranded as Dayforce Flex Work; the Jitjatjo web apps now call API hosts on dayforceflexwork.com. Jitjatjo publishes no public developer program: no developer portal, API reference, OpenAPI/GraphQL contract, SDK or webhook catalog was found on any host the company controls.'
image: https://cdn.prod.website-files.com/5feb460b9cc80b0a7898c766/5fecd7cdcfa4cb6f9cf69609_jitjatjo_webclip.png
layout: provider
modified: '2026-08-23'
name: Jitjatjo
nav: Providers
network: true
overview: 'Jitjatjo is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Staffing, Human Resources, Workforce Management, and Talent Marketplace.


  Jitjatjo''s developer surface includes support, signup flow, and 12 more developer resources.'
plans:
- name: Jitjatjo Plans Pricing
  plan_count: 0
  slug: jitjatjo-plans-pricing
random_paper: 23
rate_limits:
- limit_count: 0
  name: Jitjatjo Rate Limits
  slug: jitjatjo-rate-limits
score:
  band: emerging
  composite: 11.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.59
      facet: regulatory
      mean: 12.1
      score: 8.2
      weight: 0.15
    base: 12.2
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 11.62
  coverage:
    artifact_dirs: 12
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
    developer_ergonomics: 4.7
    discoverability: 55.4
    operational_transparency: 4.8
  previous_composite: 11.6
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 8.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/jitjatjo/jitjatjo-2026-10-11T190018.png
security:
- kind: domain-security
  name: Jitjatjo Domain Security
  slug: jitjatjo-domain-security
  summary_line: DMARC
slug: jitjatjo
tags:
- Company
- Staffing
- Human Resources
- Workforce Management
- Talent Marketplace
- Gig Economy
- Contingent Labor
- Vendor Management
- Hospitality
- Healthcare Staffing
website: https://www.jitjatjo.com/
---
