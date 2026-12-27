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
  href: https://artifacts.apis.io/uni/security/uni-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/uni-domain-security.yml
- group: company
  title: Website
  type: Website
  url: https://www.uni.cards/
- group: company
  title: Blog
  type: Blog
  url: https://www.uni.cards/blog
- group: operate
  title: Support (FAQ)
  type: Support
  url: https://www.uni.cards/faq
- group: commercial
  title: Terms and Conditions + Privacy Policy (PDF)
  type: TermsOfService
  url: https://www.uni.cards/docs/Uni_Terms_and_Conditions_and_Privacy_Policy.pdf
- group: commercial
  title: Privacy Policy
  type: PrivacyPolicy
  url: https://www.uni.cards/privacy-policy-main
- group: start
  title: Sign Up (card application)
  type: SignUp
  url: https://www.uni.cards/apply
- group: build
  title: GitHub Organization
  type: GitHubOrganization
  url: https://github.com/Uni-Cards
- group: agent
  href: https://artifacts.apis.io/uni/llms/uni-llms.txt
  title: LLMs.txt
  type: LLMsTxt
  url: llms/uni-llms.txt
- group: other
  href: https://artifacts.apis.io/uni/privacy/uni-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/uni-privacy-policy.yml
created: '2026-07-17'
description: Uni (Uni Cards) is an Indian consumer credit fintech founded in 2020 by Nitin Gupta, Prateek Jindal, and Laxmikant Vyas that delivers clutter-breaking credit products to consumers in India, including pay-later style credit cards and flexible repayment products. Uni is backed by Lightspeed Venture Partners and General Catalyst. The company is a consumer-facing app-first business and does not currently publish a public developer portal or API surface.
image: https://webcdn.uni.club/images/favicon-48.png
layout: provider
modified: '2026-07-21'
name: Uni
nav: Providers
network: true
overview: 'Uni is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Fintech, Credit, Credit Cards, and Consumer Finance.


  Uni''s developer surface includes engineering blog, support, signup flow, and 7 more developer resources.'
random_paper: 12
score:
  band: emerging
  composite: 12.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.31
      facet: regulatory
      mean: 19.5
      score: 10.8
      weight: 0.15
    base: 13.94
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 12.64
  coverage:
    artifact_dirs: 7
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 31.9
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 7.0
    discoverability: 55.4
    operational_transparency: 4.8
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - india
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - india-south-asia
  previous_composite: 12.6
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Payments
    regime_id: payments
    score: 10.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/uni/uni-2026-09-02T164904.png
security:
- kind: domain-security
  name: Uni Domain Security
  slug: uni-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
slug: uni
tags:
- Company
- Fintech
- Credit
- Credit Cards
- Consumer Finance
- Payments
- India
website: https://www.uni.cards/
---
