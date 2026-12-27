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
- group: auth
  href: https://artifacts.apis.io/dow-chemical/security/dow-chemical-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/dow-chemical-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/dow-chemical/security/dow-chemical-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/dow-chemical-domain-security.yml
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/dow-chemical
- group: company
  title: ''
  type: Website
  url: https://www.dow.com
- group: agent
  href: https://artifacts.apis.io/dow-chemical/well-known/dow-chemical-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/dow-chemical-well-known.yml
- group: auth
  href: https://artifacts.apis.io/dow-chemical/well-known/dow-chemical-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/dow-chemical-security.txt
- group: auth
  href: https://artifacts.apis.io/dow-chemical/security/dow-chemical-vulnerability-disclosure.yml
  title: ''
  type: Security
  url: security/dow-chemical-vulnerability-disclosure.yml
- group: agent
  href: https://artifacts.apis.io/dow-chemical/llms/dow-chemical-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/dow-chemical-llms.txt
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/Dow
- group: operate
  title: ''
  type: Support
  url: https://www.dow.com/en-us/support.html
- group: start
  title: ''
  type: SignUp
  url: https://www.dow.com/en-us/login.html
- group: commercial
  title: ''
  type: TermsOfService
  url: https://legal.dow.com/en-us/terms-of-use
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://legal.dow.com/en-us/privacy-statement
- group: commercial
  href: https://artifacts.apis.io/dow-chemical/terms/dow-chemical-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/dow-chemical-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/dow-chemical/privacy/dow-chemical-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/dow-chemical-privacy-policy.yml
- group: commercial
  href: https://artifacts.apis.io/dow-chemical/data-license/dow-chemical-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/dow-chemical-data-license.yml
coverage:
  checked: '2026-09-07'
  detail: Dow is a chemicals and materials manufacturer with no developer program of any kind — dow.com is an Adobe Experience Manager product-catalog site whose only ordering path is a human web workflow arranged through a customer service representative, and STEP 0b contract discovery found no OpenAPI, GraphQL, MCP, SOAP or agent card on any host it controls; the one machine-readable document Dow does serve is an RFC 9116 security.txt.
  evidence:
  - status: 200
    url: https://www.dow.com/.well-known/security.txt
  - status: 404
    url: https://www.dow.com/openapi.json
  - status: 404
    url: https://www.dow.com/llms.txt
  - status: 404
    url: https://www.dow.com/.well-known/api-catalog
  - status: 404
    url: https://www.dow.com/.well-known/agent-card.json
  - status: 200
    url: https://www.dow.com/en-us/support/order-management.html
  - status: 200
    url: https://api.github.com/orgs/Dow
  reason: not-a-software-company
  state: none
created: '2026-03-24'
description: Dow Chemical, now operating as Dow Inc., is a global materials science company headquartered in Midland, Michigan. Dow develops innovative products and solutions across three segments - Packaging and Specialty Plastics, Industrial Intermediates and Infrastructure, and Performance Materials and Coatings - serving packaging, infrastructure, mobility, and consumer applications.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/dow-chemical.png
layout: provider
modified: '2026-09-07'
name: Dow Inc. (formerly The Dow Chemical Company)
nav: Providers
network: true
overview: 'Dow Inc. (formerly The Dow Chemical Company) is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Materials Science, Chemicals, Manufacturing, Fortune 500, and Specialty Chemicals.


  Dow Inc. (formerly The Dow Chemical Company)''s developer surface includes support, signup flow, and 14 more developer resources.'
press:
- date: ''
  title: Dow to Cut 4500 Employees in AI Overhaul
  url: https://www.wsj.com/business/earnings/dow-dow-q4-earnings-report-2025-11f0e814
- date: ''
  title: Dow to cut about 4500 jobs as emphasis shifts to AI and ...
  url: https://www.houstonpublicmedia.org/articles/news/business/2026/01/30/542113/dow-layoffs-houston-jobs-ai/
- date: ''
  title: Alphabet and Dow's new AI database will sort complex ...
  url: https://trellis.net/article/alphabet-x-dow-complex-plastics-database/
- date: ''
  title: Operations Research and Advanced Analytics at Dow | ORMS ...
  url: https://pubsonline.informs.org/do/10.1287/orms.2023.02.16/full/
- date: ''
  title: Dow launches Transform to Outperform to raise the ...
  url: https://www.prnewswire.com/news-releases/dow-launches-transform-to-outperform-to-raise-the-competitive-industry-benchmark-for-productivity-and-growth-to-enable-improved-returns-302673865.html
random_paper: 37
score:
  band: emerging
  composite: 17.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.84
      facet: regulatory
      mean: 15.1
      score: 20.7
      weight: 0.15
    base: 17.07
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 17.91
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
    developer_ergonomics: 4.7
    discoverability: 66.1
    operational_transparency: 14.3
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-states
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
  previous_composite: 17.9
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 20.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/dow-chemical/dow-chemical-2026-06-20T180207.png
security:
- kind: domain-security
  name: Dow Inc. (formerly The Dow Chemical Company) Domain Security
  slug: dow-chemical-domain-security
  summary_line: TLSv1.3 · DMARC
- kind: vulnerability-disclosure
  name: Dow Inc. (formerly The Dow Chemical Company) Vulnerability Disclosure
  slug: dow-chemical-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: dow-chemical
tags:
- Materials Science
- Chemicals
- Manufacturing
- Fortune 500
- Specialty Chemicals
- Packaging
- Coatings
website: https://www.dow.com
---
