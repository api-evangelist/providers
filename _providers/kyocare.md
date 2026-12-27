---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - authentication
  - scopes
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
    auth_clarity: served
    cli: na
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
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
  score: 14.8
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: The Attain platform API is the backend serving the Kyo Care portal (portal.kyocare.com) and the Kyo Care mobile app. It is an OAuth 2.0 / OpenID Connect protected API fronted by AWS Cognito, publishin
  name: Kyo Attain Platform API
  slug: attain
artifact_total: 4
common:
- group: company
  title: ''
  type: Website
  url: https://kyocare.com
- group: start
  title: ''
  type: Portal
  url: https://portal.kyocare.com
- group: start
  title: ''
  type: SignUp
  url: https://kyocare.com/aba-therapy-services/enroll-today/
- group: operate
  title: ''
  type: Support
  url: https://kyocare.com/autism-aba-therapy-faqs/
- group: company
  title: ''
  type: Blog
  url: https://kyocare.com/news/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://kyocare.com/privacy-policy/
- group: company
  title: ''
  type: Careers
  url: https://kyocare.com/careers/
- group: auth
  href: https://artifacts.apis.io/kyocare/authentication/kyocare-authentication.yml
  title: ''
  type: Authentication
  url: authentication/kyocare-authentication.yml
- group: auth
  href: https://artifacts.apis.io/kyocare/scopes/kyocare-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/kyocare-scopes.yml
- group: agent
  href: https://artifacts.apis.io/kyocare/well-known/kyocare-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/kyocare-well-known.yml
- group: design
  href: https://artifacts.apis.io/kyocare/conformance/kyocare-conformance.yml
  title: ''
  type: Conformance
  url: conformance/kyocare-conformance.yml
- group: design
  href: https://artifacts.apis.io/kyocare/conventions/kyocare-conventions.yml
  title: ''
  type: Conventions
  url: conventions/kyocare-conventions.yml
- group: auth
  href: https://artifacts.apis.io/kyocare/security/kyocare-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/kyocare-domain-security.yml
- group: agent
  href: https://artifacts.apis.io/kyocare/llms/kyocare-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/kyocare-llms.txt
- group: other
  href: https://artifacts.apis.io/kyocare/privacy/kyocare-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/kyocare-privacy-policy.yml
created: '2026-07-17'
description: Kyo (kyocare.com) is a US provider of Applied Behavior Analysis (ABA) therapy for autistic children and young adults, delivering in-home, in-school and center-based care across 20+ locations with in-network coverage from major insurers. Kyo runs a client-facing digital surface — the Kyo Care portal and mobile app — for scheduling, session notes, progress tracking and family communication, backed by the internal "Attain" platform API (api.attain.kyocare.com) that publishes live OpenID Connect and RFC 8414 discovery documents over AWS Cognito, plus a private Workato-managed partner gateway at api.kyocare.com. Kyo publishes no public developer program, documentation or SDKs; its API surface is private to its own applications and payer integrations.
image: https://kyocare.com/wp-content/uploads/2022/06/cropped-favicon-192x192-1.png
layout: provider
modified: '2026-07-19'
name: Kyo
nav: Providers
network: true
overview: 'Kyo is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Healthcare, Autism, ABA Therapy, and Behavioral Health.


  Kyo''s developer surface includes developer portal, signup flow, support, engineering blog, authentication, and 10 more developer resources.'
random_paper: 30
scopes:
- name: Kyo Scopes
  scope_count: 2
  slug: kyocare-scopes
  summary_line: 2 scopes · authorizationCode/clientCredentials
score:
  band: emerging
  composite: 20.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.13
      facet: regulatory
      mean: 12.1
      score: 19.6
      weight: 0.15
    base: 19.76
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 20.89
  coverage:
    artifact_dirs: 12
    catalog_earned: 37.0
    catalog_earned_first_party: 0.0
    catalog_gap: 78.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 23.4
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 27.9
    discoverability: 73.2
    operational_transparency: 0.0
  previous_composite: 20.9
  provenance:
    conformance: first-party
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 19.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/kyocare/kyocare-2026-07-25T224350.png
security:
- kind: authentication
  name: Kyo Authentication
  slug: kyocare-authentication
  summary_line: oauth2/openIdConnect · 2 schemes
- kind: domain-security
  name: Kyo Domain Security
  slug: kyocare-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: kyocare
tags:
- Company
- Healthcare
- Autism
- ABA Therapy
- Behavioral Health
- Patient Engagement
- Digital Health
- Scheduling
- Private API
website: https://kyocare.com
---
