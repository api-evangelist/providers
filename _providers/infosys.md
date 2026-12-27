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
    agent_skills: partial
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
  score: 4.0
  scored_at: '2026-12-26'
api_count: 2
apis:
- description: Public Open Bank Project sandbox instance hosted by Infosys Finacle that exposes standard OBP REST APIs for accounts, transactions, customers, and consents. Useful for developers exploring Finacle ban
  name: Infosys Finacle Open Bank Project Sandbox
  slug: finacle-obp-sandbox
- description: Banking API Platform from Infosys delivering open banking APIs across deposits, loans, payments, trade finance, and data privacy, bundled with API management, developer portal, API composer, and conse
  name: Infosys Banking API Platform
  slug: banking-api-platform
artifact_total: 4
common:
- group: auth
  href: https://artifacts.apis.io/infosys/security/infosys-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/infosys-domain-security.yml
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/infosys
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/infosys
- group: company
  title: ''
  type: Website
  url: https://www.infosys.com
- group: docs
  title: ''
  type: Documentation
  url: https://www.finacle.com/solution/api-connect/
- group: other
  title: ''
  type: Finacle Product
  url: https://www.finacle.com
- group: start
  title: ''
  type: Open Bank Project Sandbox
  url: https://infosys-finacle.openbankproject.com
created: '2026-05-11'
description: Infosys is a global IT services, consulting, and outsourcing company headquartered in Bengaluru, India, providing digital transformation, cloud, AI, and business process services. Through its Finacle banking software product and Banking API Platform, Infosys exposes open banking APIs for deposits, loans, payments, trade finance, and data privacy, along with a configurable developer portal, API composer, and consent management. A public Finacle Open Bank Project sandbox is also available for developers to explore banking APIs.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/infosys.png
layout: provider
mcp_servers:
- description: Remote MCP server at www.openbankproject.com over HTTP.
  name: Infosys MCP Server
  slug: infosys
modified: '2026-05-11'
name: Infosys
nav: Providers
network: true
overview: 'Infosys is listed with 2 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include IT Services, Consulting, Banking, Open Banking, and Finacle.


  Infosys'' developer surface includes documentation and 6 more developer resources.'
random_paper: 19
score:
  band: minimal
  composite: 6.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -2.52
      facet: regulatory
      mean: 20.4
      score: 3.6
      weight: 0.15
    base: 8.48
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 5.96
  coverage:
    artifact_dirs: 7
    catalog_earned: 32.0
    catalog_earned_first_party: 0.0
    catalog_gap: 83.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 0.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 9.3
    discoverability: 60.0
    operational_transparency: 4.8
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - india
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - india-south-asia
  previous_composite: 6.0
  provenance:
    mcp: site-plugin
  regulatory:
    applies: true
    matched_via: tags
    regime: Banking & Open Finance
    regime_id: banking_open_finance
    score: 3.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/infosys/infosys-2026-06-20T183341.png
security:
- kind: domain-security
  name: Infosys Domain Security
  slug: infosys-domain-security
  summary_line: TLSv1.3 · DNSSEC · DMARC
slug: infosys
tags:
- IT Services
- Consulting
- Banking
- Open Banking
- Finacle
- Digital Transformation
- Cloud
website: https://www.infosys.com
---
