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
    auth_clarity: served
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
  score: 6.3
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Production application backend for the Speak language-learning app. It is an OAuth2/OIDC issuer (token endpoint at /v1/auth/token, JWKS published) serving the iOS, Android, and web clients. Not docume
  name: Speak API
  slug: speak-api
artifact_total: 4
common:
- group: company
  title: ''
  type: Website
  url: https://www.speak.com/
- group: company
  title: ''
  type: Blog
  url: https://www.speak.com/blog
- group: operate
  title: ''
  type: HelpCenter
  url: https://help.speak.com/en/
- group: start
  title: ''
  type: SignUp
  url: https://app.speak.com
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://usespeak.notion.site/Speak-s-Privacy-Policy-29b9293ddabc48bcb1b059bc84e8f490
- group: commercial
  title: ''
  type: TermsOfService
  url: https://usespeak.notion.site/Speak-s-Terms-of-Service-5a9643bc1e774a76afb1930abec99f39
- group: agent
  href: https://artifacts.apis.io/speak/well-known/speak-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/speak-well-known.yml
- group: auth
  href: https://artifacts.apis.io/speak/well-known/speak-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/speak-security.txt
- group: agent
  href: https://artifacts.apis.io/speak/llms/speak-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/speak-llms.txt
- group: auth
  href: https://artifacts.apis.io/speak/authentication/speak-authentication.yml
  title: ''
  type: Authentication
  url: authentication/speak-authentication.yml
- group: auth
  href: https://artifacts.apis.io/speak/security/speak-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/speak-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/speak/security/speak-vulnerability-disclosure.yml
  title: ''
  type: Security
  url: security/speak-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/speak/security/speak-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/speak-domain-security.yml
created: '2026-07-17'
description: Speak (Speakeasy Labs, Inc.) is an AI-powered language learning application focused on spoken fluency rather than grammar drills or vocabulary memorization. Its proprietary "Speak Method" has learners study real phrases, practice them across contexts, and then apply them in back-and-forth conversation with an AI tutor that gives real-time pronunciation and fluency feedback. Speak teaches Spanish, French, Korean, Japanese, Italian, German, and Chinese, plus English for non-English speakers, and offers B2B language training for organizations across Korea, Japan, Spain, Taiwan, and France. The company is backed by Accel and the OpenAI Startup Fund and partners with OpenAI. Speak runs a production application backend at api.usespeak.com (an OAuth2/OIDC issuer) but does not publish a public developer API, OpenAPI specification, or SDKs; the surfaces below were discovered from the company's public well-known and llms.txt endpoints.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/speak.png
layout: provider
modified: '2026-07-21'
name: Speak
nav: Providers
network: true
overview: 'Speak is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Artificial Intelligence, Language Learning, Education, and EdTech.


  Speak''s developer surface includes engineering blog, signup flow, authentication, and 10 more developer resources.'
random_paper: 12
score:
  band: emerging
  composite: 16.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.92
      facet: regulatory
      mean: 18.4
      score: 24.5
      weight: 0.15
    base: 15.68
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 16.59
  coverage:
    artifact_dirs: 8
    catalog_earned: 37.0
    catalog_earned_first_party: 0.0
    catalog_gap: 78.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 17.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 18.6
    discoverability: 73.2
    operational_transparency: 9.5
  previous_composite: 16.6
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Education & Research
    regime_id: education
    score: 24.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/speak/speak-2026-09-02T160346.png
security:
- kind: authentication
  name: Speak Authentication
  slug: speak-authentication
  summary_line: oauth2/openIdConnect · 1 scheme
- kind: domain-security
  name: Speak Domain Security
  slug: speak-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
- kind: vulnerability-disclosure
  name: Speak Vulnerability Disclosure
  slug: speak-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: speak
tags:
- Company
- Artificial Intelligence
- Language Learning
- Education
- EdTech
- Speech
- Conversational AI
- Mobile
website: https://www.speak.com/
---
