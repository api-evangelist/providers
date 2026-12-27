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
    operation_distinctiveness: na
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
  score: 31.0
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: 'eSignatures.com API as documented publicly: 26 operations. Contract generated from the documentation by API Evangelist (2026-11-07); not the provider''s own document.'
  name: eSignatures.com API
  slug: esignatures-com-api
artifact_total: 10
common:
- group: other
  href: https://artifacts.apis.io/esignatures-com/capabilities/esignatures-com-capability-edges.yml
  title: eSignatures.com Business Capability Map
  type: CapabilityMap
  url: capabilities/esignatures-com-capability-edges.yml
- group: other
  href: https://artifacts.apis.io/esignatures-com/vendors/esignatures-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/esignatures-com-vendors.yml
- group: design
  href: https://artifacts.apis.io/esignatures-com/rules/esignatures-com-rules.yml
  title: ''
  type: Spectral
  url: rules/esignatures-com-rules.yml
- group: design
  href: https://artifacts.apis.io/esignatures-com/json-ld/esignatures-com-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/esignatures-com-context.jsonld
- group: design
  href: https://artifacts.apis.io/esignatures-com/vocabulary/esignatures-com-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/esignatures-com-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/esignatures-com/data-model/esignatures-com-data-model.yml
  title: ''
  type: DataModel
  url: data-model/esignatures-com-data-model.yml
- group: design
  href: https://artifacts.apis.io/esignatures-com/conformance/esignatures-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/esignatures-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/esignatures-com/llms/esignatures-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/esignatures-com-llms.txt
- group: agent
  href: https://artifacts.apis.io/esignatures-com/well-known/esignatures-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/esignatures-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/esignatures-com/hosts/esignatures-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/esignatures-com-hosts.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://esignatures.com/legal/terms-and-conditions.pdf
- group: operate
  title: ''
  type: Support
  url: https://esignatures.com/support
- group: operate
  title: ''
  type: StatusPage
  url: https://status.esignatures.com/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://esignatures.com/legal/privacy-policy.pdf
- group: start
  title: ''
  type: Login
  url: https://esignatures.com/login
- group: docs
  title: ''
  type: Documentation
  url: https://esignatures.com/docs/api
- group: commercial
  title: ''
  type: Pricing
  url: https://esignatures.com/pricing
- group: start
  title: ''
  type: GettingStarted
  url: https://esignatures.com/docs/getting_started
- group: auth
  href: https://artifacts.apis.io/esignatures-com/security/esignatures-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/esignatures-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://esignatures.com/
coverage:
  checked: '2026-11-07'
  detail: The API reference page is HTML without any published OpenAPI, AsyncAPI, GraphQL, or other machine‑readable contract.
  evidence:
  - status: 200
    url: https://esignatures.com/docs/api
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-07'
description: eSignatures.com provides an online electronic signature platform that lets businesses create, send, and manage contracts via a web dashboard, REST API, and integrations such as Zapier, ChatGPT, and Claude. The service supports mobile‑first signing, live photo ID verification, bulk sending, and custom branding, and it complies with U.S. ESIGN, EU eIDAS, HIPAA, ISO 27001, and other regional regulations.
image: https://cdncf.esignatures.com/assets/logo/esignaturescom-logo-padded-black-onwhite-circle-512w-928f98f121838b6f3ab8aef884afe38231630fe9d81240ecf3df6ae3096481fc.png
json_schemas:
- name: GetApiContracts1Contr112222Response
  property_count: 9
  slug: esignatures-com-get-api-contracts1-contr112222-response
- name: GetApiTemplates4Templ448888CollaboratorsResponse
  property_count: 1
  slug: esignatures-com-get-api-templates4-templ448888-collaborators-response
- name: GetApiTemplates4Templ448888Response
  property_count: 1
  slug: esignatures-com-get-api-templates4-templ448888-response
- name: PostApiActionResponse
  property_count: 1
  slug: esignatures-com-post-api-action-response
- name: PostApiTemplatesTemplateidRequest
  property_count: 2
  slug: esignatures-com-post-api-templates-templateid-request
- name: PostApiTemplates4Templ448888CollaboratorsResponse
  property_count: 1
  slug: esignatures-com-post-api-templates4-templ448888-collaborators-response
jsonld:
- class_count: 30
  name: Esignatures Com Context
  property_count: 17
  slug: esignatures-com-context
layout: provider
modified: '2026-11-07'
name: eSignatures.com
nav: Providers
network: true
overview: 'eSignatures.com is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include E-Signature, Compliance, Mobile First, Bulk Sending, and Integration.


  The eSignatures.com catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  eSignatures.com''s developer surface includes support, documentation, pricing, getting-started guide, and 16 more developer resources.'
random_paper: 38
rules:
- authorship: generated
  effective_rule_count: 78
  extends:
  - spectral:oas
  name: eSignatures.com API Rules
  rule_count: 37
  severity_counts:
    error: 34
    hint: 0
    info: 1
    warn: 2
  slug: esignatures-com-rules
score:
  band: thin
  composite: 31.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.87
      facet: regulatory
      mean: 15.1
      score: 20.9
      weight: 0.15
    base: 30.51
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 31.38
  coverage:
    artifact_dirs: 18
    catalog_earned: 57.8
    catalog_earned_first_party: 0.0
    catalog_gap: 57.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 36.2
    contract_governance: 22.0
    contract_quality: 28.9
    developer_ergonomics: 25.6
    discoverability: 64.3
    operational_transparency: 14.3
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 31.4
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
    score: 20.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: eSignatures.com Domain Security
  slug: esignatures-com-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: esignatures-com
tags:
- E-Signature
- Compliance
- Mobile First
- Bulk Sending
- Integration
- AI-native
website: https://esignatures.com/
---
