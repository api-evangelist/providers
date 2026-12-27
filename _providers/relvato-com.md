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
  band_gated_from: agent-native
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: false
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: deployed
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: false
    event_surface_described: verified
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
    protected_resource_metadata: verified
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: served
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 42.2
  scored_at: '2026-12-26'
api_count: 2
apis:
- description: Relvato REST API and MCP server for website monitoring
  name: Relvato API
  slug: relvato-api
- baseURL: https://app.relvato.com
  baseurl_source: declared
  description: 'Relvato API as documented publicly: 27 operations. Contract generated from the documentation by API Evangelist (2026-11-23); not the provider''s own document.'
  name: Relvato API
  slug: relvato-com-api
artifact_total: 14
asyncapis:
- description: ''
  name: Relvato Com Webhooks
  slug: relvato-com-webhooks
common:
- group: other
  href: https://artifacts.apis.io/relvato-com/capabilities/relvato-com-capability-edges.yml
  title: Relvato Business Capability Map
  type: CapabilityMap
  url: capabilities/relvato-com-capability-edges.yml
- group: commercial
  href: https://artifacts.apis.io/relvato-com/plans/relvato-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/relvato-com-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/relvato-com/rules/relvato-com-rules.yml
  title: ''
  type: Spectral
  url: rules/relvato-com-rules.yml
- group: design
  href: https://artifacts.apis.io/relvato-com/json-ld/relvato-com-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/relvato-com-context.jsonld
- group: design
  href: https://artifacts.apis.io/relvato-com/vocabulary/relvato-com-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/relvato-com-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/relvato-com/asyncapi/relvato-com-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/relvato-com-webhooks.yml
- group: design
  href: https://artifacts.apis.io/relvato-com/data-model/relvato-com-data-model.yml
  title: ''
  type: DataModel
  url: data-model/relvato-com-data-model.yml
- group: design
  href: https://artifacts.apis.io/relvato-com/conformance/relvato-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/relvato-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/relvato-com/llms/relvato-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/relvato-com-llms.txt
- group: auth
  href: https://artifacts.apis.io/relvato-com/well-known/relvato-com-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/relvato-com-security.txt
- group: auth
  href: https://artifacts.apis.io/relvato-com/well-known/relvato-com-relvato-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/relvato-com-relvato-security.txt
- group: auth
  href: https://artifacts.apis.io/relvato-com/well-known/relvato-com-app-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/relvato-com-app-security.txt
- group: agent
  href: https://artifacts.apis.io/relvato-com/well-known/relvato-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/relvato-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/relvato-com/hosts/relvato-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/relvato-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/relvato-com/vendors/relvato-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/relvato-com-vendors.yml
- group: operate
  title: ''
  type: StatusPage
  url: https://www.relvato.com/status
- group: auth
  title: ''
  type: Security
  url: https://www.relvato.com/monitoring/security
- group: company
  title: ''
  type: Newsroom
  url: https://www.relvato.com/newsroom
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/relvato
- group: operate
  title: ''
  type: ChangeLog
  url: https://www.relvato.com/changelog
- group: auth
  href: https://artifacts.apis.io/relvato-com/security/relvato-com-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/relvato-com-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/relvato-com/security/relvato-com-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/relvato-com-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/relvato-com/security/relvato-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/relvato-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://relvato.com/
- group: docs
  title: ''
  type: Documentation
  url: https://www.relvato.com/docs
- group: start
  title: ''
  type: DeveloperPortal
  url: https://www.relvato.com/developers
- group: commercial
  title: ''
  type: Pricing
  url: https://www.relvato.com/pricing
- group: operate
  title: ''
  type: Support
  url: https://www.relvato.com/contact
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.relvato.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.relvato.com/privacy
created: '2026-11-22'
description: Relvato provides continuous website monitoring and regression testing services. It offers free monitoring for small sites, paid plans for agencies, and a suite of tools such as uptime calculators, malware scanners, and compliance checks. The platform supports integrations with WordPress, WooCommerce, Shopify, Cloudflare and more, targeting developers and agencies needing reliable uptime and security monitoring.
image: https://www.relvato.com/en/opengraph-image?e8243441d8a7aab5
json_schemas:
- name: PostApiV1HooksRequest
  property_count: 3
  slug: relvato-com-post-api-v1-hooks-request
- name: PostApiV1HooksTestRequest
  property_count: 1
  slug: relvato-com-post-api-v1-hooks-test-request
- name: PostApiV1SitesIdGoalsRequest
  property_count: 1
  slug: relvato-com-post-api-v1-sites-id-goals-request
- name: PostApiV1SitesIdHeartbeatsRequest
  property_count: 4
  slug: relvato-com-post-api-v1-sites-id-heartbeats-request
- name: PostApiV1SitesRequest
  property_count: 3
  slug: relvato-com-post-api-v1-sites-request
jsonld:
- class_count: 5
  name: Relvato Com Context
  property_count: 10
  slug: relvato-com-context
layout: provider
modified: '2026-11-22'
name: Relvato
nav: Providers
network: true
overview: 'Relvato is listed with 2 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Monitoring, Websites, Automation, DevOps, and Software-as-a-Service.


  The Relvato catalog on APIs.io includes 1 event-driven AsyncAPI specification, 1 JSON-LD context, and 1 Spectral governance ruleset.


  Relvato''s developer surface includes changelog, documentation, pricing, support, and 26 more developer resources.'
plans:
- name: Relvato Plans Pricing
  plan_count: 4
  slug: relvato-com-plans-pricing
random_paper: 9
rules:
- authorship: generated
  effective_rule_count: 83
  extends:
  - spectral:oas
  name: Relvato API Rules
  rule_count: 42
  severity_counts:
    error: 40
    hint: 0
    info: 1
    warn: 1
  slug: relvato-com-rules
score:
  band: developing
  composite: 45.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 3.24
      facet: regulatory
      mean: 15.1
      score: 36.7
      weight: 0.15
    base: 42.4
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 45.64
  coverage:
    artifact_dirs: 20
    catalog_earned: 74.8
    catalog_earned_first_party: 12.0
    catalog_gap: 40.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 57.4
    contract_governance: 22.0
    contract_quality: 34.2
    developer_ergonomics: 23.3
    discoverability: 85.7
    operational_transparency: 50.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 45.6
  provenance:
    conformance: derived
    contracts:
      callable: 100.0
      derived: 1
      marker_coverage: 100.0
      total: 1
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 36.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Relvato Domain Security
  slug: relvato-com-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
- kind: vulnerability-disclosure
  name: Relvato Vulnerability Disclosure
  slug: relvato-com-vulnerability-disclosure
  summary_line: security.txt · contact published
- kind: trust-center
  name: Relvato Trust Center
  slug: relvato-com-trust-center
  summary_line: trust center published
slug: relvato-com
tags:
- Monitoring
- Websites
- Automation
- DevOps
- Software-as-a-Service
website: https://relvato.com/
---
