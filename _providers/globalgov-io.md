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
  band: agent-native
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
    dry_run_mode: na
    dynamic_client_registration: true
    error_semantics: verified
    event_surface_described: false
    idempotency: na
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
    pagination_ratio: paginated
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: na
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 48.1
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 0
  human_in_the_loop: 0
  name: GlobalGov Agentic Access
  operation_count: 9
  slug: globalgov-io-agentic-access
  summary_line: 9 operations
api_count: 1
apis:
- baseURL: https://globalgov.io/api/public
  baseurl_source: declared
  description: The Agencies API from GlobalGov — 2 operation(s) for agencies.
  name: GlobalGov Agencies API
  slug: globalgov-io-agencies-api
- baseURL: https://globalgov.io/api/public
  baseurl_source: declared
  description: The Awards API from GlobalGov — 2 operation(s) for awards.
  name: GlobalGov Awards API
  slug: globalgov-io-awards-api
- baseURL: https://globalgov.io/api/public
  baseurl_source: declared
  description: The Meta API from GlobalGov — 1 operation(s) for meta.
  name: GlobalGov Meta API
  slug: globalgov-io-meta-api
- baseURL: https://globalgov.io/api/public
  baseurl_source: declared
  description: The Solicitations API from GlobalGov — 2 operation(s) for solicitations.
  name: GlobalGov Solicitations API
  slug: globalgov-io-solicitations-api
- baseURL: https://globalgov.io/api/public
  baseurl_source: declared
  description: The Vendors API from GlobalGov — 2 operation(s) for vendors.
  name: GlobalGov Vendors API
  slug: globalgov-io-vendors-api
artifact_total: 19
common:
- group: other
  href: https://artifacts.apis.io/globalgov-io/capabilities/globalgov-io-capability-edges.yml
  title: GlobalGov Business Capability Map
  type: CapabilityMap
  url: capabilities/globalgov-io-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/globalgov-io/agentic-access/globalgov-io-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/globalgov-io-agentic-access.yml
- group: commercial
  href: https://artifacts.apis.io/globalgov-io/plans/globalgov-io-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/globalgov-io-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/globalgov-io/rules/globalgov-io-rules.yml
  title: ''
  type: Spectral
  url: rules/globalgov-io-rules.yml
- group: design
  href: https://artifacts.apis.io/globalgov-io/json-ld/globalgov-io-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/globalgov-io-context.jsonld
- group: design
  href: https://artifacts.apis.io/globalgov-io/vocabulary/globalgov-io-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/globalgov-io-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/globalgov-io/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/globalgov-io/data-model/globalgov-io-data-model.yml
  title: ''
  type: DataModel
  url: data-model/globalgov-io-data-model.yml
- group: design
  href: https://artifacts.apis.io/globalgov-io/errors/globalgov-io-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/globalgov-io-problem-types.yml
- group: design
  href: https://artifacts.apis.io/globalgov-io/conformance/globalgov-io-conformance.yml
  title: ''
  type: Conformance
  url: conformance/globalgov-io-conformance.yml
- group: agent
  href: https://artifacts.apis.io/globalgov-io/llms/globalgov-io-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/globalgov-io-llms.txt
- group: auth
  href: https://artifacts.apis.io/globalgov-io/well-known/globalgov-io-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/globalgov-io-security.txt
- group: agent
  href: https://artifacts.apis.io/globalgov-io/well-known/globalgov-io-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/globalgov-io-well-known.yml
- group: other
  href: https://artifacts.apis.io/globalgov-io/hosts/globalgov-io-hosts.yml
  title: ''
  type: Hosts
  url: hosts/globalgov-io-hosts.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://globalgov.io/terms
- group: auth
  href: https://artifacts.apis.io/globalgov-io/authentication/globalgov-io-authentication.yml
  title: ''
  type: Authentication
  url: authentication/globalgov-io-authentication.yml
- group: auth
  href: https://artifacts.apis.io/globalgov-io/security/globalgov-io-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/globalgov-io-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/globalgov-io/security/globalgov-io-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/globalgov-io-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://globalgov.io/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://globalgov.io/developers
- group: docs
  title: ''
  type: Documentation
  url: https://globalgov.io/api/public/v1/docs
- group: company
  title: ''
  type: Blog
  url: https://globalgov.io/blog/
- group: commercial
  title: ''
  type: Pricing
  url: https://globalgov.io/pricing
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://globalgov.io/privacy
- group: auth
  title: ''
  type: Security
  url: https://globalgov.io/security
- group: start
  title: ''
  type: SignUp
  url: https://globalgov.io/register
- group: start
  title: ''
  type: Login
  url: https://globalgov.io/login
- group: operate
  title: ''
  type: Contact
  url: https://globalgov.io/contact
- group: company
  title: ''
  type: Partners
  url: https://globalgov.io/partners
created: '2026-11-10'
description: GlobalGov provides a B2B platform delivering government procurement intelligence. It helps businesses discover open government contracts, understand who is buying, contract values, deadlines, and links to official notices, enabling them to bid effectively and stay ahead of opportunities.
image: https://globalgov.io/og-image.png
json_schemas:
- name: Agency
  property_count: 17
  slug: globalgov-io-agency
- name: Award
  property_count: 23
  slug: globalgov-io-award
- name: Page[Agency]
  property_count: 3
  slug: globalgov-io-page-agency
- name: Page[Solicitation]
  property_count: 3
  slug: globalgov-io-page-solicitation
- name: Solicitation
  property_count: 41
  slug: globalgov-io-solicitation
- name: Vendor
  property_count: 24
  slug: globalgov-io-vendor
jsonld:
- class_count: 10
  name: Globalgov Io Context
  property_count: 94
  slug: globalgov-io-context
layout: provider
modified: '2026-11-10'
name: GlobalGov
nav: Providers
network: true
overview: 'GlobalGov publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 5 APIs, including Agencies API, Awards API, Meta API, and 2 more. Tagged areas include Government, Procurement, B2B, Intelligence, and Platform.


  The GlobalGov catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  GlobalGov''s developer surface includes authentication, documentation, engineering blog, pricing, signup flow, and 24 more developer resources.'
plans:
- name: GlobalGov Plans Pricing
  plan_count: 4
  slug: globalgov-io-plans-pricing
random_paper: 18
rules:
- authorship: generated
  effective_rule_count: 88
  extends:
  - spectral:oas
  name: GlobalGov API Rules
  rule_count: 47
  severity_counts:
    error: 45
    hint: 0
    info: 1
    warn: 1
  slug: globalgov-io-rules
score:
  band: developing
  composite: 52.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.64
      facet: regulatory
      mean: 13.3
      score: 30.9
      weight: 0.15
    base: 49.62
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 52.26
  coverage:
    artifact_dirs: 24
    catalog_earned: 74.8
    catalog_earned_first_party: 12.0
    catalog_gap: 40.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 61.7
    contract_governance: 35.6
    contract_quality: 66.1
    developer_ergonomics: 34.3
    discoverability: 83.9
    operational_transparency: 9.5
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 52.3
  provenance:
    agentic_access: derived
    conformance: first-party
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 5
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    jurisdictions:
    - jurisdiction: EU
      standard: gdpr
    jurisdictions_satisfied: 1
    matched_via: tags
    regime: Government & Public Sector
    regime_id: government
    score: 30.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: this provider''s published contracts declare no write operations, and a read-only API cannot create-or-update. Excluded from the denominator, not zeroed.'
    reason: read_only
screenshot: https://apis.io/screenshots/globalgov-io/globalgov-io-2026-12-08T212517.png
security:
- kind: authentication
  name: GlobalGov Authentication
  slug: globalgov-io-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: GlobalGov Domain Security
  slug: globalgov-io-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: GlobalGov Vulnerability Disclosure
  slug: globalgov-io-vulnerability-disclosure
  summary_line: security.txt · contact published
skill_count: 1
skills:
- name: get-solicitations
  slug: globalgov-io-get_solicitations
  url: https://artifacts.apis.io/globalgov-io/skills/globalgov-io-get_solicitations.md
slug: globalgov-io
tags:
- Government
- Procurement
- B2B
- Intelligence
- Platform
website: https://globalgov.io/
---
