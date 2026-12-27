---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - authentication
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
    auth_clarity: bearer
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
  score: 2.5
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 2
common:
- group: auth
  href: https://artifacts.apis.io/upswing/security/upswing-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/upswing-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://upswing.one/
- group: company
  title: ''
  type: Blog
  url: https://upswing.one/news
- group: company
  title: ''
  type: Careers
  url: https://upswing.one/career
- group: company
  title: ''
  type: Partners
  url: https://upswing.one/our-partners
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/upswing-one
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/upswing-financial-technologies/
- group: operate
  title: ''
  type: Contact
  url: mailto:contact@upswing.one
- group: agent
  href: https://artifacts.apis.io/upswing/llms/upswing-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/upswing-llms.txt
- group: agent
  href: https://artifacts.apis.io/upswing/well-known/upswing-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/upswing-well-known.yml
- group: auth
  href: https://artifacts.apis.io/upswing/authentication/upswing-authentication.yml
  title: ''
  type: Authentication
  url: authentication/upswing-authentication.yml
- group: start
  title: ''
  type: DeveloperPortal
  url: https://integration-docs.upswing.one
- group: operate
  title: ''
  type: Support
  url: https://zh.support.upswing.one/portal/en/home
created: '2026-07-17'
description: Upswing Financial Technologies is an Indian open finance-as-a-service platform headquartered in Bengaluru and Mumbai. Its full-stack API platform lets consumer companies embed financial products such as deposits and lending from regulated partner banks (AU Small Finance Bank, DCB Bank, Utkarsh, Shivalik, Unity, South Indian Bank, Suryoday), while Upswing manages the bank integrations and compliance. Backed by QED Investors and Quona Capital. Upswing publishes no public developer portal or API documentation; its APIs are offered to partners under commercial agreements.
image: https://cdn.prod.website-files.com/640f1cf7637b80779a61f818/65d309ac6e4a0177aef94e99_webclip.svg
layout: provider
modified: '2026-07-21'
name: Upswing
nav: Providers
network: true
overview: 'Upswing is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Fintech, Open Finance, Embedded Finance, and Banking.


  Upswing''s developer surface includes engineering blog, authentication, support, and 10 more developer resources.'
random_paper: 21
score:
  band: minimal
  composite: 8.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.84
      facet: regulatory
      mean: 20.4
      score: 8.1
      weight: 0.15
    base: 9.88
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 8.04
  coverage:
    artifact_dirs: 8
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 0.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 18.6
    discoverability: 55.4
    operational_transparency: 4.8
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - india
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - india-south-asia
  previous_composite: 8.0
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Banking & Open Finance
    regime_id: banking_open_finance
    score: 8.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/upswing/upswing-2026-09-02T165126.png
security:
- kind: authentication
  name: Upswing Authentication
  slug: upswing-authentication
  summary_line: openIdConnect · 1 scheme
- kind: domain-security
  name: Upswing Domain Security
  slug: upswing-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: upswing
tags:
- Company
- Fintech
- Open Finance
- Embedded Finance
- Banking
- India
- Deposits
- Lending
website: https://upswing.one/
---
