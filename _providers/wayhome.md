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
artifact_total: 2
common:
- group: company
  title: ''
  type: Website
  url: https://wayhome.co.uk
- group: company
  title: ''
  type: Blog
  url: https://wayhome.co.uk/blog
- group: operate
  title: ''
  type: Support
  url: https://wayhome.co.uk/faqs
- group: start
  title: ''
  type: SignUp
  url: https://wayhome.co.uk/auth
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://wayhome.co.uk/privacy-policy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://wayhome.co.uk/terms-conditions
- group: agent
  href: https://artifacts.apis.io/wayhome/well-known/wayhome-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/wayhome-well-known.yml
- group: auth
  href: https://artifacts.apis.io/wayhome/well-known/wayhome-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/wayhome-security.txt
- group: auth
  href: https://artifacts.apis.io/wayhome/security/wayhome-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/wayhome-vulnerability-disclosure.yml
- group: auth
  title: ''
  type: Security
  url: https://wayhome.co.uk/security-policy.html
- group: auth
  href: https://artifacts.apis.io/wayhome/security/wayhome-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/wayhome-domain-security.yml
- group: commercial
  href: https://artifacts.apis.io/wayhome/terms/wayhome-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/wayhome-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/wayhome/privacy/wayhome-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/wayhome-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/wayhome/eligibility/wayhome-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/wayhome-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/wayhome/ai-preferences/wayhome-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/wayhome-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/wayhome/data-license/wayhome-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/wayhome-data-license.yml
created: '2026-07-17'
description: Wayhome (formerly Unmortgage) is a London-based property technology company founded in 2016 by Nigel Purves and Josef Wasinski. It offers "Gradual Homeownership" — a part-buy, part-rent alternative to a traditional mortgage in which a customer buys at least 5% of a home and pays rent on the remainder, gradually increasing their ownership stake over time. Wayhome pairs aspiring homeowners with institutional investors (including Allianz), letting people who can afford rent but cannot secure a conventional mortgage move into a home of their choice with a deposit as low as 5%. Wayhome is authorised and regulated in the United Kingdom. It is backed by fintech venture investors including Anthemis, Augmentum Fintech, Allianz X and Accelerated Digital Ventures. Wayhome operates as a consumer-facing service and does not publish a public developer API; this profile captures its public web, security, and domain-security surface.
image: https://wayhome.co.uk/opengraph-image.png
layout: provider
modified: '2026-07-21'
name: Wayhome
nav: Providers
network: true
overview: 'Wayhome is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, PropTech, Fintech, Real Estate, and Homeownership.


  Wayhome''s developer surface includes engineering blog, support, signup flow, and 13 more developer resources.'
random_paper: 2
score:
  band: emerging
  composite: 17.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.19
      facet: regulatory
      mean: 15.1
      score: 23.0
      weight: 0.15
    base: 15.98
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 17.16
  coverage:
    artifact_dirs: 10
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 42.6
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 7.0
    discoverability: 48.2
    operational_transparency: 9.5
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-kingdom
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - europe
    - united-kingdom-ireland
  previous_composite: 17.2
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 23.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/wayhome/wayhome-2026-09-02T170512.png
security:
- kind: domain-security
  name: Wayhome Domain Security
  slug: wayhome-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Wayhome Vulnerability Disclosure
  slug: wayhome-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: wayhome
tags:
- Company
- PropTech
- Fintech
- Real Estate
- Homeownership
- Mortgage Alternative
- Shared Ownership
- United Kingdom
website: https://wayhome.co.uk
---
