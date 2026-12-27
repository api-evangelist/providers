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
  href: https://artifacts.apis.io/voltserver/security/voltserver-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/voltserver-domain-security.yml
- group: agent
  href: https://artifacts.apis.io/voltserver/llms/voltserver-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/voltserver-llms.txt
- group: company
  title: ''
  type: Website
  url: https://voltserver.com
- group: operate
  title: ''
  type: Support
  url: https://voltserver.com/support/
- group: company
  title: ''
  type: Blog
  url: https://voltserver.com/news/
- group: company
  title: ''
  type: BlogRSS
  url: https://voltserver.com/feed/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/VoltServer
- group: commercial
  title: ''
  type: TermsOfService
  url: https://voltserver.com/terms-of-use/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://voltserver.com/privacy-policy/
- group: build
  title: ''
  type: Tools
  url: https://voltserver.com/support/software/
- group: other
  title: ''
  type: Solutions
  url: https://voltserver.com/solutions/
- group: company
  title: ''
  type: About
  url: https://voltserver.com/company/
- group: company
  title: ''
  type: Partners
  url: https://voltserver.com/partners/
- group: other
  title: ''
  type: CaseStudies
  url: https://voltserver.com/resources/case-studies/
- group: operate
  title: ''
  type: ContactUs
  url: https://voltserver.com/sales-support/
- group: company
  title: ''
  type: InvestorRelations
  url: https://voltserver.com/investors/
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/voltserver/
- group: learn
  title: ''
  type: YouTube
  url: https://www.youtube.com/channel/UCzpGyIlBXwD3l8PNRjFj4sw
- group: company
  title: ''
  type: Instagram
  url: https://www.instagram.com/voltserver
- group: commercial
  href: https://artifacts.apis.io/voltserver/terms/voltserver-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/voltserver-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/voltserver/privacy/voltserver-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/voltserver-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/voltserver/eligibility/voltserver-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/voltserver-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/voltserver/data-license/voltserver-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/voltserver-data-license.yml
coverage:
  checked: '2026-09-04'
  detail: VoltServer is a Class 4 fault-managed power hardware manufacturer whose entire published software surface is two downloadable technician utilities on /support/software/ — a Windows Site Tech App and a macOS Discovery Tool, both last released in June 2023 — with no developer portal, no API reference, no spec, and no api/docs/developer subdomain in DNS.
  evidence:
  - status: 200
    url: https://voltserver.com/support/software/
  - status: 404
    url: https://voltserver.com/openapi.json
  - status: 404
    url: https://voltserver.com/.well-known/api-catalog
  - status: 404
    url: https://voltserver.com/llms.txt
  - status: 200
    url: https://voltserver.com/page-sitemap.xml
  reason: no-developer-program
  state: none
created: '2026-09-04'
description: 'VoltServer, Inc. (East Greenwich, Rhode Island, with VoltServer Ltd in Tadley, UK) is the inventor and manufacturer of Digital Electricity, a Class 4 fault-managed power distribution technology. Digital Electricity breaks conventional power into short, digitally analyzed energy packets that are transmitted over Class 2/Class 4 cabling and reconstituted to AC or DC at a receiver, delivering kilowatt-scale power over long distances at the installation cost and safety profile of low-voltage wiring. Products are hardware: Digital Electricity transmitters (TXAC family) and receivers (RXDC, RXAC, TETRA families), sold into service-provider networks, data centers, smart buildings and campuses, industrial and manufacturing sites, building electrification and transportation networks. VoltServer''s published software surface consists of two downloadable end-user utilities — the VoltServer Site Tech App (Windows) and the VoltServer Discovery Tool (macOS) — for commissioning and discovering
  deployed devices. As of the 2026-09-04 probe VoltServer publishes no public API, developer portal, machine-readable specification, SDK or webhook surface.'
image: https://voltserver.com/wp-content/uploads/2021/02/Voltserver_Logo.svg
layout: provider
modified: '2026-09-04'
name: VoltServer
nav: Providers
network: true
overview: 'VoltServer is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Power Distribution, Fault Managed Power, Digital Electricity, and Class 4 Power.


  VoltServer''s developer surface includes support, engineering blog, tooling, YouTube channel, and 19 more developer resources.'
random_paper: 36
score:
  band: emerging
  composite: 12.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.61
      facet: regulatory
      mean: 13.2
      score: 9.1
      weight: 0.15
    base: 12.8
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 12.19
  coverage:
    artifact_dirs: 11
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 29.8
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 7.0
    discoverability: 48.2
    operational_transparency: 4.8
  previous_composite: 12.2
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Energy & Utilities
    regime_id: energy_utilities
    score: 9.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/voltserver/voltserver-2026-10-11T133126.png
security:
- kind: domain-security
  name: VoltServer Domain Security
  slug: voltserver-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: voltserver
tags:
- Company
- Power Distribution
- Fault Managed Power
- Digital Electricity
- Class 4 Power
- Electrical
- Hardware
- Data Center
- Buildings
- Energy
website: https://voltserver.com
---
