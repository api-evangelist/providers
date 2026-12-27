---
access_model:
  confidence: medium
  label: Freemium
  onboarding: unknown
  pricing: freemium
  public: false
  source:
  - plans
  - authentication
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-ready
  dimensions:
    agent_card: false
    agent_skills: false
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
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 36.6
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Voydar API as documented publicly. Contract generated from the documentation by API Evangelist (2026-11-28); not the provider's own document.
  name: Voydar API
  slug: voydar-com-api
artifact_total: 7
asyncapis:
- description: ''
  name: Voydar Com Webhooks
  slug: voydar-com-webhooks
common:
- group: other
  href: https://artifacts.apis.io/voydar-com/capabilities/voydar-com-capability-edges.yml
  title: Voydar Business Capability Map
  type: CapabilityMap
  url: capabilities/voydar-com-capability-edges.yml
- group: commercial
  href: https://artifacts.apis.io/voydar-com/plans/voydar-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/voydar-com-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/voydar-com/rules/voydar-com-rules.yml
  title: ''
  type: Spectral
  url: rules/voydar-com-rules.yml
- group: design
  href: https://artifacts.apis.io/voydar-com/vocabulary/voydar-com-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/voydar-com-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/voydar-com/asyncapi/voydar-com-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/voydar-com-webhooks.yml
- group: auth
  href: https://artifacts.apis.io/voydar-com/authentication/voydar-com-authentication.yml
  title: ''
  type: Authentication
  url: authentication/voydar-com-authentication.yml
- group: design
  href: https://artifacts.apis.io/voydar-com/conformance/voydar-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/voydar-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/voydar-com/llms/voydar-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/voydar-com-llms.txt
- group: auth
  href: https://artifacts.apis.io/voydar-com/well-known/voydar-com-voydar-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/voydar-com-voydar-security.txt
- group: auth
  href: https://artifacts.apis.io/voydar-com/well-known/voydar-com-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/voydar-com-security.txt
- group: agent
  href: https://artifacts.apis.io/voydar-com/well-known/voydar-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/voydar-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/voydar-com/hosts/voydar-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/voydar-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/voydar-com/vendors/voydar-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/voydar-com-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.voydar.com/terms
- group: operate
  title: ''
  type: Support
  url: https://www.voydar.com/support
- group: auth
  title: ''
  type: Security
  url: https://www.voydar.com/security
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.voydar.com/privacy
- group: commercial
  title: ''
  type: Pricing
  url: https://www.voydar.com/pricing
- group: company
  title: ''
  type: Newsroom
  url: https://www.voydar.com/news
- group: docs
  title: ''
  type: Documentation
  url: https://www.voydar.com/guides
- group: start
  title: ''
  type: DeveloperPortal
  url: https://www.voydar.com/developers
- group: start
  title: ''
  type: GettingStarted
  url: https://www.voydar.com/developers/start
- group: docs
  title: ''
  type: APIReference
  url: https://www.voydar.com/developers/reference
- group: auth
  href: https://artifacts.apis.io/voydar-com/security/voydar-com-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/voydar-com-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/voydar-com/security/voydar-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/voydar-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.voydar.com/
coverage:
  checked: '2026-11-28'
  detail: No OpenAPI, AsyncAPI, GraphQL, or other machine‑readable contract found on the API host despite public developer documentation.
  evidence:
  - status: 404
    url: https://api.voydar.com/openapi.json
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-28'
description: Voydar provides free live ship tracking, maritime intelligence, and a suite of data APIs covering vessels, ports, companies, sanctions, and related maritime information. Users can access real‑time ship positions, historical data, and analytics through RESTful endpoints, supporting developers building logistics, compliance, and maritime analytics applications.
image: https://www.voydar.com/opengraph-image
layout: provider
modified: '2026-11-28'
name: Voydar
nav: Providers
network: true
overview: 'Voydar is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Maritime, Data, Tracking, and Open Data.


  The Voydar catalog on APIs.io includes 1 event-driven AsyncAPI specification and 1 Spectral governance ruleset.


  Voydar''s developer surface includes authentication, support, pricing, documentation, getting-started guide, API reference, and 20 more developer resources.'
plans:
- name: Voydar Plans Pricing
  plan_count: 6
  slug: voydar-com-plans-pricing
random_paper: 25
rules:
- authorship: generated
  effective_rule_count: 74
  extends:
  - spectral:oas
  name: Voydar API Rules
  rule_count: 33
  severity_counts:
    error: 31
    hint: 0
    info: 1
    warn: 1
  slug: voydar-com-rules
score:
  band: developing
  composite: 40.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.81
      facet: regulatory
      mean: 13.3
      score: 32.0
      weight: 0.15
    base: 37.27
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 40.08
  coverage:
    artifact_dirs: 18
    catalog_earned: 44.8
    catalog_earned_first_party: 12.0
    catalog_gap: 70.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 51.1
    contract_governance: 22.0
    contract_quality: 19.0
    developer_ergonomics: 53.5
    discoverability: 67.9
    operational_transparency: 16.7
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 40.1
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
    matched_via: tags
    regime: Government & Public Sector
    regime_id: government
    score: 32.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: Voydar Authentication
  slug: voydar-com-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: Voydar Domain Security
  slug: voydar-com-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Voydar Vulnerability Disclosure
  slug: voydar-com-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: voydar-com
tags:
- Maritime
- Data
- Tracking
- Open Data
website: https://www.voydar.com/
---
