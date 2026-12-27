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
  band: agent-ready
  dimensions:
    agent_card: false
    agent_skills: partial
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: bearer
    cli: na
    consent_identity: signal
    delegated_identity: false
    dns_aid_index: true
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: verified
    event_surface_described: false
    idempotency: false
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
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 34.6
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 1
  human_in_the_loop: 0
  name: Random IBAN Generator Agentic Access
  operation_count: 8
  slug: generaterandomiban-com-agentic-access
  summary_line: 8 operations · 1 acting
api_count: 1
apis:
- description: Generate and validate structurally valid test IBANs for 91 countries.
  name: Generate Random IBAN API
  slug: generate-random-iban-api
- baseURL: https://generaterandomiban.com/api/v1
  baseurl_source: declared
  description: Supported countries and IBAN formats
  name: Random IBAN Generator Countries API
  slug: generaterandomiban-com-countries-api
- baseURL: https://generaterandomiban.com/api/v1
  baseurl_source: declared
  description: Generate random IBANs
  name: Random IBAN Generator Generation API
  slug: generaterandomiban-com-generation-api
- baseURL: https://generaterandomiban.com/api/v1
  baseurl_source: declared
  description: Service discovery
  name: Random IBAN Generator Service API
  slug: generaterandomiban-com-service-api
- baseURL: https://generaterandomiban.com/api/v1
  baseurl_source: declared
  description: Validate IBANs
  name: Random IBAN Generator Validation API
  slug: generaterandomiban-com-validation-api
artifact_total: 12
common:
- group: agent
  href: https://artifacts.apis.io/generaterandomiban-com/agentic-access/generaterandomiban-com-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/generaterandomiban-com-agentic-access.yml
- group: design
  href: https://artifacts.apis.io/generaterandomiban-com/rules/generaterandomiban-com-rules.yml
  title: ''
  type: Spectral
  url: rules/generaterandomiban-com-rules.yml
- group: design
  href: https://artifacts.apis.io/generaterandomiban-com/json-ld/generaterandomiban-com-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/generaterandomiban-com-context.jsonld
- group: design
  href: https://artifacts.apis.io/generaterandomiban-com/vocabulary/generaterandomiban-com-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/generaterandomiban-com-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/generaterandomiban-com/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/generaterandomiban-com/data-model/generaterandomiban-com-data-model.yml
  title: ''
  type: DataModel
  url: data-model/generaterandomiban-com-data-model.yml
- group: design
  href: https://artifacts.apis.io/generaterandomiban-com/errors/generaterandomiban-com-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/generaterandomiban-com-problem-types.yml
- group: design
  href: https://artifacts.apis.io/generaterandomiban-com/conformance/generaterandomiban-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/generaterandomiban-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/generaterandomiban-com/llms/generaterandomiban-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/generaterandomiban-com-llms.txt
- group: agent
  href: https://artifacts.apis.io/generaterandomiban-com/well-known/generaterandomiban-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/generaterandomiban-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/generaterandomiban-com/hosts/generaterandomiban-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/generaterandomiban-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/generaterandomiban-com/vendors/generaterandomiban-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/generaterandomiban-com-vendors.yml
- group: build
  href: https://artifacts.apis.io/generaterandomiban-com/packages/generaterandomiban-com-packages.yml
  title: ''
  type: SDKs
  url: packages/generaterandomiban-com-packages.yml
- group: build
  href: https://artifacts.apis.io/generaterandomiban-com/packages/generaterandomiban-com-packages.yml
  title: ''
  type: Packages
  url: packages/generaterandomiban-com-packages.yml
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://generaterandomiban.com/en/privacy-policy
- group: company
  title: ''
  type: Blog
  url: https://generaterandomiban.com/en/blog
- group: docs
  title: ''
  type: APIReference
  url: https://generaterandomiban.com/en/apis/docs
- group: auth
  href: https://artifacts.apis.io/generaterandomiban-com/authentication/generaterandomiban-com-authentication.yml
  title: ''
  type: Authentication
  url: authentication/generaterandomiban-com-authentication.yml
- group: auth
  href: https://artifacts.apis.io/generaterandomiban-com/security/generaterandomiban-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/generaterandomiban-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://generaterandomiban.com/
- group: agent
  title: Agent Skills Index
  type: AgentSkills
  url: https://generaterandomiban.com/.well-known/agent-skills/index.json
created: '2026-11-09'
description: Random IBAN Generator provides a simple web tool to generate valid test IBAN numbers for 91 countries. The service creates fake but correctly formatted IBANs with proper length, structure, and MOD‑97 check digits, useful for developers and testers needing realistic data without exposing real bank accounts. Users can copy the generated IBAN with or without spaces, and the site also offers links to related resources such as an IBAN validator and documentation on IBAN formats.
image: https://cdn.generaterandomiban.com/images/og-image.png?v=1791036712
jsonld:
- class_count: 6
  name: Generaterandomiban Com Context
  property_count: 24
  slug: generaterandomiban-com-context
layout: provider
modified: '2026-11-09'
name: Random IBAN Generator
nav: Providers
network: true
overview: 'Random IBAN Generator publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 5 APIs, including Countries API, Generation API, Service API, and 2 more. Tagged areas include Finance, Testing, Utilities, and Open Source.


  The Random IBAN Generator catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Random IBAN Generator''s developer surface includes engineering blog, API reference, authentication, and 18 more developer resources.'
random_paper: 18
rules:
- authorship: generated
  effective_rule_count: 99
  extends:
  - spectral:oas
  name: Random IBAN Generator API Rules
  rule_count: 58
  severity_counts:
    error: 56
    hint: 0
    info: 1
    warn: 1
  slug: generaterandomiban-com-rules
score:
  band: thin
  composite: 33.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.35
      facet: regulatory
      mean: 13.2
      score: 15.5
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 33.66
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 33.29
  coverage:
    artifact_dirs: 23
    catalog_earned: 48.8
    catalog_earned_first_party: 0.0
    catalog_gap: 66.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 8.5
    contract_governance: 22.0
    contract_quality: 63.5
    developer_ergonomics: 29.7
    discoverability: 75.0
    operational_transparency: 0.0
  previous_composite: 33.3
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 4
    mcp: unknown
    skills: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Energy & Utilities
    regime_id: energy_utilities
    score: 15.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/generaterandomiban-com/generaterandomiban-com-2026-12-08T211623.png
security:
- kind: authentication
  name: Random IBAN Generator Authentication
  slug: generaterandomiban-com-authentication
  summary_line: apiKey · 1 scheme
- kind: domain-security
  name: Random IBAN Generator Domain Security
  slug: generaterandomiban-com-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
skill_count: 2
skills:
- name: generaterandomiban-com-generate-ibans
  slug: generaterandomiban-com-generate-ibans
  url: https://artifacts.apis.io/generaterandomiban-com/skills/generaterandomiban-com-generate-ibans.md
- name: generaterandomiban-com-validate-iban
  slug: generaterandomiban-com-validate-iban
  url: https://artifacts.apis.io/generaterandomiban-com/skills/generaterandomiban-com-validate-iban.md
slug: generaterandomiban-com
tags:
- Finance
- Testing
- Utilities
- Open Source
website: https://generaterandomiban.com/
---
