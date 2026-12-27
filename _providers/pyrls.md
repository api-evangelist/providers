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
- group: commercial
  href: https://artifacts.apis.io/pyrls/plans/pyrls-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/pyrls-plans-pricing.yml
- group: other
  href: https://artifacts.apis.io/pyrls/hosts/pyrls-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/pyrls-hosts.yml
- group: auth
  href: https://artifacts.apis.io/pyrls/security/pyrls-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/pyrls-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://pyrls.com
- group: commercial
  title: ''
  type: Pricing
  url: https://pyrls.com/pricing
- group: start
  title: ''
  type: SignUp
  url: https://app.pyrls.com/signup
- group: start
  title: ''
  type: Login
  url: https://app.pyrls.com/login
- group: operate
  title: ''
  type: Support
  url: https://forms.pyrls.com/contact-pyrls
- group: commercial
  title: ''
  type: TermsOfService
  url: https://pyrls.com/terms-of-service
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://pyrls.com/privacy-policy
- group: other
  title: ''
  type: DataSubjectRequest
  url: https://pyrls.com/privacy-policy
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/get-pyrls/
- group: company
  title: ''
  type: Twitter
  url: https://twitter.com/PyrlsApp
coverage:
  checked: '2026-12-23'
  detail: Pyrls (Cosmas Health, Inc.) ships a clinician drug-information web app, mobile app and browser extension; its JavaScript-rendered site links no docs, API reference or developer portal, api.pyrls.com answers 404 at its root, and the pricing page prices product tiers only.
  evidence:
  - status: 200
    url: https://pyrls.com/
  - status: 200
    url: https://pyrls.com/pricing
  - status: 404
    url: https://api.pyrls.com/
  reason: no-developer-program
  state: none
created: '2026-12-23'
description: Pyrls, from Cosmas Health, Inc. (a Y Combinator-backed company), is a drug-information reference for modern clinical practice, aimed at pharmacists, healthcare professionals and students. It offers pharmacotherapy charts, general and advanced drug summaries, a drug interactions checker, clinical calculators and knowledge checks through a website, mobile app and new-tab browser extension, with organization plans adding analytics, custom content and single sign-on. Pyrls publishes no public developer API.
layout: provider
modified: '2026-12-23'
name: Pyrls
nav: Providers
network: true
overview: 'Pyrls is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Healthcare, Pharmacy, Drug Information, and Clinical Decision Support.


  Pyrls'' developer surface includes pricing, signup flow, support, and 10 more developer resources.'
plans:
- name: Pyrls Plans Pricing
  plan_count: 3
  slug: pyrls-plans-pricing
random_paper: 10
score:
  band: emerging
  composite: 17.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.33
      facet: regulatory
      mean: 12.1
      score: 9.9
      weight: 0.15
    base: 17.74
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 17.41
  coverage:
    artifact_dirs: 7
    catalog_earned: 37.0
    catalog_earned_first_party: 12.0
    catalog_gap: 78.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 61.7
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 4.7
    discoverability: 44.6
    operational_transparency: 0.0
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 9.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Pyrls Domain Security
  slug: pyrls-domain-security
  summary_line: TLSv1.3 · DMARC
slug: pyrls
tags:
- Company
- Healthcare
- Pharmacy
- Drug Information
- Clinical Decision Support
- Medical Education
website: https://pyrls.com
---
