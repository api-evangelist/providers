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
    consent_identity: signal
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
  score: 1.1
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 1
common:
- group: auth
  href: https://artifacts.apis.io/howdy/security/howdy-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/howdy-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.howdy.com/
- group: company
  title: ''
  type: Blog
  url: https://www.howdy.com/blog/
- group: operate
  title: ''
  type: Support
  url: https://www.howdy.com/faq
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.howdy.com/terms-and-conditions
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.howdy.com/privacy-policy/
- group: agent
  title: ''
  type: LLMsTxt
  url: https://raw.githubusercontent.com/api-evangelist/howdy/refs/heads/main/llms/howdy-llms.txt
- group: auth
  title: ''
  type: DomainSecurity
  url: https://raw.githubusercontent.com/api-evangelist/howdy/refs/heads/main/security/howdy-domain-security.yml
- group: agent
  title: ''
  type: WellKnown
  url: https://raw.githubusercontent.com/api-evangelist/howdy/refs/heads/main/well-known/howdy-well-known.yml
- group: commercial
  href: https://artifacts.apis.io/howdy/terms/howdy-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/howdy-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/howdy/privacy/howdy-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/howdy-privacy-policy.yml
- group: commercial
  href: https://artifacts.apis.io/howdy/data-license/howdy-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/howdy-data-license.yml
created: '2026-07-17'
description: Howdy is a nearshore talent platform that connects US companies with senior software engineers, data, DevOps, design, and product professionals across Latin America. Operating as an employer of record (EOR), Howdy handles recruiting, vetting, payroll, benefits, equipment, compliance, and team performance coaching through physical "Howdy Houses" in cities across the region. Founded in 2018 in Austin, Texas by Jacqueline Samira and Frank Licea, the company went through Y Combinator (W21) and acquired the Brazilian recruiting platform GeekHunter in 2023. It is a services/staffing business with no public developer API; this profile captures its public web, agent-facing, and legal surface.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/howdy.png
layout: provider
modified: '2026-07-19'
name: Howdy
nav: Providers
network: true
overview: 'Howdy is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Staffing, Recruiting, Talent, and Nearshore.


  Howdy''s developer surface includes engineering blog, support, and 10 more developer resources.'
random_paper: 35
score:
  band: minimal
  composite: 9.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.94
      facet: regulatory
      mean: 18.8
      score: 5.9
      weight: 0.15
    base: 11.13
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 9.19
  coverage:
    artifact_dirs: 9
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 19.1
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 3.5
    discoverability: 66.1
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - latin-america
  previous_composite: 9.2
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Employment & Payroll
    regime_id: employment_payroll
    score: 5.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/howdy/howdy-2026-10-11T190405.png
security:
- kind: domain-security
  name: Howdy Domain Security
  slug: howdy-domain-security
  summary_line: TLSv1.3 · DMARC
slug: howdy
tags:
- Company
- Staffing
- Recruiting
- Talent
- Nearshore
- Latin America
- Software Development
- Employer of Record
- Hiring
- Engineering Teams
website: https://www.howdy.com/
---
