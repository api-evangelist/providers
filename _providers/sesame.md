---
access_model:
  confidence: low
  label: Freemium
  onboarding: unknown
  pricing: freemium
  public: false
  source:
  - plans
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
  url: https://sesamecare.com
- group: company
  title: ''
  type: Blog
  url: https://sesamecare.com/blog
- group: operate
  title: ''
  type: Support
  url: https://sesamecare.com/faq
- group: start
  title: ''
  type: SignUp
  url: https://sesamecare.com/signup
- group: commercial
  title: ''
  type: TermsOfService
  url: https://sesamecare.com/terms-of-service
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://sesamecare.com/privacy
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/sesamecare
- group: commercial
  title: ''
  type: Pricing
  url: https://sesamecare.com/join/membership
- group: auth
  href: https://artifacts.apis.io/sesame/security/sesame-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/sesame-domain-security.yml
- group: build
  href: https://artifacts.apis.io/sesame/packages/sesame-packages.yml
  title: ''
  type: Packages
  url: packages/sesame-packages.yml
- group: commercial
  href: https://artifacts.apis.io/sesame/plans/sesame-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/sesame-plans-pricing.yml
- group: agent
  href: https://artifacts.apis.io/sesame/llms/sesame-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/sesame-llms.txt
- group: commercial
  href: https://artifacts.apis.io/sesame/terms/sesame-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/sesame-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/sesame/privacy/sesame-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/sesame-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/sesame/eligibility/sesame-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/sesame-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/sesame/ai-preferences/sesame-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/sesame-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/sesame/data-license/sesame-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/sesame-data-license.yml
coverage:
  checked: '2026-08-15'
  detail: 'Sesame ships only an end-user telehealth product: the single API host it operates, https://api.sesamecare.com/graphql, answers 401 to an anonymous GET and rejects introspection with "GraphQL introspection is not allowed by Apollo Server", and there is no developer portal, reference, spec or SDK anywhere — the partner page offers an email address (partners@sesamecare.com) instead of an integration surface.'
  evidence:
  - status: 401
    url: https://api.sesamecare.com/graphql
  - status: 404
    url: https://api.sesamecare.com/openapi.json
  - status: 404
    url: https://sesamecare.com/openapi.json
  - status: 404
    url: https://sesamecare.com/llms.txt
  - status: 404
    url: https://sesamecare.com/.well-known/agent-card.json
  - status: 404
    url: https://developer.sesamecare.com/
  - status: 200
    url: https://sesamecare.com/partners/partner-with-sesame
  reason: no-developer-program
  state: none
created: '2026-07-17'
description: Sesame is a direct-to-consumer telehealth marketplace that connects patients with board-certified clinicians for affordable, transparent, cash-pay virtual and in-person care. Patients browse and book pay-per-visit appointments starting around $34 across urgent care, prescription refills, weight loss and GLP-1 treatment, mental health, women's health, dermatology, pediatrics and more, with no insurance required and up-front pricing. The company also offers a SesamePlus membership, a mobile app, provider tooling for listing a practice, and Sesame @ Work employer plans. Sesame is backed by General Catalyst, GV, Matrix Partners, Redpoint Ventures, Spark Capital and SV Angel. As of this enrichment pass Sesame publishes a consumer web and mobile experience but no public developer API, developer portal, SDKs, or OpenAPI surface. It operates a private Apollo GraphQL endpoint at api.sesamecare.com/graphql that backs its own apps — anonymous requests return 401 and introspection is disabled
  in production — and its public GitHub organization publishes 17 general-purpose Node/TypeScript utility packages under the @sesamecare-oss npm scope rather than first-party API client SDKs.
image: https://sesamecare.com/assets/sesame-twitter.png
layout: provider
modified: '2026-08-15'
name: Sesame
nav: Providers
network: true
overview: 'Sesame is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Telehealth, Healthcare, Digital Health, and Marketplace.


  Sesame''s developer surface includes engineering blog, support, signup flow, pricing, and 13 more developer resources.'
plans:
- name: Sesame Plans Pricing
  plan_count: 3
  slug: sesame-plans-pricing
random_paper: 38
score:
  band: emerging
  composite: 22.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.51
      facet: regulatory
      mean: 12.1
      score: 8.7
      weight: 0.15
    base: 22.88
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 22.37
  coverage:
    artifact_dirs: 15
    catalog_earned: 39.0
    catalog_earned_first_party: 12.0
    catalog_gap: 76.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 76.6
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 7.0
    discoverability: 55.4
    operational_transparency: 4.8
  previous_composite: 22.4
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 8.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/sesame/sesame-2026-09-02T155017.png
security:
- kind: domain-security
  name: Sesame Domain Security
  slug: sesame-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: sesame
tags:
- Company
- Telehealth
- Healthcare
- Digital Health
- Marketplace
- Consumer Health
- Prescriptions
website: https://sesamecare.com
---
