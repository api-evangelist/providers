---
access_model:
  confidence: high
  gated: none
  gated_source:
  - onboarding
  label: Freemium · Self-serve signup
  onboarding: self-serve
  pricing: freemium
  public: false
  source:
  - plans
  - authentication
  - security
  - sandbox
  trial: false
  try_now: true
agent_readiness:
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: false
    agentic_commerce: false
    auth_clarity: bearer
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: derived
    event_surface_described: verified
    idempotency: false
    markdown_negotiation: true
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
  score: 21.0
  scored_at: '2026-12-26'
api_count: 2
apis:
- description: inFakt's REST API (v3) for automating invoicing and accounting. Resources are addressed with a .json extension under /api/v3/ and authenticated with a per-account API key sent in the X-inFakt-ApiKey h
  name: inFakt API v3
  slug: infakt-api-v3
- description: inFakt API as documented publicly. Contract generated from the documentation by API Evangelist (2026-12-10); not the provider's own document.
  name: inFakt API
  slug: infakt-api
artifact_total: 14
asyncapis:
- description: ''
  name: Infakt Webhooks
  slug: infakt-webhooks
common:
- group: other
  href: https://artifacts.apis.io/infakt/capabilities/infakt-capability-edges.yml
  title: inFakt Business Capability Map
  type: CapabilityMap
  url: capabilities/infakt-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/infakt/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: operate
  href: https://artifacts.apis.io/infakt/changelog/infakt-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/infakt-changelog.yml
- group: commercial
  href: https://artifacts.apis.io/infakt/plans/infakt-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/infakt-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/infakt/rules/infakt-rules.yml
  title: ''
  type: Spectral
  url: rules/infakt-rules.yml
- group: design
  href: https://artifacts.apis.io/infakt/vocabulary/infakt-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/infakt-vocabulary.yml
- group: operate
  href: https://artifacts.apis.io/infakt/lifecycle/infakt-lifecycle.yml
  title: ''
  type: Deprecation
  url: lifecycle/infakt-lifecycle.yml
- group: other
  href: https://artifacts.apis.io/infakt/hosts/infakt-hosts.yml
  title: ''
  type: Hosts
  url: hosts/infakt-hosts.yml
- group: build
  href: https://artifacts.apis.io/infakt/integrations/infakt-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/infakt-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/infakt/vendors/infakt-vendors.yml
  title: ''
  type: Vendors
  url: vendors/infakt-vendors.yml
- group: build
  href: https://artifacts.apis.io/infakt/packages/infakt-packages.yml
  title: ''
  type: SDKs
  url: packages/infakt-packages.yml
- group: build
  href: https://artifacts.apis.io/infakt/packages/infakt-packages.yml
  title: ''
  type: Packages
  url: packages/infakt-packages.yml
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/infakt
- group: company
  title: ''
  type: BlogRSS
  url: https://www.infakt.pl/blog/feed/
- group: auth
  href: https://artifacts.apis.io/infakt/security/infakt-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/infakt-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/infakt/security/infakt-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/infakt-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.infakt.pl
- group: start
  title: ''
  type: DeveloperPortal
  url: https://www.infakt.pl/api/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.infakt.pl/
- group: docs
  title: ''
  type: APIReference
  url: https://docs.infakt.pl/
- group: start
  title: ''
  type: GettingStarted
  url: https://www.infakt.pl/integracje-z-infakt-za-pomoca-api/
- group: operate
  title: ''
  type: Support
  url: https://pomoc.infakt.pl/hc/pl
- group: company
  title: ''
  type: Blog
  url: https://www.infakt.pl/blog/
- group: commercial
  title: ''
  type: Pricing
  url: https://www.infakt.pl/cennik/
- group: start
  title: ''
  type: SignUp
  url: https://konto.infakt.pl/rejestracja
- group: start
  title: ''
  type: Login
  url: https://konto.infakt.pl/zaloguj
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.infakt.pl/owu/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.infakt.pl/polityka-prywatnosci/
- group: operate
  title: ''
  type: StatusPage
  url: https://status.infakt.pl/
- group: auth
  title: ''
  type: Security
  url: https://www.infakt.pl/bugbounty/
- group: operate
  title: ''
  type: ChangeLog
  url: https://www.infakt.pl/historia-zmian-w-aplikacji-infakt/
- group: agent
  href: https://artifacts.apis.io/infakt/llms/infakt-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/infakt-llms.txt
- group: agent
  href: https://artifacts.apis.io/infakt/well-known/infakt-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/infakt-well-known.yml
- group: auth
  href: https://artifacts.apis.io/infakt/well-known/infakt-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/infakt-security.txt
- group: agent
  href: https://artifacts.apis.io/infakt/mcp/infakt-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/infakt-mcp.yml
- group: auth
  href: https://artifacts.apis.io/infakt/authentication/infakt-authentication.yml
  title: ''
  type: Authentication
  url: authentication/infakt-authentication.yml
- group: design
  href: https://artifacts.apis.io/infakt/conventions/infakt-conventions.yml
  title: ''
  type: Conventions
  url: conventions/infakt-conventions.yml
- group: design
  href: https://artifacts.apis.io/infakt/errors/infakt-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/infakt-problem-types.yml
- group: design
  href: https://artifacts.apis.io/infakt/lifecycle/infakt-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/infakt-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/infakt/conformance/infakt-conformance.yml
  title: ''
  type: Conformance
  url: conformance/infakt-conformance.yml
- group: design
  href: https://artifacts.apis.io/infakt/data-model/infakt-data-model.yml
  title: ''
  type: DataModel
  url: data-model/infakt-data-model.yml
- group: start
  href: https://artifacts.apis.io/infakt/sandbox/infakt-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/infakt-sandbox.yml
- group: design
  href: https://artifacts.apis.io/infakt/asyncapi/infakt-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/infakt-webhooks.yml
- group: other
  href: https://artifacts.apis.io/infakt/eligibility/infakt-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/infakt-eligibility.yml
coverage:
  detail: the company serves an API surface but requires credentials before any description of it can be read
  evidence:
  - status: null
    url: https://docs.infakt.pl/mcp
  - status: 401
    url: https://api.infakt.pl/mcp
  - status: 401
    url: https://pomoc.infakt.pl/mcp
  - status: 200
    url: https://www.infakt.pl
  reason: partner-login
  state: gated
created: '2026-07-17'
description: inFakt is a Polish fintech platform that combines invoicing software, online accounting, and dedicated bookkeeper services for sole proprietors (JDG), limited-liability companies (sp. z o.o.), foundations and other business types operating in Poland. Used by over 460,000 companies and headquartered in Kraków, inFakt offers a web app, iOS/Android mobile apps, deep KSeF (Poland's National e-Invoice System) integration, and a REST API (v3, JSON) for third-party integrations. The API exposes invoices, clients, products, costs, bank accounts, VAT exemptions, payment methods and business-activity data so e-commerce shops, CRMs and accounting tools can automate invoicing, cost booking and tax compliance. inFakt also publishes a hosted MCP server so AI agents can operate a company's accounting through Claude and other MCP clients.
image: https://www.infakt.pl/images/logo-infakt.png
layout: provider
mcp_servers:
- description: Remote MCP server at app.infakt.pl over HTTP; 5 tools listed.
  name: inFakt MCP
  slug: infakt-mcp
modified: '2026-10-06'
name: inFakt
nav: Providers
network: true
overview: 'inFakt is listed with 2 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Accounting, Invoicing, Fintech, and Bookkeeping.


  The inFakt catalog on APIs.io includes 1 event-driven AsyncAPI specification and 1 Spectral governance ruleset.


  inFakt''s developer surface includes changelog, documentation, API reference, getting-started guide, support, engineering blog, pricing, and 37 more developer resources.'
plans:
- name: inFakt Plans Pricing
  plan_count: 4
  slug: infakt-plans-pricing
random_paper: 37
rules:
- authorship: generated
  effective_rule_count: 75
  extends:
  - spectral:oas
  name: inFakt API Rules
  rule_count: 34
  severity_counts:
    error: 31
    hint: 0
    info: 1
    warn: 2
  slug: infakt-rules
score:
  band: developing
  composite: 51.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.88
      facet: regulatory
      mean: 15.1
      score: 34.3
      weight: 0.15
    base: 48.2
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 51.08
  coverage:
    artifact_dirs: 32
    catalog_earned: 49.8
    catalog_earned_first_party: 12.0
    catalog_gap: 65.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 63.8
    contract_governance: 22.0
    contract_quality: 18.6
    developer_ergonomics: 71.5
    discoverability: 64.3
    operational_transparency: 57.1
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - poland
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - cee
    - europe
  previous_composite: 51.1
  provenance:
    conformance: derived
    contracts:
      callable: 0.0
      derived: 1
      marker_coverage: 100.0
      total: 1
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    jurisdictions:
    - jurisdiction: EU
      standard: gdpr
    jurisdictions_satisfied: 1
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 34.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/infakt/infakt-2026-07-25T222350.png
security:
- kind: authentication
  name: inFakt Authentication
  slug: infakt-authentication
  summary_line: apiKey · 1 scheme
- kind: domain-security
  name: inFakt Domain Security
  slug: infakt-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
- kind: vulnerability-disclosure
  name: inFakt Vulnerability Disclosure
  slug: infakt-vulnerability-disclosure
  summary_line: security.txt · contact published
skill_count: 5
skills:
- name: infakt-bank-accounts-create-and-manage
  slug: infakt-bank-accounts-create-and-manage
  url: https://artifacts.apis.io/infakt/skills/infakt-bank-accounts-create-and-manage.md
- name: infakt-create-and-email-invoice
  slug: infakt-create-and-email-invoice
  url: https://artifacts.apis.io/infakt/skills/infakt-create-and-email-invoice.md
- name: infakt-create-and-fetch-client
  slug: infakt-create-and-fetch-client
  url: https://artifacts.apis.io/infakt/skills/infakt-create-and-fetch-client.md
- name: infakt-create-and-fetch-product
  slug: infakt-create-and-fetch-product
  url: https://artifacts.apis.io/infakt/skills/infakt-create-and-fetch-product.md
- name: infakt-create-and-pay-invoice-async
  slug: infakt-create-and-pay-invoice-async
  url: https://artifacts.apis.io/infakt/skills/infakt-create-and-pay-invoice-async.md
slug: infakt
tags:
- Company
- Accounting
- Invoicing
- Fintech
- Bookkeeping
- E-Invoicing
- KSeF
- Tax
- Poland
- Small Business
website: https://www.infakt.pl
---
