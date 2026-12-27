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
  band: agent-aware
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
    markdown_negotiation: true
    mcp_registry_listing: na
    mcp_server: verified
    mcp_tool_quality: full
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
  score: 12.8
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 2
common:
- group: company
  title: ''
  type: Website
  url: https://www.rekordsoftware.com
- group: company
  title: ''
  type: Blog
  url: https://www.rekordsoftware.com/blog
- group: start
  title: ''
  type: Login
  url: http://app.rekordsoftware.com/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.rekordsoftware.com/terms-and-conditions
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.rekordsoftware.com/privacy-policy
- group: auth
  href: https://artifacts.apis.io/rekord/security/rekord-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/rekord-domain-security.yml
- group: agent
  href: https://artifacts.apis.io/rekord/llms/rekord-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/rekord-llms.txt
- group: commercial
  href: https://artifacts.apis.io/rekord/terms/rekord-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/rekord-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/rekord/privacy/rekord-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/rekord-privacy-policy.yml
- group: commercial
  href: https://artifacts.apis.io/rekord/data-license/rekord-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/rekord-data-license.yml
created: '2026-07-17'
description: Rekord is a Dublin-based fintech platform that helps banks and fintechs automate credit underwriting and customer onboarding. Its AI-native decisioning platform unifies data from many sources into a single view, orchestrates decision workflows, runs a natural-language policy engine, and provides AI-assisted case management so credit and risk teams can make defensible, transparent decisions at scale. Rekord surfaces the signal buried in large volumes of applicant and transaction data to speed underwriting and onboarding while enforcing identity verification and compliance. It is a portfolio company of point-nine. Rekord does not currently publish a public developer API, documentation portal, or machine discovery surface; this profile captures its public identity and domain-security posture for the API Evangelist network.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/rekord.png
layout: provider
mcp_servers:
- description: Remote MCP server at docs.rekordsoftware.com over HTTP; 4 tools listed.
  name: rekord MCP Server
  slug: rekord
modified: '2026-07-21'
name: rekord
nav: Providers
network: true
overview: 'rekord is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Fintech, Underwriting, Onboarding, and Credit Risk.


  rekord''s developer surface includes engineering blog and 9 more developer resources.'
random_paper: 7
score:
  band: emerging
  composite: 13.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.89
      facet: regulatory
      mean: 16.6
      score: 10.7
      weight: 0.15
    base: 13.95
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 13.07
  coverage:
    artifact_dirs: 10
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
    developer_ergonomics: 2.3
    discoverability: 58.3
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - ireland
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - europe
    - united-kingdom-ireland
  previous_composite: 13.1
  provenance:
    mcp: first-party
  regulatory:
    applies: true
    matched_via: tags
    regime: Insurance
    regime_id: insurance
    score: 10.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/rekord/rekord-2026-10-11T193410.png
security:
- kind: domain-security
  name: rekord Domain Security
  slug: rekord-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
slug: rekord
tags:
- Company
- Fintech
- Underwriting
- Onboarding
- Credit Risk
- Decisioning
- Banking
- Compliance
website: https://www.rekordsoftware.com
---
