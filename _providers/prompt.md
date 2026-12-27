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
  - rate-limits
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
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 17.3
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 5
common:
- group: auth
  href: https://artifacts.apis.io/prompt/security/prompt-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/prompt-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.prompthealth.com/
- group: other
  title: ''
  type: Company
  url: https://www.prompthealth.com/company
- group: operate
  title: ''
  type: Support
  url: https://www.prompthealth.com/support
- group: company
  title: ''
  type: Blog
  url: https://www.prompthealth.com/blog
- group: operate
  title: ''
  type: ChangeLog
  url: https://www.prompthealth.com/resources/topic/product-updates
- group: operate
  title: ''
  type: StatusPage
  url: https://status.promptemr.com/
- group: start
  title: ''
  type: Login
  url: https://go.promptemr.com/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.prompthealth.com/legal/terms-and-conditions
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.prompthealth.com/legal/privacy-policy
- group: operate
  title: ''
  type: FAQ
  url: https://www.prompthealth.com/faq
- group: agent
  href: https://artifacts.apis.io/prompt/llms/prompt-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/prompt-llms.txt
- group: agent
  href: https://artifacts.apis.io/prompt/well-known/prompt-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/prompt-well-known.yml
- group: other
  href: https://artifacts.apis.io/prompt/well-known/prompt-openid-configuration.json
  title: ''
  type: OpenIDConnect
  url: well-known/prompt-openid-configuration.json
- group: auth
  href: https://artifacts.apis.io/prompt/authentication/prompt-authentication.yml
  title: ''
  type: Authentication
  url: authentication/prompt-authentication.yml
- group: auth
  href: https://artifacts.apis.io/prompt/scopes/prompt-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/prompt-scopes.yml
- group: design
  href: https://artifacts.apis.io/prompt/conformance/prompt-conformance.yml
  title: ''
  type: Conformance
  url: conformance/prompt-conformance.yml
- group: design
  href: https://artifacts.apis.io/prompt/lifecycle/prompt-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/prompt-lifecycle.yml
- group: operate
  href: https://artifacts.apis.io/prompt/changelog/prompt-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/prompt-changelog.yml
- group: design
  href: https://artifacts.apis.io/prompt/conventions/prompt-conventions.yml
  title: ''
  type: Conventions
  url: conventions/prompt-conventions.yml
- group: commercial
  href: https://artifacts.apis.io/prompt/plans/prompt-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/prompt-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/prompt/rate-limits/prompt-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/prompt-rate-limits.yml
- group: build
  href: https://artifacts.apis.io/prompt/packages/prompt-packages.yml
  title: ''
  type: Packages
  url: packages/prompt-packages.yml
- group: commercial
  href: https://artifacts.apis.io/prompt/terms/prompt-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/prompt-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/prompt/privacy/prompt-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/prompt-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/prompt/eligibility/prompt-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/prompt-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/prompt/ai-preferences/prompt-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/prompt-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/prompt/data-license/prompt-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/prompt-data-license.yml
coverage:
  checked: '2026-08-26'
  detail: 'Prompt ships rehab-therapy EMR software only as an end-user product: a full walk of its 356-URL sitemap returns no developer, API, integration-docs or reference page, api./developers./docs. subdomains on both promptemr.com and prompthealth.com do not resolve in DNS, and the only machine-readable document served on any host it controls is the OpenID Connect discovery metadata for the application login at authenticate.promptemr.com.'
  evidence:
  - status: 200
    url: https://www.prompthealth.com/sitemap.xml
  - status: 404
    url: https://www.prompthealth.com/openapi.json
  - status: 404
    url: https://www.prompthealth.com/.well-known/api-catalog
  - status: 200
    url: https://authenticate.promptemr.com/.well-known/openid-configuration
  reason: no-developer-program
  state: none
created: '2026-08-26'
description: 'Prompt (formerly Prompt Therapy Solutions / Prompt EMR, rebranded Prompt Health in June 2025) is a cloud-based, AI-assisted electronic medical record and practice-management platform built exclusively for outpatient rehabilitation therapy — physical therapy, occupational therapy, speech-language pathology, pediatric therapy and chiropractic. Founded in 2017 in Hoboken, New Jersey by Mike Dwyer and Adam Baliatico, with its first product launched in 2019, the platform unifies scheduling, clinical documentation, billing and claims, patient engagement, analytics and compliance in a single system, and is extended by the Sidekick (AI scribing), Insight (compliance analytics), Plus (scheduling automation), Engage (patient app), Kiosk (self check-in), Compensation and RCM modules. Prompt reports use by 1,000+ United States outpatient rehab and musculoskeletal practices. As of this profile the company publishes no public developer program: no API reference, OpenAPI/GraphQL contract,
  SDK or webhook catalog is reachable on any host it controls. The only machine-readable surface it serves publicly is the OpenID Connect discovery document for the application identity provider at authenticate.promptemr.com, plus an llms.txt written for AI assistants.'
image: https://cdn.prod.website-files.com/663e8ac23e061e4b80b016d0/67a6825f2013c062c6bd73ae_7c74bf9fc7e6e57d9f6d7e619f90bfb9_prompt-home-og.png
layout: provider
modified: '2026-08-26'
name: Prompt
nav: Providers
network: true
overview: 'Prompt is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Healthcare, Electronic Health Records, Practice Management, and Physical Therapy.


  Prompt''s developer surface includes support, engineering blog, changelog, FAQ, authentication, and 23 more developer resources.'
plans:
- name: Prompt Plans Pricing
  plan_count: 0
  slug: prompt-plans-pricing
random_paper: 34
rate_limits:
- limit_count: 0
  name: Prompt Rate Limits
  slug: prompt-rate-limits
scopes:
- name: Prompt Scopes
  scope_count: 14
  slug: prompt-scopes
  summary_line: 14 scopes
score:
  band: emerging
  composite: 25.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.64
      facet: regulatory
      mean: 12.1
      score: 23.0
      weight: 0.15
    base: 23.68
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 25.32
  coverage:
    artifact_dirs: 21
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 42.6
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 18.6
    discoverability: 55.4
    operational_transparency: 28.6
  previous_composite: 25.3
  provenance:
    conformance: first-party
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 23.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/prompt/prompt-2026-09-02T152148.png
security:
- kind: authentication
  name: Prompt Authentication
  slug: prompt-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: Prompt Domain Security
  slug: prompt-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: prompt
tags:
- Company
- Healthcare
- Electronic Health Records
- Practice Management
- Physical Therapy
- Rehabilitation Therapy
- Health IT
- Medical Billing
- Patient Engagement
- Artificial Intelligence
website: https://www.prompthealth.com/
---
