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
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: bearer
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: derived
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: false
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: false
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
  score: 21.7
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 1
  human_in_the_loop: 0
  name: Datanomik Agentic Access
  operation_count: 21
  slug: datanomik-agentic-access
  summary_line: 21 operations · 1 acting
api_count: 2
apis:
- baseURL: https://api.datanomik.com
  baseurl_source: declared
  description: The Accounts API from Datanomik — 5 operation(s) for accounts.
  name: Datanomik Accounts API
  slug: datanomik-accounts-api
- baseURL: https://api.datanomik.com
  baseurl_source: declared
  description: The Applications API from Datanomik — 1 operation(s) for applications.
  name: Datanomik Applications API
  slug: datanomik-applications-api
- baseURL: https://api.datanomik.com
  baseurl_source: declared
  description: The Balances API from Datanomik — 1 operation(s) for balances.
  name: Datanomik Balances API
  slug: datanomik-balances-api
- baseURL: https://api.datanomik.com
  baseurl_source: declared
  description: The General Owners API from Datanomik — 2 operation(s) for general owners.
  name: Datanomik General Owners API
  slug: datanomik-general-owners-api
- baseURL: https://api.datanomik.com
  baseurl_source: declared
  description: The Investments API from Datanomik — 4 operation(s) for investments.
  name: Datanomik Investments API
  slug: datanomik-investments-api
- baseURL: https://api.datanomik.com
  baseurl_source: declared
  description: The Links API from Datanomik — 1 operation(s) for links.
  name: Datanomik Links API
  slug: datanomik-links-api
- baseURL: https://api.datanomik.com
  baseurl_source: declared
  description: The Payment Slips API from Datanomik — 1 operation(s) for payment slips.
  name: Datanomik Payment Slips API
  slug: datanomik-payment-slips-api
- baseURL: https://api.datanomik.com
  baseurl_source: declared
  description: The Payments API from Datanomik — 2 operation(s) for payments.
  name: Datanomik Payments API
  slug: datanomik-payments-api
- baseURL: https://api.datanomik.com
  baseurl_source: declared
  description: The Pix Transactions API from Datanomik — 2 operation(s) for pix transactions.
  name: Datanomik Pix Transactions API
  slug: datanomik-pix-transactions-api
- baseURL: https://api.datanomik.com
  baseurl_source: declared
  description: The Transactions API from Datanomik — 2 operation(s) for transactions.
  name: Datanomik Transactions API
  slug: datanomik-transactions-api
artifact_total: 27
collections:
- collection_type: open
  name: openbanking-api Accounts API
  slug: open-datanomik-accounts-api
- collection_type: open
  name: openbanking-api Accounts Applications API
  slug: open-datanomik-applications-api
- collection_type: open
  name: openbanking-api Accounts Balances API
  slug: open-datanomik-balances-api
- collection_type: open
  name: openbanking-api Accounts General Owners API
  slug: open-datanomik-general-owners-api
- collection_type: open
  name: openbanking-api Accounts Investments API
  slug: open-datanomik-investments-api
- collection_type: open
  name: openbanking-api Accounts Links API
  slug: open-datanomik-links-api
- collection_type: open
  name: openbanking-api Accounts Payment Slips API
  slug: open-datanomik-payment-slips-api
- collection_type: open
  name: openbanking-api Accounts Payments API
  slug: open-datanomik-payments-api
- collection_type: open
  name: openbanking-api Accounts Pix Transactions API
  slug: open-datanomik-pix-transactions-api
- collection_type: open
  name: openbanking-api Accounts Transactions API
  slug: open-datanomik-transactions-api
common:
- group: other
  href: https://artifacts.apis.io/datanomik/capabilities/datanomik-capability-edges.yml
  title: Datanomik Business Capability Map
  type: CapabilityMap
  url: capabilities/datanomik-capability-edges.yml
- group: other
  href: https://artifacts.apis.io/datanomik/overlays/datanomik-openbanking-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/datanomik-openbanking-overlay.yaml
- group: auth
  href: https://artifacts.apis.io/datanomik/security/datanomik-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/datanomik-domain-security.yml
- group: agent
  href: https://artifacts.apis.io/datanomik/agentic-access/datanomik-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/datanomik-agentic-access.yml
- group: start
  title: ''
  type: DeveloperPortal
  url: https://docs.datanomik.com/docs/getting-started
- group: docs
  title: ''
  type: Documentation
  url: https://docs.datanomik.com/docs/getting-started
- group: docs
  title: ''
  type: APIReference
  url: https://docs.datanomik.com/reference
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.datanomik.com/docs/quick-start
- group: start
  title: ''
  type: Quickstart
  url: https://docs.datanomik.com/docs/quick-start
- group: start
  title: ''
  type: SignUp
  url: https://dashboard.datanomik.com/#/sign-up
- group: start
  title: ''
  type: Login
  url: https://dashboard.datanomik.com/
- group: operate
  title: ''
  type: Support
  url: mailto:support@datanomik.com
- group: company
  title: ''
  type: Blog
  url: https://datanomik.com/entre-tesoureiros
- group: operate
  title: ''
  type: StatusPage
  url: https://status.datanomik.com
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/datanomik
- group: commercial
  title: ''
  type: TermsOfService
  url: https://datanomik.com/termos-e-condicoes
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://datanomik.com/politica-de-privacidade
- group: build
  title: ''
  type: Postman
  url: https://www.postman.com/datanomik-team/workspace/datanomik-api/overview/
- group: company
  title: ''
  type: Website
  url: https://datanomik.com
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/datanomik/
- group: agent
  href: https://artifacts.apis.io/datanomik/llms/datanomik-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/datanomik-llms.txt
- group: auth
  href: https://artifacts.apis.io/datanomik/authentication/datanomik-authentication.yml
  title: ''
  type: Authentication
  url: authentication/datanomik-authentication.yml
- group: design
  href: https://artifacts.apis.io/datanomik/conventions/datanomik-conventions.yml
  title: ''
  type: Conventions
  url: conventions/datanomik-conventions.yml
- group: design
  href: https://artifacts.apis.io/datanomik/errors/datanomik-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/datanomik-problem-types.yml
- group: design
  href: https://artifacts.apis.io/datanomik/lifecycle/datanomik-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/datanomik-lifecycle.yml
- group: start
  href: https://artifacts.apis.io/datanomik/sandbox/datanomik-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/datanomik-sandbox.yml
- group: design
  href: https://artifacts.apis.io/datanomik/components/datanomik-components.yml
  title: ''
  type: Components
  url: components/datanomik-components.yml
- group: design
  href: https://artifacts.apis.io/datanomik/data-model/datanomik-data-model.yml
  title: ''
  type: DataModel
  url: data-model/datanomik-data-model.yml
- group: design
  href: https://artifacts.apis.io/datanomik/conformance/datanomik-conformance.yml
  title: ''
  type: Conformance
  url: conformance/datanomik-conformance.yml
- group: auth
  title: ''
  type: Compliance
  url: https://datanomik.com/seguranca
- group: agent
  href: https://artifacts.apis.io/datanomik/mcp/datanomik-mcp.yml
  title: ''
  type: X-MCPServerCandidate
  url: mcp/datanomik-mcp.yml
- group: agent
  href: https://artifacts.apis.io/datanomik/well-known/datanomik-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/datanomik-well-known.yml
- group: agent
  href: https://artifacts.apis.io/datanomik/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: commercial
  href: https://artifacts.apis.io/datanomik/terms/datanomik-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/datanomik-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/datanomik/privacy/datanomik-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/datanomik-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/datanomik/compliance/datanomik-compliance.yml
  title: ''
  type: Attestations
  url: compliance/datanomik-compliance.yml
- group: other
  href: https://artifacts.apis.io/datanomik/eligibility/datanomik-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/datanomik-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/datanomik/ai-preferences/datanomik-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/datanomik-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/datanomik/data-license/datanomik-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/datanomik-data-license.yml
created: '2026-07-17'
description: Datanomik is a Brazilian open finance and treasury-management platform that gives mid-to-large enterprises real-time, consolidated visibility across their bank accounts, balances, investments and payments through a single API. Authorized by Banco Central do Brasil as a Payment Transaction Initiator (ITP) and a participant in Brazil's Open Finance ecosystem, Datanomik connects to 30+ Brazilian financial institutions (Banco do Brasil, Itau, Bradesco, Caixa, BTG, Nubank, Safra, Mercado Pago and others) to deliver bank connectivity, cash and liquidity management, investment-portfolio tracking, cash-flow forecasting, cash pooling and transfers, automated bank statements and financial reporting. The company exposes two REST APIs - an OpenBanking data API and a Treasury/Remuneration API - secured with HTTP Basic API keys, documented on a ReadMe developer portal with a public Postman workspace and a dedicated sandbox. Backed by a16z, its clients include iFood, Magalu, Flamengo and Unimed.
image: https://datanomik.com/favicon.ico
layout: provider
modified: '2026-07-18'
name: Datanomik
nav: Providers
network: true
overview: 'Datanomik publishes 2 API contracts, indexed on the [APIs.io](https://apis.io/) network as 10 APIs, including Accounts API, Applications API, Balances API, and 7 more. Tagged areas include Company, Open Finance, Open Banking, Treasury Management, and Cash Management.


  The Datanomik catalog on APIs.io includes 1 Spectral governance ruleset.


  Datanomik''s developer surface includes documentation, API reference, getting-started guide, quickstart, signup flow, support, engineering blog, and 32 more developer resources.'
random_paper: 32
rules:
- authorship: generated
  effective_rule_count: 79
  extends:
  - spectral:oas
  name: Datanomik API Rules
  rule_count: 38
  severity_counts:
    error: 31
    hint: 0
    info: 1
    warn: 6
  slug: datanomik-rules
score:
  band: developing
  composite: 48.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.06
      facet: regulatory
      mean: 20.4
      score: 20.8
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 48.93
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 48.29
  coverage:
    artifact_dirs: 35
    catalog_earned: 41.5
    catalog_earned_first_party: 0.0
    catalog_gap: 73.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 42.6
    contract_governance: 31.8
    contract_quality: 53.7
    developer_ergonomics: 66.9
    discoverability: 73.2
    operational_transparency: 19.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - brazil
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - latin-america
  previous_composite: 48.3
  provenance:
    agentic_access: derived
    conformance: first-party
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 10
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    jurisdictions:
    - jurisdiction: BR
      standard: lgpd
    jurisdictions_satisfied: 1
    matched_via: tags
    regime: Banking & Open Finance
    regime_id: banking_open_finance
    score: 20.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/datanomik/datanomik-2026-07-25T211349.png
security:
- kind: authentication
  name: Datanomik Authentication
  slug: datanomik-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: Datanomik Domain Security
  slug: datanomik-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 3
skills:
- name: Consolidate bank accounts and balances
  slug: datanomik-consolidate-accounts
  url: https://artifacts.apis.io/datanomik/skills/datanomik-consolidate-accounts.md
- name: Reconcile payments and PIX transactions
  slug: datanomik-reconcile-payments
  url: https://artifacts.apis.io/datanomik/skills/datanomik-reconcile-payments.md
- name: Track investment holdings and movements
  slug: datanomik-track-investments
  url: https://artifacts.apis.io/datanomik/skills/datanomik-track-investments.md
slug: datanomik
tags:
- Company
- Open Finance
- Open Banking
- Treasury Management
- Cash Management
- Payments
- Pix
- Financial Data
- Bank Connectivity
- Brazil
- Latin America
- Fintech
website: https://datanomik.com
---
