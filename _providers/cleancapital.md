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
  href: https://artifacts.apis.io/cleancapital/security/cleancapital-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/cleancapital-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://cleancapital.com/
- group: company
  title: ''
  type: About
  url: https://cleancapital.com/about/
- group: other
  title: ''
  type: Services
  url: https://cleancapital.com/services/
- group: company
  title: ''
  type: Blog
  url: https://cleancapital.com/blog/
- group: company
  title: ''
  type: BlogRSS
  url: https://cleancapital.com/feed/
- group: other
  title: ''
  type: Resources
  url: https://cleancapital.com/thought-leadership/
- group: operate
  title: ''
  type: Contact
  url: https://cleancapital.com/contact/
- group: company
  title: ''
  type: Careers
  url: https://cleancapital.com/careers/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://cleancapital.com/email-privacy-policy/
- group: agent
  href: https://artifacts.apis.io/cleancapital/llms/cleancapital-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/cleancapital-llms.txt
- group: other
  title: ''
  type: SecondaryMarket
  url: https://forgeglobal.com/cleancapital_stock/
- group: other
  href: https://artifacts.apis.io/cleancapital/privacy/cleancapital-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/cleancapital-privacy-policy.yml
coverage:
  checked: '2026-08-09'
  detail: CleanCapital is a solar and storage asset owner and fund manager whose only web property is a WordPress marketing site — every api./developer./docs./portal./login. subdomain resolves to one wildcard A record with no matching TLS certificate, and its customer portal at app.cleancapital.com 301s to the third-party Dock Energy platform rather than to anything CleanCapital operates.
  evidence:
  - status: 404
    url: https://cleancapital.com/openapi.json
  - status: 404
    url: https://cleancapital.com/.well-known/agent-card.json
  - status: 404
    url: https://cleancapital.com/llms.txt
  - status: 0
    url: https://developer.cleancapital.com/
  - status: 301
    url: https://app.cleancapital.com/api/
  reason: not-a-software-company
  state: none
created: '2026-08-09'
description: 'CleanCapital is a New York based clean energy investment firm, founded in 2015, that develops, constructs, acquires, owns and operates distributed-generation solar and energy storage projects across the United States. It concentrates on the commercial and municipal middle market between residential rooftop and utility-scale generation, selling power to businesses, schools, nonprofits, municipalities and community solar subscribers, and it buys operating and late-stage development projects from developers through a dedicated project-acquisition practice. The firm reports more than $1.5 billion of capital deployed, 450+ MW under management, 235 MW developed and constructed, 200+ energy customers and over 1,000 GWh of emissions-free generation, backed by institutional partners including Manulife Investment Management / John Hancock, BlackRock and CarVal Investors. CleanCapital is an asset owner and investment manager rather than a software vendor: it publishes no developer portal,
  no API documentation and no machine-readable API contract, and its customer portal at app.cleancapital.com now redirects to the third-party Dock Energy platform.'
image: https://cleancapital.com/wp-content/uploads/2022/09/CC_Logo_Hero-1.svg
layout: provider
modified: '2026-08-09'
name: CleanCapital
nav: Providers
network: true
overview: 'CleanCapital is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Energy, Clean Energy, Renewable Energy, and Solar.


  CleanCapital''s developer surface includes engineering blog and 12 more developer resources.'
random_paper: 9
score:
  band: minimal
  composite: 6.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.37
      facet: regulatory
      mean: 13.2
      score: 4.1
      weight: 0.15
    base: 7.84
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 6.48
  coverage:
    artifact_dirs: 7
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 12.8
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 2.3
    discoverability: 48.2
    operational_transparency: 0.0
  previous_composite: 6.5
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Energy & Utilities
    regime_id: energy_utilities
    score: 4.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/cleancapital/cleancapital-2026-09-02T145100.png
security:
- kind: domain-security
  name: CleanCapital Domain Security
  slug: cleancapital-domain-security
  summary_line: TLSv1.3 · DMARC
slug: cleancapital
tags:
- Company
- Energy
- Clean Energy
- Renewable Energy
- Solar
- Energy Storage
- Investment
- Asset Management
- Infrastructure
- Sustainability
website: https://cleancapital.com/
---
