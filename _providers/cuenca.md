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
    error_semantics: documented
    event_surface_described: verified
    idempotency: documented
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
  score: 25.7
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: 'REST API for Cuenca''s banking-as-a-service platform in Mexico: SPEI / internal transfers, deposits, CLABE accounts, debit card issuing and card transactions, bill payments, balances, statements, webho'
  name: Cuenca API
  slug: cuenca-api
artifact_total: 6
asyncapis:
- description: ''
  name: Cuenca Webhooks
  slug: cuenca-webhooks
common:
- group: company
  title: ''
  type: Website
  url: https://cuenca.com
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/cuenca-mx
- group: docs
  title: ''
  type: Documentation
  url: https://github.com/cuenca-mx/cuenca-python
- group: docs
  title: ''
  type: APIReference
  url: https://github.com/cuenca-mx/cuenca-python#readme
- group: start
  title: ''
  type: GettingStarted
  url: https://github.com/cuenca-mx/cuenca-python#authentication
- group: operate
  title: ''
  type: Support
  url: https://cuenca.com/faq
- group: commercial
  title: ''
  type: Pricing
  url: https://cuenca.com/comisiones
- group: commercial
  title: ''
  type: TermsOfService
  url: https://cuenca.com/contrato-adhesion
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://cuenca.com/aviso-privacidad
- group: operate
  title: ''
  type: StatusPage
  url: https://cuenca.statuspage.io
- group: build
  href: https://artifacts.apis.io/cuenca/packages/cuenca-packages.yml
  title: ''
  type: Packages
  url: packages/cuenca-packages.yml
- group: build
  href: https://artifacts.apis.io/cuenca/packages/cuenca-packages.yml
  title: ''
  type: SDKs
  url: packages/cuenca-packages.yml
- group: auth
  href: https://artifacts.apis.io/cuenca/authentication/cuenca-authentication.yml
  title: ''
  type: Authentication
  url: authentication/cuenca-authentication.yml
- group: design
  href: https://artifacts.apis.io/cuenca/conventions/cuenca-conventions.yml
  title: ''
  type: Conventions
  url: conventions/cuenca-conventions.yml
- group: design
  href: https://artifacts.apis.io/cuenca/conventions/cuenca-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/cuenca-conventions.yml
- group: design
  href: https://artifacts.apis.io/cuenca/errors/cuenca-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/cuenca-problem-types.yml
- group: build
  href: https://artifacts.apis.io/cuenca/errors/cuenca-decline-codes.yml
  title: ''
  type: DeclineCodes
  url: errors/cuenca-decline-codes.yml
- group: design
  href: https://artifacts.apis.io/cuenca/lifecycle/cuenca-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/cuenca-lifecycle.yml
- group: start
  href: https://artifacts.apis.io/cuenca/sandbox/cuenca-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/cuenca-sandbox.yml
- group: design
  href: https://artifacts.apis.io/cuenca/data-model/cuenca-data-model.yml
  title: ''
  type: DataModel
  url: data-model/cuenca-data-model.yml
- group: design
  href: https://artifacts.apis.io/cuenca/conformance/cuenca-conformance.yml
  title: ''
  type: Conformance
  url: conformance/cuenca-conformance.yml
- group: design
  href: https://artifacts.apis.io/cuenca/asyncapi/cuenca-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/cuenca-webhooks.yml
- group: design
  href: https://artifacts.apis.io/cuenca/components/cuenca-components.yml
  title: ''
  type: Components
  url: components/cuenca-components.yml
- group: agent
  href: https://artifacts.apis.io/cuenca/mcp/cuenca-mcp.yml
  title: ''
  type: X-MCPServerCandidate
  url: mcp/cuenca-mcp.yml
- group: agent
  href: https://artifacts.apis.io/cuenca/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: agent
  href: https://artifacts.apis.io/cuenca/llms/cuenca-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/cuenca-llms.txt
- group: auth
  href: https://artifacts.apis.io/cuenca/security/cuenca-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/cuenca-domain-security.yml
- group: agent
  href: https://artifacts.apis.io/cuenca/well-known/cuenca-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/cuenca-well-known.yml
created: '2026-07-17'
description: Cuenca is a Mexican fintech (challenger bank / neobank) founded in 2018 that offers a banking-as-a-service REST API for moving money in Mexico. The API at api.cuenca.com covers SPEI and internal transfers, deposits, CLABE account provisioning, debit card issuing (physical and virtual), card transactions, bill payments to service providers, balances, statements, commissions, and KYC / identity validation (CURP validation, identity verification, KYC checks). It authenticates with an API key plus secret (HTTP basic), optional short-lived JWTs, and login / session tokens, exposes a sandbox at sandbox.cuenca.com, signs transfers with an idempotency key, paginates with a cursor (next_page_uri), and pushes webhooks for transaction, card, deposit and user events. Official client libraries ship for Python (cuenca) and Java (CuencaJava), with open-source tooling for CLABE validation and CEP receipts under the cuenca-mx GitHub organization.
image: https://cuenca.com/favicon.ico
layout: provider
modified: '2026-07-18'
name: Cuenca
nav: Providers
network: true
overview: 'Cuenca is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Fintech, Payments, Banking, and Neobank.


  The Cuenca catalog on APIs.io includes 1 event-driven AsyncAPI specification.


  Cuenca''s developer surface includes documentation, API reference, getting-started guide, support, pricing, authentication, sandbox, and 21 more developer resources.'
random_paper: 23
score:
  band: thin
  composite: 31.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.78
      facet: regulatory
      mean: 20.4
      score: 15.2
      weight: 0.15
    base: 32.52
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 31.74
  coverage:
    artifact_dirs: 21
    catalog_earned: 37.0
    catalog_earned_first_party: 0.0
    catalog_gap: 78.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 25.5
    contract_governance: 4.5
    contract_quality: 39.0
    developer_ergonomics: 32.0
    discoverability: 73.2
    operational_transparency: 26.2
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - mexico
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - latin-america
  previous_composite: 31.7
  provenance:
    conformance: derived
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Banking & Open Finance
    regime_id: banking_open_finance
    score: 15.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/cuenca/cuenca-2026-07-25T210910.png
security:
- kind: authentication
  name: Cuenca Authentication
  slug: cuenca-authentication
  summary_line: http-basic/jwt/session-token · 4 schemes
- kind: domain-security
  name: Cuenca Domain Security
  slug: cuenca-domain-security
  summary_line: TLSv1.3 · DMARC
skill_count: 2
skills:
- name: Register and consume webhook events
  slug: cuenca-receive-webhook-events
  url: https://artifacts.apis.io/cuenca/skills/cuenca-receive-webhook-events.md
- name: Send a SPEI transfer idempotently
  slug: cuenca-send-spei-transfer
  url: https://artifacts.apis.io/cuenca/skills/cuenca-send-spei-transfer.md
slug: cuenca
tags:
- Company
- Fintech
- Payments
- Banking
- Neobank
- SPEI
- Card Issuing
- Money Transfer
- Mexico
- KYC
website: https://cuenca.com
---
