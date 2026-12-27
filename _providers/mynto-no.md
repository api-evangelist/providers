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
  band: agent-ready
  band_gated_from: agent-native
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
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
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: partial
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 40.3
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 5
  human_in_the_loop: 0
  name: Mynto Agentic Access
  operation_count: 13
  slug: mynto-no-agentic-access
  summary_line: 13 operations · 5 acting
api_count: 1
apis:
- baseURL: https://production-mynto-ukmi.encr.app
  baseurl_source: declared
  description: The Bank API from Mynto — 1 operation(s) for bank.
  name: Mynto Bank API
  slug: mynto-no-bank-api
- baseURL: https://production-mynto-ukmi.encr.app
  baseurl_source: declared
  description: The Invoicing API from Mynto — 3 operation(s) for invoicing.
  name: Mynto Invoicing API
  slug: mynto-no-invoicing-api
- baseURL: https://production-mynto-ukmi.encr.app
  baseurl_source: declared
  description: The Ledger API from Mynto — 3 operation(s) for ledger.
  name: Mynto Ledger API
  slug: mynto-no-ledger-api
- baseURL: https://production-mynto-ukmi.encr.app
  baseurl_source: declared
  description: The Webhooks API from Mynto — 3 operation(s) for webhooks.
  name: Mynto Webhooks API
  slug: mynto-no-webhooks-api
artifact_total: 16
common:
- group: other
  href: https://artifacts.apis.io/mynto-no/capabilities/mynto-no-capability-edges.yml
  title: Mynto Business Capability Map
  type: CapabilityMap
  url: capabilities/mynto-no-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/mynto-no/agentic-access/mynto-no-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/mynto-no-agentic-access.yml
- group: design
  href: https://artifacts.apis.io/mynto-no/rules/mynto-no-rules.yml
  title: ''
  type: Spectral
  url: rules/mynto-no-rules.yml
- group: design
  href: https://artifacts.apis.io/mynto-no/json-ld/mynto-no-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/mynto-no-context.jsonld
- group: design
  href: https://artifacts.apis.io/mynto-no/vocabulary/mynto-no-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/mynto-no-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/mynto-no/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/mynto-no/data-model/mynto-no-data-model.yml
  title: ''
  type: DataModel
  url: data-model/mynto-no-data-model.yml
- group: design
  href: https://artifacts.apis.io/mynto-no/errors/mynto-no-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/mynto-no-problem-types.yml
- group: design
  href: https://artifacts.apis.io/mynto-no/conformance/mynto-no-conformance.yml
  title: ''
  type: Conformance
  url: conformance/mynto-no-conformance.yml
- group: auth
  href: https://artifacts.apis.io/mynto-no/well-known/mynto-no-production-mynto-ukmi-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/mynto-no-production-mynto-ukmi-security.txt
- group: auth
  href: https://artifacts.apis.io/mynto-no/well-known/mynto-no-api-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/mynto-no-api-security.txt
- group: agent
  href: https://artifacts.apis.io/mynto-no/well-known/mynto-no-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/mynto-no-well-known.yml
- group: other
  href: https://artifacts.apis.io/mynto-no/hosts/mynto-no-hosts.yml
  title: ''
  type: Hosts
  url: hosts/mynto-no-hosts.yml
- group: other
  href: https://artifacts.apis.io/mynto-no/vendors/mynto-no-vendors.yml
  title: ''
  type: Vendors
  url: vendors/mynto-no-vendors.yml
- group: auth
  title: ''
  type: Security
  url: https://www.mynto.no/en/security
- group: start
  title: ''
  type: Login
  url: https://www.mynto.no/login
- group: operate
  title: ''
  type: ChangeLog
  url: https://www.mynto.no/changelog
- group: auth
  href: https://artifacts.apis.io/mynto-no/authentication/mynto-no-authentication.yml
  title: ''
  type: Authentication
  url: authentication/mynto-no-authentication.yml
- group: auth
  href: https://artifacts.apis.io/mynto-no/security/mynto-no-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/mynto-no-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/mynto-no/security/mynto-no-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/mynto-no-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.mynto.no/en/
- group: docs
  title: ''
  type: Documentation
  url: https://www.mynto.no/en/docs
- group: start
  title: ''
  type: DeveloperPortal
  url: https://www.mynto.no/en/developers
- group: commercial
  title: ''
  type: Pricing
  url: https://www.mynto.no/en/pricing
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.mynto.no/en/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.mynto.no/en/privacy
- group: operate
  title: ''
  type: StatusPage
  url: https://status.mynto.no
coverage:
  detail: the company serves an API surface but requires credentials before any description of it can be read
  evidence:
  - status: null
    url: https://mynto.no/openapi.json
  - status: null
    url: https://app.mynto.no/openapi.json
  - status: null
    url: https://sandbox.mynto.no/openapi.json
  - status: 401
    url: https://api.mynto.no/mcp
  - status: 200
    url: https://mynto.no/
  reason: partner-login
  state: gated
created: '2026-11-18'
description: Mynto provides automated accounting software that connects to banks, books transactions, sends invoices, and manages VAT and deadlines. The platform offers integrations, pricing plans, a developer portal, and a partner program, aiming to let businesses run their bookkeeping without manual effort. It supports PSD2 bank connections, double‑entry bookkeeping, and compliance with Norwegian tax regulations, offering a free trial and detailed documentation for developers.
image: https://www.mynto.no/og.png
json_schemas:
- name: 'BankTransaction is a transaction as fetched from the company''s bank.

    '
  property_count: 6
  slug: mynto-no-publicapi-bank-transaction
- name: publicapi.CreateInvoiceLine
  property_count: 5
  slug: mynto-no-publicapi-create-invoice-line
- name: publicapi.Invoice
  property_count: 12
  slug: mynto-no-publicapi-invoice
- name: 'JournalEntry is a bilag: a posted (or draft) accounting entry.

    '
  property_count: 8
  slug: mynto-no-publicapi-journal-entry
- name: 'Delivery is one attempt to deliver one event, as shown in the log.

    '
  property_count: 8
  slug: mynto-no-webhooks-delivery
- name: webhooks.Subscription
  property_count: 6
  slug: mynto-no-webhooks-subscription
jsonld:
- class_count: 11
  name: Mynto No Context
  property_count: 50
  slug: mynto-no-context
layout: provider
modified: '2026-11-18'
name: Mynto
nav: Providers
network: true
overview: 'Mynto publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 4 APIs, including Bank API, Invoicing API, Ledger API, and 1 more. Tagged areas include Company, Accounting, Automation, Finance, and Software-as-a-Service.


  The Mynto catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Mynto''s developer surface includes changelog, authentication, documentation, pricing, and 23 more developer resources.'
random_paper: 33
rules:
- authorship: generated
  effective_rule_count: 92
  extends:
  - spectral:oas
  name: Mynto API Rules
  rule_count: 51
  severity_counts:
    error: 49
    hint: 0
    info: 1
    warn: 1
  slug: mynto-no-rules
score:
  band: developing
  composite: 46.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.54
      facet: regulatory
      mean: 15.1
      score: 25.4
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 45.37
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 46.2
  coverage:
    artifact_dirs: 21
    catalog_earned: 62.8
    catalog_earned_first_party: 0.0
    catalog_gap: 52.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 36.2
    contract_governance: 22.0
    contract_quality: 69.5
    developer_ergonomics: 32.0
    discoverability: 76.8
    operational_transparency: 31.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - norway
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - europe
    - nordics
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 46.2
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 4
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 25.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
security:
- kind: authentication
  name: Mynto Authentication
  slug: mynto-no-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: Mynto Domain Security
  slug: mynto-no-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 1
skills:
- name: getting-started
  slug: mynto-no-getting-started
  url: https://artifacts.apis.io/mynto-no/skills/mynto-no-getting-started.md
slug: mynto-no
tags:
- Company
- Accounting
- Automation
- Finance
- Software-as-a-Service
- Norway
website: https://www.mynto.no/en/
---
