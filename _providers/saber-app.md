---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - authentication
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: false
    agentic_commerce: false
    auth_clarity: bearer
    cli: quarter
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: false
    event_surface_described: documented
    idempotency: false
    markdown_negotiation: true
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: mostly
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: partial
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 18.8
  scored_at: '2026-12-26'
api_count: 2
apis:
- description: API reference for Saber platform
  name: Saber API
  slug: saber-api
- baseURL: https://api.saber.app
  baseurl_source: declared
  description: 'Saber API as documented publicly: 22 operations. Contract generated from the documentation by API Evangelist (2026-11-23); not the provider''s own document.'
  name: Saber API
  slug: saber-app-api
artifact_total: 12
common:
- group: other
  href: https://artifacts.apis.io/saber-app/capabilities/saber-app-capability-edges.yml
  title: Saber Business Capability Map
  type: CapabilityMap
  url: capabilities/saber-app-capability-edges.yml
- group: docs
  title: ''
  type: Documentation
  url: https://docs.saber.app/
- group: design
  href: https://artifacts.apis.io/saber-app/rules/saber-app-rules.yml
  title: ''
  type: Spectral
  url: rules/saber-app-rules.yml
- group: design
  href: https://artifacts.apis.io/saber-app/json-ld/saber-app-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/saber-app-context.jsonld
- group: design
  href: https://artifacts.apis.io/saber-app/vocabulary/saber-app-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/saber-app-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/saber-app/data-model/saber-app-data-model.yml
  title: ''
  type: DataModel
  url: data-model/saber-app-data-model.yml
- group: build
  href: https://artifacts.apis.io/saber-app/cli/saber-app-cli.yml
  title: ''
  type: CLI
  url: cli/saber-app-cli.yml
- group: auth
  href: https://artifacts.apis.io/saber-app/authentication/saber-app-authentication.yml
  title: ''
  type: Authentication
  url: authentication/saber-app-authentication.yml
- group: design
  href: https://artifacts.apis.io/saber-app/conformance/saber-app-conformance.yml
  title: ''
  type: Conformance
  url: conformance/saber-app-conformance.yml
- group: agent
  href: https://artifacts.apis.io/saber-app/llms/saber-app-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/saber-app-llms.txt
- group: auth
  href: https://artifacts.apis.io/saber-app/well-known/saber-app-help-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/saber-app-help-security.txt
- group: agent
  href: https://artifacts.apis.io/saber-app/well-known/saber-app-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/saber-app-well-known.yml
- group: other
  href: https://artifacts.apis.io/saber-app/hosts/saber-app-hosts.yml
  title: ''
  type: Hosts
  url: hosts/saber-app-hosts.yml
- group: other
  href: https://artifacts.apis.io/saber-app/vendors/saber-app-vendors.yml
  title: ''
  type: Vendors
  url: vendors/saber-app-vendors.yml
- group: design
  title: ''
  type: Webhooks
  url: https://www.saber.app/glossary/webhook
- group: operate
  title: ''
  type: Support
  url: https://help.saber.app/en/
- group: operate
  title: ''
  type: ChangeLog
  url: https://docs.saber.app/changelog
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.saber.app/skills/installation
- group: docs
  title: ''
  type: APIReference
  url: https://docs.saber.app/llms-full.txt
- group: auth
  href: https://artifacts.apis.io/saber-app/security/saber-app-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/saber-app-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://saber.app/
- group: commercial
  title: ''
  type: Pricing
  url: https://www.saber.app/pricing
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.saber.app/terms-of-service
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.saber.app/privacy-policy
- group: company
  title: ''
  type: Blog
  url: https://www.saber.app/blog
- group: operate
  title: ''
  type: Contact
  url: https://www.saber.app/contact
created: '2026-11-23'
description: Saber provides an Applied AI platform for enterprises, delivering critical AI systems that generate intelligence, automate work, and achieve operational superiority. Founded by operators and leaders with experience scaling technology companies, Saber helps organizations adopt and operationalize AI faster, turning data into clear answers and measurable outcomes. The platform offers solutions across insurance, banking, and other regulated industries, emphasizing security, compliance, and enterprise-grade protection.
json_schemas:
- name: GetV1CompaniesSummariesResponse
  property_count: 6
  slug: saber-app-get-v1-companies-summaries-response
- name: GetV1EnrichmentTemplatesResponse
  property_count: 5
  slug: saber-app-get-v1-enrichment-templates-response
- name: GetV1MonitorsResponse
  property_count: 13
  slug: saber-app-get-v1-monitors-response
- name: GetV1Monitors497F6Eca62764993Bfeb53Cbbbba6F08Response
  property_count: 13
  slug: saber-app-get-v1-monitors497-f6-eca62764993-bfeb53-cbbbba6-f08-response
- name: PatchV1MonitorsMonitoridRequest
  property_count: 5
  slug: saber-app-patch-v1-monitors-monitorid-request
- name: PatchV1MonitorsMonitoridResponse
  property_count: 13
  slug: saber-app-patch-v1-monitors-monitorid-response
jsonld:
- class_count: 20
  name: Saber App Context
  property_count: 26
  slug: saber-app-context
layout: provider
modified: '2026-11-23'
name: Saber
nav: Providers
network: true
overview: 'Saber is listed with 2 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Artificial Intelligence, Enterprise, Platform, Applied AI, and Automation.


  The Saber catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Saber''s developer surface includes documentation, CLI, authentication, support, changelog, getting-started guide, API reference, and 19 more developer resources.'
random_paper: 11
rules:
- authorship: generated
  effective_rule_count: 85
  extends:
  - spectral:oas
  name: Saber API Rules
  rule_count: 44
  severity_counts:
    error: 40
    hint: 0
    info: 2
    warn: 2
  slug: saber-app-rules
score:
  band: thin
  composite: 37.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.44
      facet: regulatory
      mean: 15.1
      score: 24.7
      weight: 0.15
    base: 36.45
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 37.89
  coverage:
    artifact_dirs: 20
    catalog_earned: 55.8
    catalog_earned_first_party: 0.0
    catalog_gap: 59.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 25.5
    contract_governance: 22.0
    contract_quality: 25.5
    developer_ergonomics: 55.8
    discoverability: 71.4
    operational_transparency: 31.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 37.9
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
    score: 24.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: Saber Authentication
  slug: saber-app-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: Saber Domain Security
  slug: saber-app-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
slug: saber-app
tags:
- Artificial Intelligence
- Enterprise
- Platform
- Applied AI
- Automation
website: https://saber.app/
---
