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
    error_semantics: verified
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: mostly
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
  score: 22.7
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 46
  human_in_the_loop: 0
  name: TaxCompass Agentic Access
  operation_count: 84
  slug: taxcompass-it-agentic-access
  summary_line: 84 operations · 46 acting
api_count: 1
apis:
- baseURL: https://api.taxcompass.it
  baseurl_source: declared
  description: The account API from TaxCompass — 8 operation(s) for account.
  name: TaxCompass Account API
  slug: taxcompass-it-account-api
- baseURL: https://api.taxcompass.it
  baseurl_source: declared
  description: The autopilot API from TaxCompass — 34 operation(s) for autopilot.
  name: TaxCompass Autopilot API
  slug: taxcompass-it-autopilot-api
- baseURL: https://api.taxcompass.it
  baseurl_source: declared
  description: The calculate API from TaxCompass — 3 operation(s) for calculate.
  name: TaxCompass Calculate API
  slug: taxcompass-it-calculate-api
- baseURL: https://api.taxcompass.it
  baseurl_source: declared
  description: The chat API from TaxCompass — 2 operation(s) for chat.
  name: TaxCompass Chat API
  slug: taxcompass-it-chat-api
- baseURL: https://api.taxcompass.it
  baseurl_source: declared
  description: The conversations API from TaxCompass — 4 operation(s) for conversations.
  name: TaxCompass Conversations API
  slug: taxcompass-it-conversations-api
- baseURL: https://api.taxcompass.it
  baseurl_source: declared
  description: The directory API from TaxCompass — 1 operation(s) for directory.
  name: TaxCompass Directory API
  slug: taxcompass-it-directory-api
- baseURL: https://api.taxcompass.it
  baseurl_source: declared
  description: The meta API from TaxCompass — 3 operation(s) for meta.
  name: TaxCompass Meta API
  slug: taxcompass-it-meta-api
- baseURL: https://api.taxcompass.it
  baseurl_source: declared
  description: The plan API from TaxCompass — 5 operation(s) for plan.
  name: TaxCompass Plan API
  slug: taxcompass-it-plan-api
- baseURL: https://api.taxcompass.it
  baseurl_source: declared
  description: The posthog-proxy API from TaxCompass — 1 operation(s) for posthog-proxy.
  name: TaxCompass Posthog Proxy API
  slug: taxcompass-it-posthog-proxy-api
- baseURL: https://api.taxcompass.it
  baseurl_source: declared
  description: The setup-with-us API from TaxCompass — 2 operation(s) for setup-with-us.
  name: TaxCompass Setup With Us API
  slug: taxcompass-it-setup-with-us-api
- baseURL: https://api.taxcompass.it
  baseurl_source: declared
  description: The source API from TaxCompass — 1 operation(s) for source.
  name: TaxCompass Source API
  slug: taxcompass-it-source-api
- baseURL: https://api.taxcompass.it
  baseurl_source: declared
  description: The sources API from TaxCompass — 1 operation(s) for sources.
  name: TaxCompass Sources API
  slug: taxcompass-it-sources-api
- baseURL: https://api.taxcompass.it
  baseurl_source: declared
  description: The waitlist API from TaxCompass — 1 operation(s) for waitlist.
  name: TaxCompass Waitlist API
  slug: taxcompass-it-waitlist-api
artifact_total: 26
common:
- group: agent
  href: https://artifacts.apis.io/taxcompass-it/agentic-access/taxcompass-it-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/taxcompass-it-agentic-access.yml
- group: design
  href: https://artifacts.apis.io/taxcompass-it/rules/taxcompass-it-rules.yml
  title: ''
  type: Spectral
  url: rules/taxcompass-it-rules.yml
- group: design
  href: https://artifacts.apis.io/taxcompass-it/json-ld/taxcompass-it-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/taxcompass-it-context.jsonld
- group: design
  href: https://artifacts.apis.io/taxcompass-it/vocabulary/taxcompass-it-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/taxcompass-it-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/taxcompass-it/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/taxcompass-it/data-model/taxcompass-it-data-model.yml
  title: ''
  type: DataModel
  url: data-model/taxcompass-it-data-model.yml
- group: design
  href: https://artifacts.apis.io/taxcompass-it/errors/taxcompass-it-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/taxcompass-it-problem-types.yml
- group: design
  href: https://artifacts.apis.io/taxcompass-it/conformance/taxcompass-it-conformance.yml
  title: ''
  type: Conformance
  url: conformance/taxcompass-it-conformance.yml
- group: agent
  href: https://artifacts.apis.io/taxcompass-it/llms/taxcompass-it-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/taxcompass-it-llms.txt
- group: other
  href: https://artifacts.apis.io/taxcompass-it/hosts/taxcompass-it-hosts.yml
  title: ''
  type: Hosts
  url: hosts/taxcompass-it-hosts.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://taxcompass.it/terms/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://taxcompass.it/privacy/
- group: docs
  title: ''
  type: Documentation
  url: https://taxcompass.it/guides/
- group: start
  title: ''
  type: GettingStarted
  url: https://taxcompass.it/start/
- group: auth
  href: https://artifacts.apis.io/taxcompass-it/authentication/taxcompass-it-authentication.yml
  title: ''
  type: Authentication
  url: authentication/taxcompass-it-authentication.yml
- group: auth
  href: https://artifacts.apis.io/taxcompass-it/security/taxcompass-it-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/taxcompass-it-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://taxcompass.it/
created: '2026-11-25'
description: TaxCompass provides an AI‑powered tax co‑pilot for foreign entrepreneurs opening and running a business in Italy. It offers English‑native, citation‑backed answers on regimes, ATECO codes, INPS, VAT and cross‑border taxation, with free chat‑based guidance and optional vetted commercialista hand‑off.
image: https://taxcompass.it/og-default.png
json_schemas:
- name: DeadlineCalendar
  property_count: 13
  slug: taxcompass-it-deadline-calendar
- name: FiscalProfile
  property_count: 17
  slug: taxcompass-it-fiscal-profile
- name: FiscalProfileUpdate
  property_count: 13
  slug: taxcompass-it-fiscal-profile-update
- name: InvoiceDetail
  property_count: 19
  slug: taxcompass-it-invoice-detail
- name: InvoiceRead
  property_count: 18
  slug: taxcompass-it-invoice-read
- name: PlanRequest
  property_count: 21
  slug: taxcompass-it-plan-request
jsonld:
- class_count: 112
  name: Taxcompass It Context
  property_count: 376
  slug: taxcompass-it-context
layout: provider
modified: '2026-11-25'
name: TaxCompass
nav: Providers
network: true
overview: 'TaxCompass publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 13 APIs, including Account API, Autopilot API, Calculate API, and 10 more. Tagged areas include Company, Tax, Italy, Artificial Intelligence, and Business.


  The TaxCompass catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  TaxCompass'' developer surface includes documentation, getting-started guide, authentication, and 14 more developer resources.'
random_paper: 37
rules:
- authorship: generated
  effective_rule_count: 83
  extends:
  - spectral:oas
  name: TaxCompass API Rules
  rule_count: 42
  severity_counts:
    error: 32
    hint: 0
    info: 3
    warn: 7
  slug: taxcompass-it-rules
score:
  band: thin
  composite: 37.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.66
      facet: regulatory
      mean: 15.1
      score: 19.5
      weight: 0.15
    - against: peer mean
      contribution: 0.4
      facet: upsert
      mean: 7.06
      score: 11.1
      weight: 0.1
    base: 35.92
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 36.98
  coverage:
    artifact_dirs: 20
    catalog_earned: 62.8
    catalog_earned_first_party: 0.0
    catalog_gap: 52.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 17.0
    contract_governance: 22.0
    contract_quality: 62.8
    developer_ergonomics: 34.3
    discoverability: 73.2
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - italy
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - europe
    - italy-southern-europe
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 37.0
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 0.0
      derived: 0
      marker_coverage: 0.0
      total: 13
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 19.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 11.1
security:
- kind: authentication
  name: TaxCompass Authentication
  slug: taxcompass-it-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: TaxCompass Domain Security
  slug: taxcompass-it-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 2
skills:
- name: taxcompass-it-manage-account
  slug: taxcompass-it-manage-account
  url: https://artifacts.apis.io/taxcompass-it/skills/taxcompass-it-manage-account.md
- name: taxcompass-it-plan-create-and-pdf
  slug: taxcompass-it-plan-create-and-pdf
  url: https://artifacts.apis.io/taxcompass-it/skills/taxcompass-it-plan-create-and-pdf.md
slug: taxcompass-it
tags:
- Company
- Tax
- Italy
- Artificial Intelligence
- Business
- Entrepreneurship
website: https://taxcompass.it/
---
