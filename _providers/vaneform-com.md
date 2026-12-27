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
  band: agent-native
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: bearer
    cli: na
    consent_identity: signal
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: verified
    event_surface_described: false
    idempotency: verified
    markdown_negotiation: true
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: false
    per_operation_cost_declared: partial
    protected_resource_metadata: false
    rate_limit_signal: verified
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 43.1
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 2
  human_in_the_loop: 0
  name: Vaneform Agentic Access
  operation_count: 13
  slug: vaneform-com-agentic-access
  summary_line: 13 operations · 2 acting
api_count: 1
apis:
- baseURL: https://vaneform.com/api/v1
  baseurl_source: declared
  description: Bulk and TLD compare. Scale plus registry.
  name: Vaneform Compare API
  slug: vaneform-com-compare-api
- baseURL: https://vaneform.com/api/v1
  baseurl_source: declared
  description: Cached snapshot for one domain.
  name: Vaneform Domain API
  slug: vaneform-com-domain-api
- baseURL: https://vaneform.com/api/v1
  baseurl_source: declared
  description: US/EN keyword brief. Pro-only.
  name: Vaneform Keyword API
  slug: vaneform-com-keyword-api
- baseURL: https://vaneform.com/api/v1
  baseurl_source: declared
  description: Plan, website-lookup count, and credits. This call spends 0.
  name: Vaneform Account API
  slug: vaneform-com-account-api
- baseURL: https://vaneform.com/api/v1
  baseurl_source: declared
  description: High-volume batch traffic lookup billed against dedicated bulk traffic credits.
  name: Vaneform Bulk Traffic API
  slug: vaneform-com-bulk-traffic-api
artifact_total: 19
common:
- group: operate
  href: https://artifacts.apis.io/vaneform-com/changelog/vaneform-com-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/vaneform-com-changelog.yml
- group: build
  href: https://artifacts.apis.io/vaneform-com/packages/vaneform-com-packages.yml
  title: ''
  type: SDKs
  url: packages/vaneform-com-packages.yml
- group: build
  href: https://artifacts.apis.io/vaneform-com/packages/vaneform-com-packages.yml
  title: ''
  type: Packages
  url: packages/vaneform-com-packages.yml
- group: agent
  href: https://artifacts.apis.io/vaneform-com/agentic-access/vaneform-com-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/vaneform-com-agentic-access.yml
- group: commercial
  href: https://artifacts.apis.io/vaneform-com/plans/vaneform-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/vaneform-com-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/vaneform-com/rules/vaneform-com-rules.yml
  title: ''
  type: Spectral
  url: rules/vaneform-com-rules.yml
- group: design
  href: https://artifacts.apis.io/vaneform-com/json-ld/vaneform-com-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/vaneform-com-context.jsonld
- group: design
  href: https://artifacts.apis.io/vaneform-com/vocabulary/vaneform-com-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/vaneform-com-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/vaneform-com/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/vaneform-com/data-model/vaneform-com-data-model.yml
  title: ''
  type: DataModel
  url: data-model/vaneform-com-data-model.yml
- group: design
  href: https://artifacts.apis.io/vaneform-com/conventions/vaneform-com-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/vaneform-com-conventions.yml
- group: design
  href: https://artifacts.apis.io/vaneform-com/conventions/vaneform-com-conventions.yml
  title: ''
  type: Conventions
  url: conventions/vaneform-com-conventions.yml
- group: auth
  href: https://artifacts.apis.io/vaneform-com/security/vaneform-com-vulnerability-disclosure.yml
  title: ''
  type: Security
  url: security/vaneform-com-vulnerability-disclosure.yml
- group: design
  href: https://artifacts.apis.io/vaneform-com/errors/vaneform-com-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/vaneform-com-problem-types.yml
- group: design
  href: https://artifacts.apis.io/vaneform-com/conformance/vaneform-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/vaneform-com-conformance.yml
- group: auth
  href: https://artifacts.apis.io/vaneform-com/well-known/vaneform-com-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/vaneform-com-security.txt
- group: build
  href: https://artifacts.apis.io/vaneform-com/integrations/vaneform-com-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/vaneform-com-integration-edges.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://vaneform.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://vaneform.com/privacy
- group: commercial
  title: ''
  type: Pricing
  url: https://vaneform.com/pricing
- group: operate
  title: ''
  type: ChangeLog
  url: https://vaneform.com/changelog
- group: auth
  href: https://artifacts.apis.io/vaneform-com/authentication/vaneform-com-authentication.yml
  title: ''
  type: Authentication
  url: authentication/vaneform-com-authentication.yml
- group: auth
  href: https://artifacts.apis.io/vaneform-com/security/vaneform-com-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/vaneform-com-vulnerability-disclosure.yml
- group: agent
  href: https://artifacts.apis.io/vaneform-com/llms/vaneform-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/vaneform-com-llms.txt
- group: agent
  href: https://artifacts.apis.io/vaneform-com/well-known/vaneform-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/vaneform-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/vaneform-com/hosts/vaneform-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/vaneform-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/vaneform-com/vendors/vaneform-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/vaneform-com-vendors.yml
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/vaneform
- group: auth
  href: https://artifacts.apis.io/vaneform-com/security/vaneform-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/vaneform-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://vaneform.com/
- group: docs
  title: ''
  type: Documentation
  url: https://vaneform.com/docs/api
- group: docs
  title: ''
  type: APIReference
  url: https://vaneform.com/docs/api
- group: start
  title: ''
  type: GettingStarted
  url: https://vaneform.com/docs/api#quick-start
created: '2026-11-27'
description: Vaneform is an independent website traffic checker and domain intelligence platform that lets users look up monthly visit estimates, traffic sources, top countries, and search visibility for any website. The service offers up to three free lookups per day, with additional lookups available through a free account. It also provides growth‑focused website listings, related tools, and API access for developers to integrate traffic data into their applications.
image: https://vaneform.com/og-en.png
json_schemas:
- name: AccountResource
  property_count: 5
  slug: vaneform-com-account-resource
- name: BulkRegistryResponse
  property_count: 7
  slug: vaneform-com-bulk-registry-response
- name: BulkTrafficResponse
  property_count: 7
  slug: vaneform-com-bulk-traffic-response
- name: CompareResource
  property_count: 6
  slug: vaneform-com-compare-resource
- name: DomainResource
  property_count: 10
  slug: vaneform-com-domain-resource
- name: KeywordResource
  property_count: 14
  slug: vaneform-com-keyword-resource
jsonld:
- class_count: 24
  name: Vaneform Com Context
  property_count: 135
  slug: vaneform-com-context
layout: provider
modified: '2026-11-27'
name: Vaneform
nav: Providers
network: true
overview: 'Vaneform publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 5 APIs, including Compare API, Domain API, Keyword API, and 2 more. Tagged areas include Analytics, Traffic, SEO, Web, and Free.


  The Vaneform catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Vaneform''s developer surface includes changelog, pricing, authentication, documentation, API reference, getting-started guide, and 27 more developer resources.'
plans:
- name: Vaneform Plans Pricing
  plan_count: 5
  slug: vaneform-com-plans-pricing
random_paper: 26
rules:
- authorship: generated
  effective_rule_count: 103
  extends:
  - spectral:oas
  name: Vaneform API Rules
  rule_count: 62
  severity_counts:
    error: 60
    hint: 0
    info: 1
    warn: 1
  slug: vaneform-com-rules
score:
  band: strong
  composite: 55.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.37
      facet: regulatory
      mean: 15.1
      score: 30.9
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 53.73
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 55.39
  coverage:
    artifact_dirs: 25
    catalog_earned: 74.8
    catalog_earned_first_party: 12.0
    catalog_gap: 40.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 51.1
    contract_governance: 22.0
    contract_quality: 76.4
    developer_ergonomics: 48.3
    discoverability: 83.9
    operational_transparency: 28.6
  previous_composite: 55.4
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 100.0
      total: 5
    mcp: derived
    skills: derived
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
    applies: true
    score: 0.0
security:
- kind: authentication
  name: Vaneform Authentication
  slug: vaneform-com-authentication
  summary_line: apiKey/http · 2 schemes
- kind: domain-security
  name: Vaneform Domain Security
  slug: vaneform-com-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Vaneform Vulnerability Disclosure
  slug: vaneform-com-vulnerability-disclosure
  summary_line: security.txt · contact published
skill_count: 1
skills:
- name: vaneform-com-bulk-traffic-and-registry-lookup
  slug: vaneform-com-bulk-traffic-and-registry-lookup
  url: https://artifacts.apis.io/vaneform-com/skills/vaneform-com-bulk-traffic-and-registry-lookup.md
slug: vaneform-com
tags:
- Analytics
- Traffic
- SEO
- Web
- Free
website: https://vaneform.com/
---
