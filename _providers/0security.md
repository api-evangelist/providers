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
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: false
    agentic_commerce: false
    auth_clarity: bearer
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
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
    operation_distinctiveness: false
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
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
  score: 14.8
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: 0security API as documented publicly. Contract generated from the documentation by API Evangelist (2026-12-06); not the provider's own document.
  name: 0security API
  slug: 0security-api
artifact_total: 7
common:
- group: design
  href: https://artifacts.apis.io/0security/rules/0security-rules.yml
  title: ''
  type: Spectral
  url: rules/0security-rules.yml
- group: design
  href: https://artifacts.apis.io/0security/json-ld/0security-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/0security-context.jsonld
- group: design
  href: https://artifacts.apis.io/0security/vocabulary/0security-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/0security-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/0security/data-model/0security-data-model.yml
  title: ''
  type: DataModel
  url: data-model/0security-data-model.yml
- group: design
  href: https://artifacts.apis.io/0security/conformance/0security-conformance.yml
  title: ''
  type: Conformance
  url: conformance/0security-conformance.yml
- group: agent
  href: https://artifacts.apis.io/0security/llms/0security-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/0security-llms.txt
- group: auth
  href: https://artifacts.apis.io/0security/well-known/0security-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/0security-security.txt
- group: agent
  href: https://artifacts.apis.io/0security/well-known/0security-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/0security-well-known.yml
- group: other
  href: https://artifacts.apis.io/0security/hosts/0security-hosts.yml
  title: ''
  type: Hosts
  url: hosts/0security-hosts.yml
- group: other
  href: https://artifacts.apis.io/0security/vendors/0security-vendors.yml
  title: ''
  type: Vendors
  url: vendors/0security-vendors.yml
- group: auth
  title: ''
  type: Security
  url: https://github.com/nanomsg/nng/security/advisories/GHSA-cmhr-c7mj-hgx7
- group: operate
  title: ''
  type: ChangeLog
  url: https://docs.0.security/changelog/
- group: company
  title: ''
  type: Blog
  url: https://0.security/blog/blind-verification/
- group: auth
  href: https://artifacts.apis.io/0security/security/0security-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/0security-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/0security/security/0security-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/0security-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://0.security
- group: docs
  title: ''
  type: Documentation
  url: https://docs.0.security/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://0.security/terms/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://0.security/privacy/
- group: operate
  title: ''
  type: Contact
  url: https://0.security/contact/
created: '2026-12-06'
description: 0security provides AI‑driven security agents that continuously find, prove, and fix software vulnerabilities across any tech stack. The platform runs on‑premise or in the cloud, integrates with any LLM provider, and supports open‑source deployment under MIT/Apache‑2.0. It offers enterprise features such as role‑based access, audit logs, budgeting, and compliance reporting, enabling security teams to prioritize remediation based on business impact.
image: https://0.security/og-site-20261020.png
json_schemas:
- name: Get0SecLabs0SecurityMainDeployComposeDockerComposeYmlRespons
  property_count: 1
  slug: 0security-get0-sec-labs0-security-main-deploy-compose-docker-compose-yml-respons
- name: PatchScimV2Request
  property_count: 1
  slug: 0security-patch-scim-v2-request
jsonld:
- class_count: 2
  name: 0Security Context
  property_count: 2
  slug: 0security-context
layout: provider
modified: '2026-12-06'
name: 0security
nav: Providers
network: true
overview: '0security is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Security, Artificial Intelligence, Open Source, DevOps, and Vulnerability Management.


  The 0security catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  0security''s developer surface includes changelog, engineering blog, documentation, and 17 more developer resources.'
random_paper: 16
rules:
- authorship: generated
  effective_rule_count: 80
  extends:
  - spectral:oas
  name: 0security API Rules
  rule_count: 39
  severity_counts:
    error: 36
    hint: 0
    info: 1
    warn: 2
  slug: 0security-rules
score:
  band: emerging
  composite: 25.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.13
      facet: regulatory
      mean: 15.1
      score: 22.6
      weight: 0.15
    base: 24.55
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 25.68
  coverage:
    artifact_dirs: 19
    catalog_earned: 51.8
    catalog_earned_first_party: 0.0
    catalog_gap: 63.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 17.0
    contract_governance: 22.0
    contract_quality: 22.4
    developer_ergonomics: 11.6
    discoverability: 75.0
    operational_transparency: 23.8
  previous_composite: 25.7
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
    score: 22.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/0security/0security-2026-12-08T090354.png
security:
- kind: domain-security
  name: 0security Domain Security
  slug: 0security-domain-security
  summary_line: TLSv1.3 · DMARC
- kind: vulnerability-disclosure
  name: 0security Vulnerability Disclosure
  slug: 0security-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: 0security
tags:
- Security
- Artificial Intelligence
- Open Source
- DevOps
- Vulnerability Management
website: https://0.security
---
