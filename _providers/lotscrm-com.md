---
access_model:
  confidence: low
  label: Paid
  onboarding: unknown
  pricing: paid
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
    agentic_access: false
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: false
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_server: false
    mcp_tool_quality: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    pagination_ratio: na
    protected_resource_metadata: verified
    rate_limit_signal: false
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 33.7
  scored_at: '2026-12-12'
api_count: 2
apis:
- description: REST API for LotsCRM providing access to contacts, deals, pipelines and AI‑agent features.
  name: LotsCRM API
  slug: lotscrm-api
- description: 'LotsCRM API as documented publicly: 23 operations. Contract generated from the documentation by API Evangelist (2026-11-17); not the provider''s own document.'
  name: LotsCRM API
  slug: lotscrm-com-api
artifact_total: 10
common:
- group: other
  href: https://artifacts.apis.io/lotscrm-com/capabilities/lotscrm-com-capability-edges.yml
  title: ''
  type: CapabilityMap
  url: capabilities/lotscrm-com-capability-edges.yml
- group: commercial
  href: https://artifacts.apis.io/lotscrm-com/plans/lotscrm-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/lotscrm-com-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/lotscrm-com/rules/lotscrm-com-rules.yml
  title: ''
  type: Spectral
  url: rules/lotscrm-com-rules.yml
- group: design
  href: https://artifacts.apis.io/lotscrm-com/json-ld/lotscrm-com-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/lotscrm-com-context.jsonld
- group: design
  href: https://artifacts.apis.io/lotscrm-com/vocabulary/lotscrm-com-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/lotscrm-com-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/lotscrm-com/data-model/lotscrm-com-data-model.yml
  title: ''
  type: DataModel
  url: data-model/lotscrm-com-data-model.yml
- group: operate
  href: https://artifacts.apis.io/lotscrm-com/changelog/lotscrm-com-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/lotscrm-com-changelog.yml
- group: auth
  title: ''
  type: Security
  url: https://www.lotstech.com/security
- group: design
  href: https://artifacts.apis.io/lotscrm-com/conformance/lotscrm-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/lotscrm-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/lotscrm-com/llms/lotscrm-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/lotscrm-com-llms.txt
- group: auth
  href: https://artifacts.apis.io/lotscrm-com/well-known/lotscrm-com-www-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/lotscrm-com-www-security.txt
- group: auth
  href: https://artifacts.apis.io/lotscrm-com/well-known/lotscrm-com-support-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/lotscrm-com-support-security.txt
- group: auth
  href: https://artifacts.apis.io/lotscrm-com/well-known/lotscrm-com-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/lotscrm-com-security.txt
- group: agent
  href: https://artifacts.apis.io/lotscrm-com/well-known/lotscrm-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/lotscrm-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/lotscrm-com/hosts/lotscrm-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/lotscrm-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/lotscrm-com/vendors/lotscrm-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/lotscrm-com-vendors.yml
- group: start
  title: ''
  type: Login
  url: https://api.lotscrm.com/login
- group: operate
  title: ''
  type: ChangeLog
  url: https://support.lotscrm.com/changelog
- group: auth
  href: https://artifacts.apis.io/lotscrm-com/security/lotscrm-com-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/lotscrm-com-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/lotscrm-com/security/lotscrm-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/lotscrm-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://lotscrm.com/
- group: docs
  title: ''
  type: Documentation
  url: https://api.lotscrm.com/docs.md
- group: start
  title: ''
  type: DeveloperPortal
  url: https://lotscrm.com/mcp
- group: commercial
  title: ''
  type: Pricing
  url: https://lotscrm.com/pricing
- group: company
  title: ''
  type: Blog
  url: https://lotscrm.com/blog
- group: operate
  title: ''
  type: Support
  url: https://support.lotscrm.com/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.lotstech.com/terms-of-service
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.lotstech.com/privacy-policy
coverage:
  checked: '2026-11-17'
  detail: The provider's API documentation is available as Markdown at https://api.lotscrm.com/docs.md but no OpenAPI, AsyncAPI, GraphQL, gRPC, or WSDL contract is published.
  evidence:
  - status: 200
    url: https://api.lotscrm.com/docs.md
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-17'
description: LotsCRM is a simple CRM platform designed for founders and small teams, offering unlimited contacts, deals, pipelines, and AI‑assisted agent features. Users can log calls, automate follow‑ups, and manage sales workspaces with flexible pricing per workspace. The service includes robust data security, nightly backups, and integration with LotsTech’s ecosystem of products such as LotsSocial, LotsNotes, and LotsLink.
image: https://lotscrm.com/opengraph-image
json_schemas:
- name: GetApiV1LotscrmEndpointResponse
  property_count: 3
  slug: lotscrm-com-get-api-v1-lotscrm-endpoint-response
- name: PostApiV1LotscrmCheckoutRequest
  property_count: 3
  slug: lotscrm-com-post-api-v1-lotscrm-checkout-request
jsonld:
- class_count: 2
  name: Lotscrm Com Context
  property_count: 6
  slug: lotscrm-com-context
layout: provider
modified: '2026-11-17'
name: LotsCRM
nav: Providers
network: true
overview: 'LotsCRM is listed with 2 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include CRM, Software-as-a-Service, Artificial Intelligence, Sales, and Small Teams.


  The LotsCRM catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  LotsCRM''s developer surface includes changelog, documentation, pricing, engineering blog, support, and 23 more developer resources.'
plans:
- name: LotsCRM Plans Pricing
  plan_count: 4
  slug: lotscrm-com-plans-pricing
random_paper: 16
rules:
- authorship: generated
  effective_rule_count: 79
  extends:
  - spectral:oas
  name: LotsCRM API Rules
  rule_count: 38
  severity_counts:
    error: 36
    hint: 0
    info: 1
    warn: 1
  slug: lotscrm-com-rules
score:
  band: thin
  composite: 38.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.97
      facet: regulatory
      mean: 15.1
      score: 28.2
      weight: 0.15
    base: 36.29
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 38.26
  coverage:
    artifact_dirs: 23
    catalog_earned: 63.8
    catalog_earned_first_party: 12.0
    catalog_gap: 51.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: -0.1
  facets:
    access_clarity: 61.7
    contract_governance: 22.0
    contract_quality: 22.4
    developer_ergonomics: 25.6
    discoverability: 75.0
    operational_transparency: 23.8
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 38.4
  provenance:
    conformance: derived
    contracts:
      callable: 0.0
      derived: 1
      marker_coverage: 100.0
      total: 1
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 28.2
  schema_version: 0.35.0
  scored_at: '2026-12-12'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/lotscrm-com/lotscrm-com-2026-12-08T225351.png
security:
- kind: domain-security
  name: LotsCRM Domain Security
  slug: lotscrm-com-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: LotsCRM Vulnerability Disclosure
  slug: lotscrm-com-vulnerability-disclosure
  summary_line: security.txt · contact published
skill_count: 1
skills:
- name: lots-crm
  slug: lotscrm-com-agent-skill
slug: lotscrm-com
tags:
- CRM
- Software-as-a-Service
- Artificial Intelligence
- Sales
- Small Teams
website: https://lotscrm.com/
---
