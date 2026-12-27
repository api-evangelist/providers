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
- group: other
  href: https://artifacts.apis.io/nirva/hosts/nirva-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/nirva-hosts.yml
- group: other
  href: https://artifacts.apis.io/nirva/vendors/nirva-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/nirva-vendors.yml
- group: auth
  href: https://artifacts.apis.io/nirva/security/nirva-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/nirva-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.nirvahealth.com/
- group: company
  title: ''
  type: Blog
  url: https://www.nirvahealth.com/blog
- group: operate
  title: ''
  type: Support
  url: https://www.nirvahealth.com/faqs
- group: start
  title: ''
  type: Login
  url: https://app.nirvahealth.com/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.nirvahealth.com/privacy-policy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.nirvahealth.com/terms-&-conditions
coverage:
  checked: '2026-12-24'
  detail: Nirva Health is a consumer lifestyle-medicine service delivered through its own member app (app.nirvahealth.com); the marketing site and FAQs name no developer program, API, SDK or integration surface, and api.nirvahealth.com does not resolve in DNS.
  evidence:
  - status: 200
    url: https://www.nirvahealth.com/
  - status: 404
    url: https://www.nirvahealth.com/developers
  - status: 404
    url: https://www.nirvahealth.com/api
  - status: 404
    url: https://www.nirvahealth.com/docs
  - status: 404
    url: https://www.nirvahealth.com/openapi.json
  - status: 404
    url: https://www.nirvahealth.com/graphql
  reason: no-developer-program
  state: none
created: '2026-12-23'
description: Nirva Health is a lifestyle medicine and wellness provider that offers guided, evidence-based lifestyle support designed to complement a member's existing medical care. Through one-to-one consultations with lifestyle doctors and personalised twelve-week protocols drawing on yoga, Ayurveda and nutrition, Nirva helps members manage conditions such as digestive issues, chronic pain, hormonal and metabolic health, sleep and fatigue, gut health, mental health, inflammation and joint mobility between doctor visits, with coaching and progress tracking delivered through its member app.
image: https://nirva-strapi-source.s3.us-east-1.amazonaws.com/Nirva_Health_8d9c64b369.jpg
layout: provider
modified: '2026-12-24'
name: Nirva Health
nav: Providers
network: true
overview: 'Nirva Health is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Health, Wellness, Lifestyle Medicine, and Ayurveda.


  Nirva Health''s developer surface includes engineering blog, support, and 7 more developer resources.'
random_paper: 24
score:
  band: minimal
  composite: 11.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.64
      facet: regulatory
      mean: 12.1
      score: 7.8
      weight: 0.15
    base: 11.76
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 11.12
  coverage:
    artifact_dirs: 7
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 27.7
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 7.0
    discoverability: 48.2
    operational_transparency: 0.0
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 7.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Nirva Health Domain Security
  slug: nirva-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: nirva
tags:
- Company
- Health
- Wellness
- Lifestyle Medicine
- Ayurveda
- Yoga
- Nutrition
- Chronic Care
- Consultation
website: https://www.nirvahealth.com/
---
