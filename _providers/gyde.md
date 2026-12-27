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
- group: auth
  href: https://artifacts.apis.io/gyde/security/gyde-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/gyde-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.gydehealth.ai/
- group: company
  title: ''
  type: About
  url: https://www.gydehealth.ai/about
- group: company
  title: ''
  type: Blog
  url: https://www.gydehealth.ai/resources
- group: operate
  title: ''
  type: Support
  url: https://www.gydehealth.ai/contact-us
- group: company
  title: ''
  type: Careers
  url: https://www.gydehealth.ai/careers
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.gydehealth.ai/terms-of-service
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.gydehealth.ai/privacy-policy
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/gydeinc/
- group: company
  title: ''
  type: Twitter
  url: https://x.com/GydeInc
- group: company
  title: ''
  type: Facebook
  url: https://www.facebook.com/gydeinc/
- group: commercial
  href: https://artifacts.apis.io/gyde/terms/gyde-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/gyde-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/gyde/privacy/gyde-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/gyde-privacy-policy.yml
- group: commercial
  href: https://artifacts.apis.io/gyde/data-license/gyde-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/gyde-data-license.yml
created: '2026-07-17'
description: Gyde is an AI-native health insurance brokerage, founded in 2025 and headquartered in Austin, Texas with an office in New York City. Gyde partners with established insurance agencies through acquisition, embedding AI-powered tools and operational support so brokers can guide clients through insurance, health, and wealth decisions at greater scale. Its products include Gia, an AI assistant that handles client outreach, scheduling, and questions over SMS and voice around the clock, and GydeOS, a broker operating system providing client summaries, conversation transcripts, campaign management, and an AI co-pilot. Gyde launched publicly in January 2026 with $60M in financing led by Lightspeed Venture Partners. The company does not currently publish a public API, developer portal, or SDKs; this profile tracks its identity and public web properties in the API Evangelist network.
image: https://cdn.prod.website-files.com/6937cd5f82678b31b35f0e7a/696ea516c890807e1564205b_68e547a6e1ef56c704b67033_OpenGraph%20Image.png
layout: provider
modified: '2026-07-19'
name: Gyde
nav: Providers
network: true
overview: 'Gyde is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Insurance, Insurtech, Health Insurance, and Artificial Intelligence.


  Gyde''s developer surface includes engineering blog, support, and 12 more developer resources.'
random_paper: 25
score:
  band: minimal
  composite: 10.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.13
      facet: regulatory
      mean: 16.6
      score: 9.1
      weight: 0.15
    base: 11.76
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 10.64
  coverage:
    artifact_dirs: 7
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 27.7
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 7.0
    discoverability: 48.2
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-states
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - north-america
  previous_composite: 10.6
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Insurance
    regime_id: insurance
    score: 9.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/gyde/gyde-2026-07-25T220449.png
security:
- kind: domain-security
  name: Gyde Domain Security
  slug: gyde-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: gyde
tags:
- Company
- Insurance
- Insurtech
- Health Insurance
- Artificial Intelligence
- Brokerage
- AI Assistant
- Austin
website: https://www.gydehealth.ai/
---
