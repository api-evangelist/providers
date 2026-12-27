---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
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
    protected_resource_metadata: verified
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 32.4
  scored_at: '2026-12-26'
api_count: 2
apis:
- description: AI risk assessment and agent security platform API
  name: Redthread API
  slug: redthread-api
- baseURL: https://app.redthreadsec.com
  baseurl_source: declared
  description: 'Redthread API as documented publicly: 6 operations. Contract generated from the documentation by API Evangelist (2026-11-23); not the provider''s own document.'
  name: Redthread API
  slug: redthreadsec-com-api
artifact_total: 11
common:
- group: other
  href: https://artifacts.apis.io/redthreadsec-com/capabilities/redthreadsec-com-capability-edges.yml
  title: Redthread Business Capability Map
  type: CapabilityMap
  url: capabilities/redthreadsec-com-capability-edges.yml
- group: design
  href: https://artifacts.apis.io/redthreadsec-com/rules/redthreadsec-com-rules.yml
  title: ''
  type: Spectral
  url: rules/redthreadsec-com-rules.yml
- group: design
  href: https://artifacts.apis.io/redthreadsec-com/json-ld/redthreadsec-com-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/redthreadsec-com-context.jsonld
- group: design
  href: https://artifacts.apis.io/redthreadsec-com/vocabulary/redthreadsec-com-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/redthreadsec-com-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/redthreadsec-com/data-model/redthreadsec-com-data-model.yml
  title: ''
  type: DataModel
  url: data-model/redthreadsec-com-data-model.yml
- group: auth
  title: ''
  type: Compliance
  url: https://redthreadsec.com/trust
- group: auth
  title: ''
  type: Security
  url: https://trust.redthreadsec.com/security
- group: design
  href: https://artifacts.apis.io/redthreadsec-com/conformance/redthreadsec-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/redthreadsec-com-conformance.yml
- group: auth
  href: https://artifacts.apis.io/redthreadsec-com/well-known/redthreadsec-com-trust-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/redthreadsec-com-trust-security.txt
- group: auth
  href: https://artifacts.apis.io/redthreadsec-com/well-known/redthreadsec-com-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/redthreadsec-com-security.txt
- group: auth
  href: https://artifacts.apis.io/redthreadsec-com/well-known/redthreadsec-com-app-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/redthreadsec-com-app-security.txt
- group: agent
  href: https://artifacts.apis.io/redthreadsec-com/well-known/redthreadsec-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/redthreadsec-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/redthreadsec-com/hosts/redthreadsec-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/redthreadsec-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/redthreadsec-com/vendors/redthreadsec-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/redthreadsec-com-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://redthreadsec.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://redthreadsec.com/privacy
- group: commercial
  title: ''
  type: Pricing
  url: https://redthreadsec.com/pricing
- group: company
  title: ''
  type: Newsroom
  url: https://redthreadsec.com/newsroom
- group: start
  title: ''
  type: GettingStarted
  url: https://trust.redthreadsec.com/quickstart
- group: docs
  title: ''
  type: Documentation
  url: https://redthreadsec.com/docs
- group: company
  title: ''
  type: Blog
  url: https://redthreadsec.com/blog
- group: auth
  href: https://artifacts.apis.io/redthreadsec-com/security/redthreadsec-com-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/redthreadsec-com-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/redthreadsec-com/security/redthreadsec-com-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/redthreadsec-com-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/redthreadsec-com/security/redthreadsec-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/redthreadsec-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://redthreadsec.com/
coverage:
  checked: '2026-11-23'
  detail: Documentation is served as HTML without a discoverable OpenAPI or other machine-readable contract.
  evidence:
  - status: 200
    url: https://redthreadsec.com/docs
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-22'
description: Redthread Security provides an AI risk assessment and agent security platform. It offers a graph engine that inventories AI infrastructure, maps agents, tools, models, and data connections, and assigns cryptographic identities to agents. The platform includes free estate scans, continuous monitoring, and compliance features, targeting enterprises adopting AI agents.
image: https://redthreadsec.com/img/logo/millenniums-social-og-1200x630.png
json_schemas:
- name: PostApiSignupRequest
  property_count: 3
  slug: redthreadsec-com-post-api-signup-request
- name: PostApiTrustSignalActionsRequest
  property_count: 3
  slug: redthreadsec-com-post-api-trust-signal-actions-request
- name: PostApiTrustSignalAgentsRequest
  property_count: 3
  slug: redthreadsec-com-post-api-trust-signal-agents-request
- name: PostApiTrustSignalWebhooksRequest
  property_count: 2
  slug: redthreadsec-com-post-api-trust-signal-webhooks-request
jsonld:
- class_count: 4
  name: Redthreadsec Com Context
  property_count: 11
  slug: redthreadsec-com-context
layout: provider
modified: '2026-11-22'
name: Redthread
nav: Providers
network: true
overview: 'Redthread is listed with 2 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Artificial Intelligence, Security, Risk Assessment, Agent Identity, and Enterprise.


  The Redthread catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Redthread''s developer surface includes pricing, getting-started guide, documentation, engineering blog, and 21 more developer resources.'
random_paper: 26
rules:
- authorship: generated
  effective_rule_count: 79
  extends:
  - spectral:oas
  name: Redthread API Rules
  rule_count: 38
  severity_counts:
    error: 36
    hint: 0
    info: 1
    warn: 1
  slug: redthreadsec-com-rules
score:
  band: thin
  composite: 32.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.7
      facet: regulatory
      mean: 15.1
      score: 33.1
      weight: 0.15
    base: 29.68
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 32.38
  coverage:
    artifact_dirs: 20
    catalog_earned: 54.8
    catalog_earned_first_party: 0.0
    catalog_gap: 60.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 38.3
    contract_governance: 22.0
    contract_quality: 26.1
    developer_ergonomics: 23.3
    discoverability: 69.6
    operational_transparency: 9.5
  previous_composite: 32.4
  provenance:
    conformance: derived
    contracts:
      callable: 100.0
      derived: 1
      marker_coverage: 100.0
      total: 1
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 33.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Redthread Domain Security
  slug: redthreadsec-com-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Redthread Vulnerability Disclosure
  slug: redthreadsec-com-vulnerability-disclosure
  summary_line: security.txt · contact published
- kind: trust-center
  name: Redthread Trust Center
  slug: redthreadsec-com-trust-center
  summary_line: SOC 2, ISO 27001, PCI DSS, HIPAA, GDPR
slug: redthreadsec-com
tags:
- Artificial Intelligence
- Security
- Risk Assessment
- Agent Identity
- Enterprise
website: https://redthreadsec.com/
---
