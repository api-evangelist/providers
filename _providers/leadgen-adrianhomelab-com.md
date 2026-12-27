---
access_model:
  confidence: medium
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
  trial: false
  try_now: true
agent_readiness:
  band: agent-ready
  dimensions:
    agent_card: flavored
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
    operation_distinctiveness: distinct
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
    usage_api: true
    well_known_catalog: true
  schema_version: '0.2'
  score: 29.6
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 13
  human_in_the_loop: 0
  name: Leadgen (Romanian company data) Agentic Access
  operation_count: 41
  slug: leadgen-adrianhomelab-com-agentic-access
  summary_line: 41 operations · 13 acting
api_count: 1
apis:
- description: API access to Romanian company data from ONRC registry and ANAF financial records.
  name: Leadgen API
  slug: api
- baseURL: https://leadgen-api.adrianhomelab.com
  baseurl_source: declared
  description: 'Your own allowance and balance. Not a lookup: never counted against the daily allowance.'
  name: Leadgen (Romanian company data) Account API
  slug: leadgen-adrianhomelab-com-account-api
- baseURL: https://leadgen-api.adrianhomelab.com
  baseurl_source: declared
  description: Email digests of your watchlist changes (double opt-in, one-click unsubscribe).
  name: Leadgen (Romanian company data) Alerts API
  slug: leadgen-adrianhomelab-com-alerts-api
- baseURL: https://leadgen-api.adrianhomelab.com
  baseurl_source: declared
  description: 'Paid plans (Pro, Business) on Stripe subscriptions: start a checkout, open the subscription portal. While paid sales are closed, starting a checkout answers 403 checkout_closed; the portal (by key or '
  name: Leadgen (Romanian company data) Billing API
  slug: leadgen-adrianhomelab-com-billing-api
- baseURL: https://leadgen-api.adrianhomelab.com
  baseurl_source: declared
  description: 'Report what is missing or wrong. Not a lookup: never counted.'
  name: Leadgen (Romanian company data) Feedback API
  slug: leadgen-adrianhomelab-com-feedback-api
- baseURL: https://leadgen-api.adrianhomelab.com
  baseurl_source: declared
  description: 'The self-serve door: an email address, no payment.'
  name: Leadgen (Romanian company data) Free key API
  slug: leadgen-adrianhomelab-com-free-key-api
- baseURL: https://leadgen-api.adrianhomelab.com
  baseurl_source: declared
  description: The registry. Free with the daily wall; a key lifts the allowance.
  name: Leadgen (Romanian company data) Lookups API
  slug: leadgen-adrianhomelab-com-lookups-api
- baseURL: https://leadgen-api.adrianhomelab.com
  baseurl_source: declared
  description: 'Your key''s watches (companies by CUI, CAEN codes by county): list with changes, add in bulk, remove. The MCP watch tools'' REST twin; needs a key.'
  name: Leadgen (Romanian company data) Watchlist API
  slug: leadgen-adrianhomelab-com-watchlist-api
artifact_total: 18
common:
- group: other
  href: https://artifacts.apis.io/leadgen-adrianhomelab-com/capabilities/leadgen-adrianhomelab-com-capability-edges.yml
  title: Leadgen (Romanian company data) Business Capability Map
  type: CapabilityMap
  url: capabilities/leadgen-adrianhomelab-com-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/leadgen-adrianhomelab-com/agentic-access/leadgen-adrianhomelab-com-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/leadgen-adrianhomelab-com-agentic-access.yml
- group: commercial
  href: https://artifacts.apis.io/leadgen-adrianhomelab-com/plans/leadgen-adrianhomelab-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/leadgen-adrianhomelab-com-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/leadgen-adrianhomelab-com/rules/leadgen-adrianhomelab-com-rules.yml
  title: ''
  type: Spectral
  url: rules/leadgen-adrianhomelab-com-rules.yml
- group: design
  href: https://artifacts.apis.io/leadgen-adrianhomelab-com/json-ld/leadgen-adrianhomelab-com-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/leadgen-adrianhomelab-com-context.jsonld
- group: design
  href: https://artifacts.apis.io/leadgen-adrianhomelab-com/vocabulary/leadgen-adrianhomelab-com-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/leadgen-adrianhomelab-com-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/leadgen-adrianhomelab-com/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/leadgen-adrianhomelab-com/data-model/leadgen-adrianhomelab-com-data-model.yml
  title: ''
  type: DataModel
  url: data-model/leadgen-adrianhomelab-com-data-model.yml
- group: auth
  href: https://artifacts.apis.io/leadgen-adrianhomelab-com/authentication/leadgen-adrianhomelab-com-authentication.yml
  title: ''
  type: Authentication
  url: authentication/leadgen-adrianhomelab-com-authentication.yml
- group: design
  href: https://artifacts.apis.io/leadgen-adrianhomelab-com/errors/leadgen-adrianhomelab-com-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/leadgen-adrianhomelab-com-problem-types.yml
- group: design
  href: https://artifacts.apis.io/leadgen-adrianhomelab-com/conformance/leadgen-adrianhomelab-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/leadgen-adrianhomelab-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/leadgen-adrianhomelab-com/llms/leadgen-adrianhomelab-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/leadgen-adrianhomelab-com-llms.txt
- group: other
  href: https://artifacts.apis.io/leadgen-adrianhomelab-com/a2a/leadgen-adrianhomelab-com-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/leadgen-adrianhomelab-com-a2a.yml
- group: agent
  href: https://artifacts.apis.io/leadgen-adrianhomelab-com/well-known/leadgen-adrianhomelab-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/leadgen-adrianhomelab-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/leadgen-adrianhomelab-com/hosts/leadgen-adrianhomelab-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/leadgen-adrianhomelab-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/leadgen-adrianhomelab-com/vendors/leadgen-adrianhomelab-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/leadgen-adrianhomelab-com-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://leadgen.adrianhomelab.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://leadgen.adrianhomelab.com/privacy
- group: operate
  title: ''
  type: ChangeLog
  url: https://leadgen.adrianhomelab.com/changelog
- group: docs
  title: ''
  type: APIReference
  url: https://leadgen-api.adrianhomelab.com/docs
- group: auth
  href: https://artifacts.apis.io/leadgen-adrianhomelab-com/security/leadgen-adrianhomelab-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/leadgen-adrianhomelab-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://leadgen.adrianhomelab.com
- group: docs
  title: ''
  type: Documentation
  url: https://leadgen.adrianhomelab.com/docs
created: '2026-11-14'
description: Leadgen provides API access to Romanian company data sourced from the official ONRC registry and ANAF financial records. Users can verify firm activity, view financial statements, and receive alerts on status changes. The service offers free limited queries and paid plans for bulk CSV exports and advanced monitoring.
image: https://leadgen.adrianhomelab.com/og/og-app-ro.png?v=71fb8703ef
jsonld:
- class_count: 15
  name: Leadgen Adrianhomelab Com Context
  property_count: 38
  slug: leadgen-adrianhomelab-com-context
layout: provider
modified: '2026-11-14'
name: Leadgen (Romanian company data)
nav: Providers
network: true
overview: 'Leadgen (Romanian company data) publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 8 APIs, including Account API, Alerts API, Billing API, and 5 more. Tagged areas include Company, Data, Romania, Business, and ONRC.


  The Leadgen (Romanian company data) catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Leadgen (Romanian company data)''s developer surface includes authentication, changelog, API reference, documentation, and 19 more developer resources.'
plans:
- name: Leadgen (Romanian company data) Plans Pricing
  plan_count: 3
  slug: leadgen-adrianhomelab-com-plans-pricing
random_paper: 0
rules:
- authorship: generated
  effective_rule_count: 98
  extends:
  - spectral:oas
  name: Leadgen (Romanian company data) API Rules
  rule_count: 57
  severity_counts:
    error: 47
    hint: 0
    info: 5
    warn: 5
  slug: leadgen-adrianhomelab-com-rules
score:
  band: developing
  composite: 44.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.87
      facet: regulatory
      mean: 15.1
      score: 20.9
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 43.99
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 44.15
  coverage:
    artifact_dirs: 24
    catalog_earned: 65.8
    catalog_earned_first_party: 12.0
    catalog_gap: 49.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 42.6
    contract_governance: 35.6
    contract_quality: 64.3
    developer_ergonomics: 29.7
    discoverability: 73.2
    operational_transparency: 14.3
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - romania
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - cee
    - europe
  previous_composite: 44.2
  provenance:
    agentic_access: derived
    conformance: first-party
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 7
    mcp: derived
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
    score: 20.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/leadgen-adrianhomelab-com/leadgen-adrianhomelab-com-2026-12-08T224124.png
security:
- kind: authentication
  name: Leadgen (Romanian company data) Authentication
  slug: leadgen-adrianhomelab-com-authentication
  summary_line: 2 schemes
- kind: domain-security
  name: Leadgen (Romanian company data) Domain Security
  slug: leadgen-adrianhomelab-com-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 4
skills:
- name: leadgen-adrianhomelab-com-billing-setup
  slug: leadgen-adrianhomelab-com-billing-setup
  url: https://artifacts.apis.io/leadgen-adrianhomelab-com/skills/leadgen-adrianhomelab-com-billing-setup.md
- name: leadgen-adrianhomelab-com-lookup-business-info
  slug: leadgen-adrianhomelab-com-lookup-business-info
  url: https://artifacts.apis.io/leadgen-adrianhomelab-com/skills/leadgen-adrianhomelab-com-lookup-business-info.md
- name: leadgen-adrianhomelab-com-manage-email-alerts
  slug: leadgen-adrianhomelab-com-manage-email-alerts
  url: https://artifacts.apis.io/leadgen-adrianhomelab-com/skills/leadgen-adrianhomelab-com-manage-email-alerts.md
- name: leadgen-adrianhomelab-com-watches-add-and-list
  slug: leadgen-adrianhomelab-com-watches-add-and-list
  url: https://artifacts.apis.io/leadgen-adrianhomelab-com/skills/leadgen-adrianhomelab-com-watches-add-and-list.md
slug: leadgen-adrianhomelab-com
tags:
- Company
- Data
- Romania
- Business
- ONRC
website: https://leadgen.adrianhomelab.com
---
