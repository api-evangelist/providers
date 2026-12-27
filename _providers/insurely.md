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
  - sandbox
  trial: false
  try_now: false
agent_readiness:
  band: agent-aware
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
    error_semantics: documented
    event_surface_described: verified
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
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 22.2
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Create end users, capture consent, run data collections (including PSD2 banking data), and retrieve structured wealth data. Dual auth (backend API key + per-user JWT), date-based versioning, and colle
  name: Insurely Open Finance API
  slug: insurely-open-finance-api
artifact_total: 5
asyncapis:
- description: ''
  name: Insurely Collection Webhooks
  slug: insurely-collection-webhooks
common:
- group: company
  title: ''
  type: BlogRSS
  url: https://www.insurely.com/blog/rss.xml
- group: company
  title: ''
  type: Website
  url: https://www.insurely.com/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://hub.insurely.com/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.insurely.com/integration
- group: docs
  title: ''
  type: APIReference
  url: https://docs.insurely.com/integration/api/collecting-psd2-data/
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.insurely.com/integration/api/quick-start/
- group: start
  title: ''
  type: SignUp
  url: https://hub.insurely.com/login/register
- group: operate
  title: ''
  type: Support
  url: https://www.insurely.com/contact
- group: company
  title: ''
  type: Blog
  url: https://www.insurely.com/blog
- group: operate
  title: ''
  type: StatusPage
  url: https://status.insurely.com
- group: auth
  href: https://artifacts.apis.io/insurely/authentication/insurely-authentication.yml
  title: ''
  type: Authentication
  url: authentication/insurely-authentication.yml
- group: design
  href: https://artifacts.apis.io/insurely/conventions/insurely-conventions.yml
  title: ''
  type: Conventions
  url: conventions/insurely-conventions.yml
- group: design
  href: https://artifacts.apis.io/insurely/asyncapi/insurely-collection-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/insurely-collection-webhooks.yml
- group: design
  href: https://artifacts.apis.io/insurely/errors/insurely-collection-states.yml
  title: ''
  type: ErrorCatalog
  url: errors/insurely-collection-states.yml
- group: design
  href: https://artifacts.apis.io/insurely/lifecycle/insurely-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/insurely-lifecycle.yml
- group: start
  href: https://artifacts.apis.io/insurely/sandbox/insurely-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/insurely-sandbox.yml
- group: agent
  href: https://artifacts.apis.io/insurely/mcp/insurely-mcp.yml
  title: ''
  type: X-MCPServerCandidate
  url: mcp/insurely-mcp.yml
- group: agent
  href: https://artifacts.apis.io/insurely/llms/insurely-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/insurely-llms.txt
- group: design
  href: https://artifacts.apis.io/insurely/conformance/insurely-conformance.yml
  title: ''
  type: Conformance
  url: conformance/insurely-conformance.yml
- group: auth
  title: ''
  type: Compliance
  url: https://trust.insurely.com/
- group: auth
  href: https://artifacts.apis.io/insurely/security/insurely-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/insurely-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/insurely/security/insurely-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/insurely-domain-security.yml
- group: auth
  title: ''
  type: Security
  url: https://www.insurely.com/security
created: '2026-07-17'
description: Insurely is a European open finance platform that provides real-time access to consented, structured financial data across investments, pensions, insurance, savings, and credit. Its Open Finance API lets financial institutions, fintechs, and AI companies create end users, capture user consent, run data collections (including PSD2 banking data), and retrieve normalized wealth data through a signal-and-fetch webhook model. The API pairs a static backend API key with short-lived per-user JWT session tokens, pins versions via a date-based Insurely-Version header, and runs on EU-only AWS infrastructure under ISO/IEC 27001 certification and GDPR compliance. Insurely is backed by Insight Partners.
image: https://assets.insurely.com/images/favicon.png
layout: provider
modified: '2026-10-06'
name: Insurely
nav: Providers
network: true
overview: 'Insurely is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Open Finance, Insurance, Fintech, and PSD2.


  The Insurely catalog on APIs.io includes 1 event-driven AsyncAPI specification.


  Insurely''s developer surface includes documentation, API reference, getting-started guide, signup flow, support, engineering blog, authentication, and 16 more developer resources.'
random_paper: 11
score:
  band: thin
  composite: 35.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.18
      facet: regulatory
      mean: 20.4
      score: 19.2
      weight: 0.15
    base: 35.61
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 35.43
  coverage:
    artifact_dirs: 15
    catalog_earned: 37.0
    catalog_earned_first_party: 0.0
    catalog_gap: 78.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 12.8
    contract_governance: 18.2
    contract_quality: 39.0
    developer_ergonomics: 53.5
    discoverability: 73.2
    operational_transparency: 23.8
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - europe
  previous_composite: 35.4
  provenance:
    conformance: first-party
    mcp: derived
  regulatory:
    applies: true
    jurisdictions:
    - jurisdiction: EU
      standard: gdpr
    - jurisdiction: EU
      standard: psd2
    jurisdictions_satisfied: 1
    matched_via: tags
    regime: Banking & Open Finance
    regime_id: banking_open_finance
    score: 19.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/insurely/insurely-2026-07-25T222626.png
security:
- kind: authentication
  name: Insurely Authentication
  slug: insurely-authentication
  summary_line: apiKey/http · 2 schemes
- kind: domain-security
  name: Insurely Domain Security
  slug: insurely-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
- kind: trust-center
  name: Insurely Trust Center
  slug: insurely-trust-center
  summary_line: ISO 27001, GDPR
slug: insurely
tags:
- Company
- Open Finance
- Insurance
- Fintech
- PSD2
- Financial Data
- Data Aggregation
- Pensions
- Wealth
- Europe
website: https://www.insurely.com/
---
