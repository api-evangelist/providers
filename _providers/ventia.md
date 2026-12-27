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
  href: https://artifacts.apis.io/ventia/hosts/ventia-hosts.yml
  title: ''
  type: Hosts
  url: hosts/ventia-hosts.yml
- group: other
  href: https://artifacts.apis.io/ventia/vendors/ventia-vendors.yml
  title: ''
  type: Vendors
  url: vendors/ventia-vendors.yml
- group: start
  title: ''
  type: SignUp
  url: https://ventia.com/insights/our-thinking/register-once-practise-anywhere-the-case-for-engineering-reform
- group: company
  title: ''
  type: Website
  url: https://ventia.com/
- group: auth
  href: https://artifacts.apis.io/ventia/security/ventia-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/ventia-domain-security.yml
- group: company
  title: ''
  type: About
  url: https://ventia.com/who-we-are/about-us
- group: operate
  title: ''
  type: Support
  url: https://ventia.com/contact
- group: company
  title: ''
  type: Blog
  url: https://ventia.com/insights
- group: company
  title: ''
  type: Newsroom
  url: https://ventia.com/newsroom
- group: company
  title: ''
  type: InvestorRelations
  url: https://ventia.com/investor-centre
- group: company
  title: ''
  type: Careers
  url: https://ventia.com/work-with-us/careers
- group: commercial
  title: ''
  type: TermsOfService
  url: https://ventia.com/content/dam/ventia/common/documents/terms_of_use.pdf
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://ventia.com/content/dam/ventia/common/documents/Privacy_Statement.pdf
- group: commercial
  title: ''
  type: Legal
  url: https://ventia.com/legal
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/vnt/
- group: other
  title: ''
  type: X
  url: https://x.com/VentiaServices
- group: commercial
  href: https://artifacts.apis.io/ventia/terms/ventia-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/ventia-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/ventia/privacy/ventia-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/ventia-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/ventia/eligibility/ventia-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/ventia-eligibility.yml
created: '2026-10-22'
description: 'Ventia (ASX: VNT) is a leading essential infrastructure services provider in Australia and New Zealand, with over 35,000 employees and subcontractors across more than 400 sites. It operates, maintains and manages infrastructure spanning transport and energy networks, critical utilities and water, telecommunications, defence, schools and hospitals, including capital works, maintenance and digital solutions services. Surfaced via the API Evangelist harvest backlog (australia-apidays-2026); no public developer portal or API documentation was found on ventia.com.'
image: https://www.ventia.com/content/dam/ventia/logos/logoVentia.jpg
layout: provider
modified: '2026-10-22'
name: Ventia
nav: Providers
network: true
overview: 'Ventia is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Infrastructure Services, Facilities Management, Utilities, and Transport.


  Ventia''s developer surface includes signup flow, support, engineering blog, legal docs, and 15 more developer resources.'
random_paper: 7
score:
  band: emerging
  composite: 12.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.68
      facet: regulatory
      mean: 20.4
      score: 9.2
      weight: 0.15
    base: 14.06
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 12.38
  coverage:
    artifact_dirs: 12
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
    discoverability: 50.0
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - australia
    - new-zealand
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - anz
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 12.4
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: tags
    regime: Telecommunications
    regime_id: telecommunications
    score: 9.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/ventia/ventia-2026-11-03T145658.png
security:
- kind: domain-security
  name: Ventia Domain Security
  slug: ventia-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: ventia
tags:
- Company
- Infrastructure Services
- Facilities Management
- Utilities
- Transport
- Defence
- Telecommunications
- Australia
- New Zealand
website: https://ventia.com/
---
