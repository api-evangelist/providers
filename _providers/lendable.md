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
  url: https://www.lendable.co.uk/
- group: start
  title: ''
  type: Login
  url: https://www.lendable.co.uk/login
- group: operate
  title: ''
  type: Support
  url: https://www.lendable.co.uk/help-and-support
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.lendable.co.uk/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.lendable.co.uk/privacy
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/Lendable
- group: build
  href: https://artifacts.apis.io/lendable/packages/lendable-packages.yml
  title: ''
  type: Packages
  url: packages/lendable-packages.yml
- group: agent
  href: https://artifacts.apis.io/lendable/well-known/lendable-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/lendable-well-known.yml
- group: auth
  href: https://artifacts.apis.io/lendable/well-known/lendable-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/lendable-security.txt
- group: agent
  href: https://artifacts.apis.io/lendable/llms/lendable-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/lendable-llms.txt
- group: auth
  title: ''
  type: Security
  url: https://www.lendable.co.uk/.well-known/security.txt
- group: auth
  href: https://artifacts.apis.io/lendable/security/lendable-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/lendable-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/lendable/security/lendable-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/lendable-domain-security.yml
- group: commercial
  href: https://artifacts.apis.io/lendable/terms/lendable-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/lendable-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/lendable/privacy/lendable-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/lendable-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/lendable/eligibility/lendable-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/lendable-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/lendable/data-license/lendable-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/lendable-data-license.yml
created: '2026-07-17'
description: Lendable Ltd is a UK consumer lending fintech founded in 2014 and headquartered in London, offering unsecured personal loans directly to borrowers through a fully digital application. The company underwrites with technology and data analytics rather than relying on a credit score alone, describing its approach as looking at all of an applicant's data together to produce a personalised quote in minutes without paper forms or branch visits. Lendable distributes through the major UK price-comparison platforms including ClearScore, Compare the Market, MoneySuperMarket, Experian, TotallyMoney, TransUnion and Go.Compare. It is authorised and regulated by the Financial Conduct Authority (FCA reference 720261, company number 08828186) and is a CIFAS member. Lendable publishes no public developer API or developer portal — its public technical surface is an RFC 9116 security.txt, an llms.txt, and a set of first-party open source PHP/Symfony engineering libraries on Packagist and GitHub.
image: https://www.lendable.co.uk/meta-icons/open-graph/1200x630.jpg
layout: provider
modified: '2026-07-19'
name: Lendable
nav: Providers
network: true
overview: 'Lendable is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Financial Services, Lending, Personal Loans, and Consumer Credit.


  Lendable''s developer surface includes support and 16 more developer resources.'
random_paper: 23
score:
  band: emerging
  composite: 17.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.19
      facet: regulatory
      mean: 15.1
      score: 23.0
      weight: 0.15
    base: 15.8
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 16.98
  coverage:
    artifact_dirs: 12
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 40.4
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 4.7
    discoverability: 55.4
    operational_transparency: 9.5
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-kingdom
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - europe
    - united-kingdom-ireland
  previous_composite: 17.0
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
screenshot: https://apis.io/screenshots/lendable/lendable-2026-07-25T224856.png
security:
- kind: domain-security
  name: Lendable Domain Security
  slug: lendable-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Lendable Vulnerability Disclosure
  slug: lendable-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: lendable
tags:
- Company
- Financial Services
- Lending
- Personal Loans
- Consumer Credit
- Fintech
- United Kingdom
website: https://www.lendable.co.uk/
---
