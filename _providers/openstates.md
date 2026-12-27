---
access_model:
  confidence: low
  label: Freemium
  onboarding: unknown
  pricing: freemium
  public: false
  source:
  - plans
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-ready
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: false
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
    operation_distinctiveness: false
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: partial
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: derived
    ratelimit_headers_declared: na
    reversibility_documented: na
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 31.0
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 0
  human_in_the_loop: 0
  name: Open States Agentic Access
  operation_count: 12
  slug: openstates-agentic-access
  summary_line: 12 operations
api_count: 2
apis:
- description: Legacy GraphQL API providing access to Open States legislative data. This API has been deprecated in favour of API v3. Existing integrations should migrate to the REST v3 API.
  name: Open States GraphQL API (v2 - Deprecated)
  slug: openstates-graphql-api
- baseURL: https://v3.openstates.org/
  baseurl_source: declared
  description: The bills API from Open States — 3 operation(s) for bills.
  name: Open States Bills API
  slug: openstates-bills-api
- baseURL: https://v3.openstates.org/
  baseurl_source: declared
  description: The committees API from Open States — 2 operation(s) for committees.
  name: Open States Committees API
  slug: openstates-committees-api
- baseURL: https://v3.openstates.org/
  baseurl_source: declared
  description: The events API from Open States — 2 operation(s) for events.
  name: Open States Events API
  slug: openstates-events-api
- baseURL: https://v3.openstates.org/
  baseurl_source: declared
  description: The jurisdictions API from Open States — 2 operation(s) for jurisdictions.
  name: Open States Jurisdictions API
  slug: openstates-jurisdictions-api
- baseURL: https://v3.openstates.org/
  baseurl_source: declared
  description: The Metrics API from Open States — 1 operation(s) for metrics.
  name: Open States Metrics API
  slug: openstates-metrics-api
- baseURL: https://v3.openstates.org/
  baseurl_source: declared
  description: The people API from Open States — 2 operation(s) for people.
  name: Open States People API
  slug: openstates-people-api
artifact_total: 37
collections:
- collection_type: open
  name: Open States API v3 bills API
  slug: open-openstates-bills-api
- collection_type: open
  name: Open States API v3 bills committees API
  slug: open-openstates-committees-api
- collection_type: open
  name: Open States API v3 bills events API
  slug: open-openstates-events-api
- collection_type: open
  name: Open States API v3 bills jurisdictions API
  slug: open-openstates-jurisdictions-api
- collection_type: open
  name: Open States API v3 bills Metrics API
  slug: open-openstates-metrics-api
- collection_type: open
  name: Open States API v3 bills people API
  slug: open-openstates-people-api
common:
- group: agent
  href: https://artifacts.apis.io/openstates/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: operate
  href: https://artifacts.apis.io/openstates/changelog/openstates-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/openstates-changelog.yml
- group: design
  href: https://artifacts.apis.io/openstates/rules/openstates-rules.yml
  title: ''
  type: Spectral
  url: rules/openstates-rules.yml
- group: design
  href: https://artifacts.apis.io/openstates/rules/openstates-jsonschema-spectral-rules.yml
  title: ''
  type: Spectral
  url: rules/openstates-jsonschema-spectral-rules.yml
- group: design
  href: https://artifacts.apis.io/openstates/json-ld/openstates-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/openstates-context.jsonld
- group: design
  href: https://artifacts.apis.io/openstates/vocabulary/openstates-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/openstates-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/openstates/data-model/openstates-data-model.yml
  title: ''
  type: DataModel
  url: data-model/openstates-data-model.yml
- group: design
  href: https://artifacts.apis.io/openstates/errors/openstates-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/openstates-problem-types.yml
- group: design
  href: https://artifacts.apis.io/openstates/conformance/openstates-conformance.yml
  title: ''
  type: Conformance
  url: conformance/openstates-conformance.yml
- group: agent
  href: https://artifacts.apis.io/openstates/llms/openstates-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/openstates-llms.txt
- group: auth
  href: https://artifacts.apis.io/openstates/well-known/openstates-help-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/openstates-help-security.txt
- group: agent
  href: https://artifacts.apis.io/openstates/well-known/openstates-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/openstates-well-known.yml
- group: other
  href: https://artifacts.apis.io/openstates/hosts/openstates-hosts.yml
  title: ''
  type: Hosts
  url: hosts/openstates-hosts.yml
- group: other
  href: https://artifacts.apis.io/openstates/vendors/openstates-vendors.yml
  title: ''
  type: Vendors
  url: vendors/openstates-vendors.yml
- group: build
  href: https://artifacts.apis.io/openstates/packages/openstates-packages.yml
  title: ''
  type: SDKs
  url: packages/openstates-packages.yml
- group: build
  href: https://artifacts.apis.io/openstates/packages/openstates-packages.yml
  title: ''
  type: Packages
  url: packages/openstates-packages.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://pluralpolicy.com/terms-of-use
- group: operate
  title: ''
  type: Support
  url: https://help.pluralpolicy.com
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://pluralpolicy.com/privacy-policy
- group: company
  title: ''
  type: Newsroom
  url: https://pluralpolicy.com/news
- group: start
  title: ''
  type: Login
  url: https://pluralpolicy.com/app/login
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.openstates.org/contributing/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://docs.openstates.org/
- group: other
  href: https://artifacts.apis.io/openstates/capabilities/openstates-capability-edges.yml
  title: Open States Business Capability Map
  type: CapabilityMap
  url: capabilities/openstates-capability-edges.yml
- group: company
  title: ''
  type: Blog
  url: https://pluralpolicy.com/blog/
- group: company
  title: ''
  type: BlogRSS
  url: https://pluralpolicy.com/blog/feed/
- group: operate
  title: ''
  type: IssueTracker
  url: https://github.com/openstates/api-v3/issues
- group: build
  title: ''
  type: CodeOfConduct
  url: https://github.com/openstates/.github/blob/main/code_of_conduct.md
- group: commercial
  title: MIT
  type: License
  url: https://github.com/openstates/api-v3/blob/main/LICENSE
- group: agent
  href: https://artifacts.apis.io/openstates/agentic-access/openstates-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/openstates-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/openstates/security/openstates-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/openstates-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://pluralpolicy.com/open
- group: docs
  title: ''
  type: Documentation
  url: https://docs.openstates.org/
- group: build
  title: ''
  type: GitHubOrg
  url: https://github.com/openstates
- group: company
  title: ''
  type: Blog
  url: https://blog.openstates.org/
- group: commercial
  title: ''
  type: Pricing
  url: https://open.pluralpolicy.com/accounts/profile/
- group: other
  title: ''
  type: X
  url: https://twitter.com/openstates
- group: commercial
  href: https://artifacts.apis.io/openstates/plans/openstates-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/openstates-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/openstates/rate-limits/openstates-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/openstates-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/openstates/finops/openstates-finops.yml
  title: ''
  type: FinOps
  url: finops/openstates-finops.yml
- group: commercial
  href: https://artifacts.apis.io/openstates/terms/openstates-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/openstates-terms-of-service.yml
- group: commercial
  href: https://artifacts.apis.io/openstates/data-license/openstates-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/openstates-data-license.yml
created: '2026-06-13'
description: Open States is a civic technology project that aggregates and publishes legislative data for all 50 US states, Washington DC, Puerto Rico, and select municipal governments. It provides a REST API (v3) and a deprecated GraphQL API (v2) for programmatic access to bill text, sponsors, votes, legislators, committee information, and legislative events. Data is also available via bulk downloads. The project is maintained by Plural Policy as open civic infrastructure.
examples:
- key_count: 3
  name: Bills Search
  slug: bills-search
- key_count: 3
  name: Jurisdictions List
  slug: jurisdictions-list
- key_count: 3
  name: People Geo
  slug: people-geo
finops:
- has_sources: false
  method: generated
  name: Open States Finops
  primary_unit: ''
  service_category: ''
  slug: openstates-finops
  template: true
graphqls:
- description: 'The Open States GraphQL API (v2) provides programmatic access to US state legislative data through a flexible GraphQL interface. The API exposes data covering all 50 states, Washington DC, and Puerto '
  name: Open States GraphQL API
  slug: openstates-graphql
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/openstates.png
json_schemas:
- name: Bill
  property_count: 22
  slug: bill
- name: Jurisdiction
  property_count: 9
  slug: jurisdiction
- name: BillList
  property_count: 2
  slug: openstates-bill-list
- name: Bill
  property_count: 26
  slug: openstates-bill
- name: CommitteeList
  property_count: 2
  slug: openstates-committee-list
- name: Committee
  property_count: 9
  slug: openstates-committee
- name: EventList
  property_count: 2
  slug: openstates-event-list
- name: Event
  property_count: 18
  slug: openstates-event
- name: JurisdictionList
  property_count: 2
  slug: openstates-jurisdiction-list
- name: Jurisdiction
  property_count: 10
  slug: openstates-jurisdiction
- name: PersonList
  property_count: 2
  slug: openstates-person-list
- name: Person
  property_count: 20
  slug: person
jsonld:
- class_count: 63
  name: Openstates Context
  property_count: 0
  slug: openstates-context
layout: provider
modified: '2026-10-06'
name: Open States
nav: Providers
network: true
overview: 'Open States publishes 2 API contracts, indexed on the [APIs.io](https://apis.io/) network as 7 APIs, including Bills API, Committees API, Events API, and 4 more. Tagged areas include Government, Legislative, Civic Technology, State Legislature, and Bills.


  The Open States catalog on APIs.io includes 1 JSON-LD context and 2 Spectral governance rulesets.


  Open States'' developer surface includes changelog, support, getting-started guide, engineering blog, documentation, pricing, and 36 more developer resources.'
plans:
- name: Open States Plans Pricing
  plan_count: 4
  slug: openstates-plans-pricing
random_paper: 14
rate_limits:
- limit_count: 10
  name: Open States Rate Limits
  slug: openstates-rate-limits
rules:
- authorship: generated
  effective_rule_count: 6
  extends: []
  name: Open States — jsonschema rules
  rule_count: 6
  severity_counts:
    error: 0
    hint: 0
    info: 1
    warn: 5
  slug: openstates-jsonschema-spectral-rules
- authorship: generated
  effective_rule_count: 86
  extends:
  - spectral:oas
  name: Open States API Rules
  rule_count: 45
  severity_counts:
    error: 35
    hint: 0
    info: 4
    warn: 6
  slug: openstates-rules
score:
  band: developing
  composite: 48.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.85
      facet: regulatory
      mean: 13.3
      score: 19.0
      weight: 0.15
    - against: base
      contribution: -3.67
      facet: open_source
      score: 15.0
      weight: 0.1
    base: 51.66
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 48.85
  coverage:
    artifact_dirs: 36
    catalog_earned: 65.8
    catalog_earned_first_party: 0.0
    catalog_gap: 49.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 48.9
    contract_governance: 22.0
    contract_quality: 63.7
    developer_ergonomics: 50.5
    discoverability: 85.7
    operational_transparency: 35.7
  open_source:
    applies: true
    score: 15.0
  previous_composite: 48.8
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 0.0
      derived: 0
      marker_coverage: 100.0
      total: 6
    mcp: derived
    skills: unknown
  regulatory:
    applies: true
    matched_via: tags
    regime: Government & Public Sector
    regime_id: government
    score: 19.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: this provider''s published contracts declare no write operations, and a read-only API cannot create-or-update. Excluded from the denominator, not zeroed.'
    reason: read_only
screenshot: https://apis.io/screenshots/openstates/openstates-2026-06-20T191040.png
security:
- kind: domain-security
  name: Open States Domain Security
  slug: openstates-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: openstates
tags:
- Government
- Legislative
- Civic Technology
- State Legislature
- Bills
- Legislators
- Committees
- Open Data
- REST
- GraphQL
website: https://pluralpolicy.com/open
---
