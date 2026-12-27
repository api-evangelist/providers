---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - authentication
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: false
    agentic_commerce: false
    auth_clarity: bearer
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: documented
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
  score: 5.3
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Private partner-facing API behind api.getamplifylife.com, used for Amplify's embedded distribution motion ("Embed your products inside trusted partner ecosystems via API", per the Carrier Solutions pa
  name: Amplify Distribution API
  slug: distribution
artifact_total: 3
common:
- group: company
  title: ''
  type: Website
  url: https://getamplifylife.com
- group: company
  title: ''
  type: Blog
  url: https://getamplifylife.com/learn/blog
- group: operate
  title: ''
  type: HelpCenter
  url: https://getamplifylife.com/learn/faq
- group: start
  title: ''
  type: Login
  url: https://portal.getamplifylife.com/
- group: commercial
  title: ''
  type: Pricing
  url: https://quotes.getamplifylife.com/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://getamplifylife.com/terms-and-conditions
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://getamplifylife.com/privacy-policy
- group: design
  href: https://artifacts.apis.io/amplify/components/amplify-components.yml
  title: ''
  type: Components
  url: components/amplify-components.yml
- group: agent
  href: https://artifacts.apis.io/amplify/well-known/amplify-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/amplify-well-known.yml
- group: auth
  href: https://artifacts.apis.io/amplify/security/amplify-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/amplify-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/amplify/authentication/amplify-authentication.yml
  title: ''
  type: Authentication
  url: authentication/amplify-authentication.yml
- group: design
  href: https://artifacts.apis.io/amplify/errors/amplify-error-codes.yml
  title: ''
  type: ErrorCatalog
  url: errors/amplify-error-codes.yml
- group: design
  href: https://artifacts.apis.io/amplify/conventions/amplify-conventions.yml
  title: ''
  type: Conventions
  url: conventions/amplify-conventions.yml
- group: design
  href: https://artifacts.apis.io/amplify/conformance/amplify-conformance.yml
  title: ''
  type: Conformance
  url: conformance/amplify-conformance.yml
- group: agent
  href: https://artifacts.apis.io/amplify/llms/amplify-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/amplify-llms.txt
created: '2026-07-17'
description: 'Amplify (Amplify Life Insurance) is an insurtech founded in 2019 and launched in 2020, building what it calls the modern infrastructure for life insurance. It sells term, permanent, indexed universal life (IUL), annuity, final expense whole life and accidental death benefit products, with an emphasis on cash-value policies customers can borrow against while alive. Amplify distributes through four motions on one platform: a direct-to-consumer digital experience, an advisor and referral network, embedded distribution inside partner products, and white-label carrier partnerships with carriers and reinsurers including FGL, EMC and Munich Re. Its public developer surface is minimal: there is no developer portal, no published OpenAPI and no public SDKs. The company does operate a production API host (api.getamplifylife.com) fronted by AWS API Gateway that rejects unauthenticated calls, and it publishes embeddable IUL/VUL calculator widgets under /embed/ used for partner and advisor
  placements.'
image: https://getamplifylife.com/favicon.ico
layout: provider
modified: '2026-07-20'
name: Amplify
nav: Providers
network: true
overview: 'Amplify is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Insurance, Insurtech, Life Insurance, and Financial Services.


  Amplify''s developer surface includes engineering blog, pricing, authentication, and 12 more developer resources.'
random_paper: 34
score:
  band: emerging
  composite: 20.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.03
      facet: regulatory
      mean: 16.6
      score: 16.8
      weight: 0.15
    base: 20.46
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 20.49
  coverage:
    artifact_dirs: 13
    catalog_earned: 37.0
    catalog_earned_first_party: 0.0
    catalog_gap: 78.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 36.2
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 18.6
    discoverability: 73.2
    operational_transparency: 0.0
  previous_composite: 20.5
  provenance:
    conformance: first-party
  regulatory:
    applies: true
    matched_via: tags
    regime: Insurance
    regime_id: insurance
    score: 16.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/amplify/amplify-2026-07-25T200128.png
security:
- kind: authentication
  name: Amplify Authentication
  slug: amplify-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: Amplify Domain Security
  slug: amplify-domain-security
  summary_line: TLSv1.2 · DMARC
slug: amplify
tags:
- Company
- Insurance
- Insurtech
- Life Insurance
- Financial Services
- Fintech
- Embedded Finance
- Annuities
website: https://getamplifylife.com
---
