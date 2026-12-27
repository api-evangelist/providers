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
    mcp_server: platform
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
  score: 3.2
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 2
common:
- group: auth
  href: https://artifacts.apis.io/cloover/security/cloover-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/cloover-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.cloover.com
- group: company
  title: ''
  type: Blog
  url: https://www.cloover.com/blog
- group: company
  title: ''
  type: BlogRSS
  url: https://www.cloover.com/blog-feed.xml
- group: start
  title: ''
  type: SignUp
  url: https://app.cloover.com/signup
- group: start
  title: ''
  type: Login
  url: https://app.cloover.com/en/login
- group: operate
  title: ''
  type: Support
  url: https://www.cloover.com/kontakt
- group: operate
  title: ''
  type: HelpCenter
  url: https://help.cloover.co/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.cloover.com/nutzungsbedingungen
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.cloover.com/datenschutzbestimmungen
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/cloover/
- group: agent
  href: https://artifacts.apis.io/cloover/mcp/cloover-mcp.yml
  title: Cloover Wix Site MCP
  type: MCPServer
  url: mcp/cloover-mcp.yml
- group: agent
  href: https://artifacts.apis.io/cloover/llms/cloover-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/cloover-llms.txt
- group: commercial
  href: https://artifacts.apis.io/cloover/terms/cloover-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/cloover-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/cloover/privacy/cloover-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/cloover-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/cloover/eligibility/cloover-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/cloover-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/cloover/data-license/cloover-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/cloover-data-license.yml
created: '2026-07-17'
description: Cloover is a climate-fintech company building an all-in-one, "Shopify of energy" platform for the residential renewable-energy transition. It connects the stakeholders of home energy - installers, homeowners (prosumers), manufacturers, energy providers and investors - so small and mid-sized installation firms can sell, quote, finance and manage solar panels, home batteries, heat pumps and EV charging in a single package. The platform pairs installer sales and operations software with embedded financing and energy management, and offers homeowners flexible subscription and financing options. Founded in 2023 and operating primarily in Germany, Austria and wider Europe, Cloover has raised sizeable seed and Series A equity plus a large debt facility and is backed by QED Investors, MMC Ventures, Lowercarbon Capital and others.
image: https://static.wixstatic.com/media/1857a1_d22f80e44f99402bba0db29490a73df5~mv2.png
layout: provider
mcp_servers:
- description: Remote MCP server at www.cloover.com over HTTP; 7 tools listed.
  name: Cloover Wix Site MCP
  slug: cloover-wix-site
modified: '2026-07-18'
name: Cloover
nav: Providers
network: true
overview: 'Cloover is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Fintech, Climate, Renewable Energy, and Solar.


  Cloover''s developer surface includes engineering blog, signup flow, support, and 14 more developer resources.'
random_paper: 2
score:
  band: emerging
  composite: 12.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.48
      facet: regulatory
      mean: 13.2
      score: 10.0
      weight: 0.15
    base: 13.19
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 12.71
  coverage:
    artifact_dirs: 12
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
    discoverability: 58.3
    operational_transparency: 0.0
  previous_composite: 12.7
  provenance:
    mcp: platform-generated
  regulatory:
    applies: true
    matched_via: tags
    regime: Energy & Utilities
    regime_id: energy_utilities
    score: 10.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/cloover/cloover-2026-07-25T205651.png
security:
- kind: domain-security
  name: Cloover Domain Security
  slug: cloover-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
slug: cloover
tags:
- Company
- Fintech
- Climate
- Renewable Energy
- Solar
- Energy
- Embedded Finance
- Installers
website: https://www.cloover.com
---
