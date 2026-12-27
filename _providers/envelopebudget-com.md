---
access_model:
  confidence: medium
  label: Paid
  onboarding: unknown
  pricing: paid
  public: false
  source:
  - plans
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
    error_semantics: verified
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: partial
    operation_distinctiveness: false
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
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
- acting_count: 8
  human_in_the_loop: 2
  name: EnvelopeBudget Agentic Access
  operation_count: 13
  slug: envelopebudget-com-agentic-access
  summary_line: 13 operations · 8 acting · 2 human-in-the-loop
api_count: 1
apis:
- baseURL: https://api.envelopebudget.com
  baseurl_source: declared
  description: The Accounts API from EnvelopeBudget — 2 operation(s) for accounts.
  name: EnvelopeBudget Accounts API
  slug: envelopebudget-com-accounts-api
- baseURL: https://api.envelopebudget.com
  baseurl_source: declared
  description: The Auth API from EnvelopeBudget — 5 operation(s) for auth.
  name: EnvelopeBudget Auth API
  slug: envelopebudget-com-auth-api
- baseURL: https://api.envelopebudget.com
  baseurl_source: declared
  description: The Envelopes API from EnvelopeBudget — 1 operation(s) for envelopes.
  name: EnvelopeBudget Envelopes API
  slug: envelopebudget-com-envelopes-api
- baseURL: https://api.envelopebudget.com
  baseurl_source: declared
  description: The Transactions API from EnvelopeBudget — 4 operation(s) for transactions.
  name: EnvelopeBudget Transactions API
  slug: envelopebudget-com-transactions-api
artifact_total: 18
common:
- group: other
  href: https://artifacts.apis.io/envelopebudget-com/capabilities/envelopebudget-com-capability-edges.yml
  title: EnvelopeBudget Business Capability Map
  type: CapabilityMap
  url: capabilities/envelopebudget-com-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/envelopebudget-com/agentic-access/envelopebudget-com-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/envelopebudget-com-agentic-access.yml
- group: commercial
  href: https://artifacts.apis.io/envelopebudget-com/plans/envelopebudget-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/envelopebudget-com-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/envelopebudget-com/rules/envelopebudget-com-rules.yml
  title: ''
  type: Spectral
  url: rules/envelopebudget-com-rules.yml
- group: design
  href: https://artifacts.apis.io/envelopebudget-com/json-ld/envelopebudget-com-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/envelopebudget-com-context.jsonld
- group: design
  href: https://artifacts.apis.io/envelopebudget-com/vocabulary/envelopebudget-com-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/envelopebudget-com-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/envelopebudget-com/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/envelopebudget-com/data-model/envelopebudget-com-data-model.yml
  title: ''
  type: DataModel
  url: data-model/envelopebudget-com-data-model.yml
- group: auth
  href: https://artifacts.apis.io/envelopebudget-com/security/envelopebudget-com-vulnerability-disclosure.yml
  title: ''
  type: Security
  url: security/envelopebudget-com-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/envelopebudget-com/authentication/envelopebudget-com-authentication.yml
  title: ''
  type: Authentication
  url: authentication/envelopebudget-com-authentication.yml
- group: design
  href: https://artifacts.apis.io/envelopebudget-com/errors/envelopebudget-com-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/envelopebudget-com-problem-types.yml
- group: design
  href: https://artifacts.apis.io/envelopebudget-com/conformance/envelopebudget-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/envelopebudget-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/envelopebudget-com/llms/envelopebudget-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/envelopebudget-com-llms.txt
- group: auth
  href: https://artifacts.apis.io/envelopebudget-com/well-known/envelopebudget-com-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/envelopebudget-com-security.txt
- group: agent
  href: https://artifacts.apis.io/envelopebudget-com/well-known/envelopebudget-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/envelopebudget-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/envelopebudget-com/hosts/envelopebudget-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/envelopebudget-com-hosts.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://envelopebudget.com/terms/
- group: operate
  title: ''
  type: Roadmap
  url: https://envelopebudget.com/roadmap/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://envelopebudget.com/privacy/
- group: commercial
  title: ''
  type: Pricing
  url: https://envelopebudget.com/pricing/
- group: company
  title: ''
  type: Newsroom
  url: https://envelopebudget.com/media/
- group: start
  title: ''
  type: Login
  url: https://envelopebudget.com/login/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://envelopebudget.com/developer/api-keys
- group: operate
  title: ''
  type: ChangeLog
  url: https://envelopebudget.com/changelog/
- group: company
  title: ''
  type: Blog
  url: https://envelopebudget.com/blog/
- group: start
  title: ''
  type: GettingStarted
  url: https://envelopebudget.com/api/docs#GET/api/auth/onboarding
- group: docs
  title: ''
  type: APIReference
  url: https://envelopebudget.com/api/docs
- group: auth
  href: https://artifacts.apis.io/envelopebudget-com/security/envelopebudget-com-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/envelopebudget-com-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/envelopebudget-com/security/envelopebudget-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/envelopebudget-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://envelopebudget.com/
coverage:
  detail: the company serves an API surface but requires credentials before any description of it can be read
  evidence:
  - status: null
    url: https://api.envelopebudget.com/openapi.json
  - status: 401
    url: https://envelopebudget.com/mcp
  - status: 200
    url: https://envelopebudget.com/
  reason: partner-login
  state: gated
created: '2026-11-06'
description: EnvelopeBudget provides a digital envelope budgeting platform for couples and families to manage shared finances. The app syncs with bank accounts, offers a debt center, and lets users allocate every dollar to specific envelopes. It includes iOS and Android apps, a 34‑day free trial, and pricing starting at $4 per month. The service aims to simplify budgeting, track expenses, and help achieve financial goals through an intuitive interface.
image: https://envelopebudget.com/img/og/assets-social-preview-og-9067abe1.jpeg
json_schemas:
- name: Body_import_ynab_accounts_import_ynab__post
  property_count: 1
  slug: envelopebudget-com-body-import-ynab-accounts-import-ynab-post
- name: Body_login_for_access_token_token_post
  property_count: 2
  slug: envelopebudget-com-body-login-for-access-token-token-post
- name: TransactionImport
  property_count: 9
  slug: envelopebudget-com-transaction-import
- name: TransactionResponse
  property_count: 3
  slug: envelopebudget-com-transaction-response
jsonld:
- class_count: 7
  name: Envelopebudget Com Context
  property_count: 25
  slug: envelopebudget-com-context
layout: provider
modified: '2026-11-06'
name: EnvelopeBudget
nav: Providers
network: true
overview: 'EnvelopeBudget publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 4 APIs, including Accounts API, Auth API, Envelopes API, and 1 more. Tagged areas include Finance, Budgeting, Personal Finance, Couples, and Families.


  The EnvelopeBudget catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  EnvelopeBudget''s developer surface includes authentication, pricing, changelog, engineering blog, getting-started guide, API reference, and 24 more developer resources.'
plans:
- name: EnvelopeBudget Plans Pricing
  plan_count: 3
  slug: envelopebudget-com-plans-pricing
random_paper: 21
rules:
- authorship: generated
  effective_rule_count: 83
  extends:
  - spectral:oas
  name: EnvelopeBudget API Rules
  rule_count: 42
  severity_counts:
    error: 39
    hint: 0
    info: 1
    warn: 2
  slug: envelopebudget-com-rules
scopes:
- name: EnvelopeBudget Scopes
  scope_count: 0
  slug: envelopebudget-com-scopes
  summary_line: OAuth 2.0 · no documented scopes
score:
  band: strong
  composite: 54.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 3.77
      facet: regulatory
      mean: 15.1
      score: 40.2
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 51.4
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 54.45
  coverage:
    artifact_dirs: 26
    catalog_earned: 74.8
    catalog_earned_first_party: 12.0
    catalog_gap: 40.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 61.7
    contract_governance: 35.6
    contract_quality: 55.1
    developer_ergonomics: 43.6
    discoverability: 85.7
    operational_transparency: 28.6
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 54.5
  provenance:
    agentic_access: derived
    conformance: first-party
    contracts:
      callable: 0.0
      derived: 0
      marker_coverage: 0.0
      total: 4
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    jurisdictions:
    - jurisdiction: EU
      standard: gdpr
    - jurisdiction: US
      standard: ccpa
    jurisdictions_satisfied: 2
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 40.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
security:
- kind: authentication
  name: EnvelopeBudget Authentication
  slug: envelopebudget-com-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: EnvelopeBudget Domain Security
  slug: envelopebudget-com-domain-security
  summary_line: TLSv1.3 · DMARC
- kind: vulnerability-disclosure
  name: EnvelopeBudget Vulnerability Disclosure
  slug: envelopebudget-com-vulnerability-disclosure
  summary_line: security.txt · contact published
skill_count: 2
skills:
- name: envelopebudget-com-create-and-list-transactions
  slug: envelopebudget-com-create-and-list-transactions
  url: https://artifacts.apis.io/envelopebudget-com/skills/envelopebudget-com-create-and-list-transactions.md
- name: envelopebudget-com-import-and-list-accounts
  slug: envelopebudget-com-import-and-list-accounts
  url: https://artifacts.apis.io/envelopebudget-com/skills/envelopebudget-com-import-and-list-accounts.md
slug: envelopebudget-com
tags:
- Finance
- Budgeting
- Personal Finance
- Couples
- Families
website: https://envelopebudget.com/
---
