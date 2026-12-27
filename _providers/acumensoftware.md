---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - rate-limits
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
    auth_clarity: served
    cli: na
    consent_identity: signal
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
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
    protected_resource_metadata: verified
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 23.9
  scored_at: '2026-12-26'
api_count: 3
apis:
- description: Authenticated REST surface behind the Forcelink mobile field-service ERP, served from the vendor-hosted za2.forcelink.net tenant alongside the Forcelink web login and the Forcelink Android/iOS apps. E
  name: Forcelink REST API
  slug: forcelink-rest-api
- description: Authenticated REST surface consumed by the My Smart City citizen web app at app.mysmart.city. The web client's own JavaScript bundle names the base path /api/msc/rest/smartcitymanager/, and the same o
  name: My Smart City REST API
  slug: my-smart-city-rest-api
- description: Anonymous, remote MCP endpoint served on each of the three Acumen Software marketing domains. It is the Wix platform's Site MCP, not a first-party Acumen or Forcelink product API — the nine tools it r
  name: Acumen Software Site MCP
  slug: acumen-software-site-mcp
artifact_total: 7
common:
- group: company
  title: ''
  type: Blog
  url: https://www.acumensoft.net/newsroom
- group: company
  title: ''
  type: BlogRSS
  url: https://www.acumensoft.net/blog-feed.xml
- group: company
  title: ''
  type: Website
  url: https://www.acumensoft.net/
- group: operate
  title: ''
  type: Support
  url: https://www.acumensoft.net/contact
- group: company
  title: ''
  type: Blog
  url: https://www.forcelink.net/news-forcelink
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.forcelink.net/privacy-policy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.mysmart.city/termsandconditions
- group: start
  title: ''
  type: Login
  url: https://za2.forcelink.net/forcelink/login
- group: agent
  href: https://artifacts.apis.io/acumensoftware/llms/acumensoftware-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/acumensoftware-llms.txt
- group: agent
  href: https://artifacts.apis.io/acumensoftware/mcp/acumensoftware-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/acumensoftware-mcp.yml
- group: design
  href: https://artifacts.apis.io/acumensoftware/conformance/acumensoftware-conformance.yml
  title: ''
  type: Conformance
  url: conformance/acumensoftware-conformance.yml
- group: auth
  href: https://artifacts.apis.io/acumensoftware/conformance/acumensoftware-conformance.yml
  title: ''
  type: Compliance
  url: conformance/acumensoftware-conformance.yml
- group: auth
  href: https://artifacts.apis.io/acumensoftware/security/acumensoftware-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/acumensoftware-domain-security.yml
- group: build
  href: https://artifacts.apis.io/acumensoftware/packages/acumensoftware-packages.yml
  title: ''
  type: Packages
  url: packages/acumensoftware-packages.yml
- group: commercial
  href: https://artifacts.apis.io/acumensoftware/plans/acumensoftware-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/acumensoftware-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/acumensoftware/rate-limits/acumensoftware-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/acumensoftware-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/acumensoftware/terms/acumensoftware-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/acumensoftware-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/acumensoftware/privacy/acumensoftware-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/acumensoftware-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/acumensoftware/eligibility/acumensoftware-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/acumensoftware-eligibility.yml
created: '2026-09-06'
description: Acumen Software is a Johannesburg, South Africa software company founded in 2006 that builds highly configurable mobile SaaS for work, workforce and asset management. Its flagship product Forcelink is a mobile field-service ERP covering work management, workforce scheduling, asset and materials management, fleet, project, facilities, CRM and outage management (Powerlink) for power and water utilities, telecoms, transport, healthcare, forestry, mining, roads, waste, local government and municipal councils. A second product line, My Smart City, is a citizen-engagement platform that lets residents log municipal service faults, book vetted service providers, submit self-meter readings and pay municipal accounts, running on the same Forcelink back end. Both products are delivered as hosted multi-tenant web and mobile apps; the underlying REST surfaces are authenticated tenant APIs with no public developer program or published contract.
image: https://static.wixstatic.com/media/f3eb90_393c3a2fe853418ba367c5553bf6f8cc~mv2.png
layout: provider
mcp_servers:
- description: Remote MCP server at www.acumensoft.net over streamable HTTP; 9 tools listed.
  name: Acumen Software Site MCP
  slug: acumen-software-site-mcp
modified: '2026-10-06'
name: Acumen Software
nav: Providers
network: true
overview: 'Acumen Software is listed with 3 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Field Service Management, Workforce Management, Asset Management, ERP, and Smart Cities.


  Acumen Software''s developer surface includes engineering blog, support, and 17 more developer resources.'
plans:
- name: Acumen Software Plans Pricing
  plan_count: 0
  slug: acumensoftware-plans-pricing
random_paper: 28
rate_limits:
- limit_count: 0
  name: Acumen Software Rate Limits
  slug: acumensoftware-rate-limits
score:
  band: emerging
  composite: 21.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.55
      facet: regulatory
      mean: 13.2
      score: 16.9
      weight: 0.15
    base: 20.52
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 21.08
  coverage:
    artifact_dirs: 16
    catalog_earned: 40.0
    catalog_earned_first_party: 0.0
    catalog_gap: 75.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 44.7
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 7.0
    discoverability: 80.0
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - south-africa
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - africa
  previous_composite: 21.1
  provenance:
    conformance: first-party
    mcp: platform-generated
  regulatory:
    applies: true
    jurisdictions:
    - jurisdiction: EU
      standard: gdpr
    - jurisdiction: UK
      standard: uk-gdpr
    - jurisdiction: ZA
      standard: popia
    jurisdictions_satisfied: 3
    matched_via: tags
    regime: Energy & Utilities
    regime_id: energy_utilities
    score: 16.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/acumensoftware/acumensoftware-2026-10-11T092729.png
security:
- kind: domain-security
  name: Acumen Software Domain Security
  slug: acumensoftware-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
slug: acumensoftware
tags:
- Field Service Management
- Workforce Management
- Asset Management
- ERP
- Smart Cities
- Local Government
- Utilities
- Mobile
- South Africa
- MCP
website: https://www.acumensoft.net/
---
