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
    agent_card: false
    agent_skills: false
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: bearer
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: na
    dynamic_client_registration: false
    error_semantics: verified
    event_surface_described: false
    idempotency: na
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
    protected_resource_metadata: false
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: na
    spec_presence: true
    unattended_agent_grants: na
    usage_api: true
    well_known_catalog: false
  schema_version: '0.2'
  score: 35.0
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 0
  human_in_the_loop: 0
  name: Wryborg Agentic Access
  operation_count: 15
  slug: wryborg-com-agentic-access
  summary_line: 15 operations
api_count: 2
apis:
- baseURL: https://api.wryborg.com/v1
  baseurl_source: declared
  description: Incremental change feed. Requires the Ultra or Mega plan.
  name: Wryborg Changes API
  slug: wryborg-com-changes-api
- baseURL: https://api.wryborg.com/sanctions/v1
  baseurl_source: declared
  description: The entries API from Wryborg, for entries.
  name: Wryborg Entries API
  slug: wryborg-com-entries-api
- baseURL: https://api.wryborg.com/v1
  baseurl_source: declared
  description: Liveness. GET /health does not require a key.
  name: Wryborg Meta API
  slug: wryborg-com-meta-api
- baseURL: https://api.wryborg.com/v1
  baseurl_source: declared
  description: Search and fetch normalized FDA and USDA FSIS recalls.
  name: Wryborg Recalls API
  slug: wryborg-com-recalls-api
- baseURL: https://api.wryborg.com/v1
  baseurl_source: declared
  description: Allergen codes and corpus statistics.
  name: Wryborg Reference API
  slug: wryborg-com-reference-api
- baseURL: https://api.wryborg.com/sanctions/v1
  baseurl_source: declared
  description: The screening API from Wryborg, for screening.
  name: Wryborg Screening API
  slug: wryborg-com-screening-api
artifact_total: 24
common:
- group: agent
  href: https://artifacts.apis.io/wryborg-com/agentic-access/wryborg-com-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/wryborg-com-agentic-access.yml
- group: commercial
  href: https://artifacts.apis.io/wryborg-com/plans/wryborg-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/wryborg-com-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/wryborg-com/rules/wryborg-com-rules.yml
  title: ''
  type: Spectral
  url: rules/wryborg-com-rules.yml
- group: design
  href: https://artifacts.apis.io/wryborg-com/json-ld/wryborg-com-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/wryborg-com-context.jsonld
- group: design
  href: https://artifacts.apis.io/wryborg-com/vocabulary/wryborg-com-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/wryborg-com-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/wryborg-com/data-model/wryborg-com-data-model.yml
  title: ''
  type: DataModel
  url: data-model/wryborg-com-data-model.yml
- group: auth
  href: https://artifacts.apis.io/wryborg-com/security/wryborg-com-vulnerability-disclosure.yml
  title: ''
  type: Security
  url: security/wryborg-com-vulnerability-disclosure.yml
- group: design
  href: https://artifacts.apis.io/wryborg-com/errors/wryborg-com-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/wryborg-com-problem-types.yml
- group: design
  href: https://artifacts.apis.io/wryborg-com/conformance/wryborg-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/wryborg-com-conformance.yml
- group: auth
  href: https://artifacts.apis.io/wryborg-com/well-known/wryborg-com-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/wryborg-com-security.txt
- group: auth
  href: https://artifacts.apis.io/wryborg-com/well-known/wryborg-com-api-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/wryborg-com-api-security.txt
- group: agent
  href: https://artifacts.apis.io/wryborg-com/well-known/wryborg-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/wryborg-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/wryborg-com/hosts/wryborg-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/wryborg-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/wryborg-com/vendors/wryborg-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/wryborg-com-vendors.yml
- group: start
  title: ''
  type: SignUp
  url: https://wryborg.com/account/signup
- group: auth
  href: https://artifacts.apis.io/wryborg-com/authentication/wryborg-com-authentication.yml
  title: ''
  type: Authentication
  url: authentication/wryborg-com-authentication.yml
- group: auth
  href: https://artifacts.apis.io/wryborg-com/security/wryborg-com-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/wryborg-com-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/wryborg-com/security/wryborg-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/wryborg-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://wryborg.com
- group: docs
  title: ''
  type: Documentation
  url: https://wryborg.com/apis.html
- group: start
  title: ''
  type: DeveloperPortal
  url: https://wryborg.com/app/
- group: commercial
  title: ''
  type: Pricing
  url: https://wryborg.com/pricing/
- group: company
  title: ''
  type: Blog
  url: https://wryborg.com/blog/
- group: operate
  title: ''
  type: Support
  url: https://wryborg.com/support.html
- group: commercial
  title: ''
  type: TermsOfService
  url: https://wryborg.com/terms.html
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://wryborg.com/privacy.html
- group: operate
  title: ''
  type: StatusPage
  url: https://status.wryborg.com
created: '2026-12-06'
description: Wryborg provides screening APIs that allow developers to check individuals, companies, and products against sanctions lists, food recall data, and other compliance datasets. The platform offers five distinct APIs, each with its own subscription key, covering sanctions watch, food recall monitoring, drug-device recall, consumer product recall, and vehicle recall. Users can create accounts to access sample data, view pricing, and integrate the APIs into their applications for compliance and risk management purposes.
image: https://wryborg.com/assets/wryborg-logo-horizontal-transparent.png
json_schemas:
- name: ChangeFeed
  property_count: 5
  slug: wryborg-com-change-feed
- name: ChangePage
  property_count: 5
  slug: wryborg-com-change-page
- name: EntryPage
  property_count: 7
  slug: wryborg-com-entry-page
- name: Health
  property_count: 7
  slug: wryborg-com-health
- name: Page
  property_count: 8
  slug: wryborg-com-page
- name: Recall
  property_count: 29
  slug: wryborg-com-recall
- name: SanctionEntry
  property_count: 5
  slug: wryborg-com-sanction-entry
- name: ScreenResponse
  property_count: 12
  slug: wryborg-com-screen-response
- name: SourceCatalog
  property_count: 5
  slug: wryborg-com-source-catalog
- name: Stats
  property_count: 9
  slug: wryborg-com-stats
- name: Usage
  property_count: 5
  slug: wryborg-com-usage
jsonld:
- class_count: 22
  name: Wryborg Com Context
  property_count: 103
  slug: wryborg-com-context
layout: provider
modified: '2026-12-06'
name: Wryborg
nav: Providers
network: true
overview: 'Wryborg publishes 2 API contracts, indexed on the [APIs.io](https://apis.io/) network as 6 APIs, including Changes API, Entries API, Meta API, and 3 more. Tagged areas include Company, Compliance, Screening, and Data.


  The Wryborg catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Wryborg''s developer surface includes signup flow, authentication, documentation, pricing, engineering blog, support, and 21 more developer resources.'
plans:
- name: Wryborg Plans Pricing
  plan_count: 4
  slug: wryborg-com-plans-pricing
random_paper: 24
rules:
- authorship: generated
  effective_rule_count: 101
  extends:
  - spectral:oas
  name: Wryborg API Rules
  rule_count: 60
  severity_counts:
    error: 51
    hint: 0
    info: 4
    warn: 5
  slug: wryborg-com-rules
score:
  band: developing
  composite: 53.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.37
      facet: regulatory
      mean: 15.1
      score: 30.9
      weight: 0.15
    base: 50.7
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 53.07
  coverage:
    artifact_dirs: 20
    catalog_earned: 69.8
    catalog_earned_first_party: 12.0
    catalog_gap: 45.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 61.7
    contract_governance: 22.0
    contract_quality: 73.6
    developer_ergonomics: 37.2
    discoverability: 67.9
    operational_transparency: 23.8
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 53.1
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 6
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 30.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: this provider''s published contracts declare no write operations, and a read-only API cannot create-or-update. Excluded from the denominator, not zeroed.'
    reason: read_only
security:
- kind: authentication
  name: Wryborg Authentication
  slug: wryborg-com-authentication
  summary_line: apiKey · 2 schemes
- kind: domain-security
  name: Wryborg Domain Security
  slug: wryborg-com-domain-security
  summary_line: TLSv1.3 · HSTS
- kind: vulnerability-disclosure
  name: Wryborg Vulnerability Disclosure
  slug: wryborg-com-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: wryborg-com
tags:
- Company
- Compliance
- Screening
- Data
website: https://wryborg.com
---
