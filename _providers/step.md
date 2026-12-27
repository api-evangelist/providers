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
  title: Beast Industries
  type: ParentCompany
  url: https://apis.io/providers/beast-industries/
- group: auth
  href: https://artifacts.apis.io/step/security/step-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/step-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://step.com
- group: operate
  title: ''
  type: Support
  url: https://help.step.com
- group: company
  title: ''
  type: Blog
  url: https://step.com/money-101
- group: commercial
  title: ''
  type: TermsOfService
  url: https://step.com/policies/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://step.com/policies/privacy
- group: start
  title: ''
  type: SignUp
  url: https://step.com/signup
- group: operate
  title: ''
  type: StatusPage
  url: https://status.step.com
- group: design
  href: https://artifacts.apis.io/step/lifecycle/step-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/step-lifecycle.yml
- group: agent
  href: https://artifacts.apis.io/step/llms/step-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/step-llms.txt
- group: commercial
  href: https://artifacts.apis.io/step/terms/step-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/step-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/step/privacy/step-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/step-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/step/eligibility/step-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/step-eligibility.yml
created: '2026-07-17'
description: Step is an all-in-one mobile banking platform built for teens, young adults, and families. The Step Visa Card is a secured card that builds credit history reported to Experian, Equifax, and TransUnion, and teens can begin building credit before they turn 18 through parent-managed accounts. Step also offers savings rewards, cashback with partner brands, EarlyPay paycheck advances up to $250, commission-free stock investing powered by DriveWealth, early direct deposit, and the Money 101 financial education hub. Banking services are provided by partner Evolve Bank & Trust, Member FDIC. Founded in 2018 in Palo Alto by CJ MacDonald and Alexey Kalinichenko, backed by General Catalyst, and acquired by Beast Industries. Step publishes no public developer API; its programmatic surface is limited to a consumer service status page and a site llms.txt.
image: https://images.ctfassets.net/bkmkssdu4exw/4AmtjJsDFh6FaE3A9yrjTt/5614b55c2840d91cc8b6913db3db86a6/Web_Meta_OG_Image.png
layout: provider
modified: '2026-07-21'
name: Step
nav: Providers
network: true
overview: 'Step is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Fintech, Banking, Teens, and Credit Building.


  Step''s developer surface includes support, engineering blog, signup flow, and 11 more developer resources.'
random_paper: 4
score:
  band: emerging
  composite: 15.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.48
      facet: regulatory
      mean: 20.4
      score: 10.5
      weight: 0.15
    base: 16.46
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 14.97
  coverage:
    artifact_dirs: 11
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 38.3
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 7.0
    discoverability: 55.4
    operational_transparency: 14.3
  previous_composite: 15.0
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Banking & Open Finance
    regime_id: banking_open_finance
    score: 10.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/step/step-2026-09-02T160844.png
security:
- kind: domain-security
  name: Step Domain Security
  slug: step-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
slug: step
tags:
- Company
- Fintech
- Banking
- Teens
- Credit Building
- Payments
- Investing
- Consumer Finance
- Financial Education
website: https://step.com
---
