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
    agent_skills: false
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: bearer
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: verified
    event_surface_described: false
    idempotency: verified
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
    protected_resource_metadata: false
    rate_limit_signal: verified
    ratelimit_headers_declared: full
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 38.2
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 3
  human_in_the_loop: 0
  name: Covera Agentic Access
  operation_count: 7
  slug: covera-agentic-access
  summary_line: 7 operations · 3 acting
api_count: 1
apis:
- baseURL: https://api.covera-agents.com/v1
  baseurl_source: declared
  description: Covera's public API providing AI tools for insurance agents.
  name: Covera API
  slug: covera-api
artifact_total: 13
common:
- group: agent
  href: https://artifacts.apis.io/covera/agentic-access/covera-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/covera-agentic-access.yml
- group: design
  href: https://artifacts.apis.io/covera/rules/covera-rules.yml
  title: ''
  type: Spectral
  url: rules/covera-rules.yml
- group: design
  href: https://artifacts.apis.io/covera/json-ld/covera-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/covera-context.jsonld
- group: design
  href: https://artifacts.apis.io/covera/vocabulary/covera-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/covera-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/covera/data-model/covera-data-model.yml
  title: ''
  type: DataModel
  url: data-model/covera-data-model.yml
- group: design
  href: https://artifacts.apis.io/covera/conventions/covera-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/covera-conventions.yml
- group: design
  href: https://artifacts.apis.io/covera/conventions/covera-conventions.yml
  title: ''
  type: Conventions
  url: conventions/covera-conventions.yml
- group: auth
  href: https://artifacts.apis.io/covera/security/covera-vulnerability-disclosure.yml
  title: ''
  type: Security
  url: security/covera-vulnerability-disclosure.yml
- group: design
  href: https://artifacts.apis.io/covera/errors/covera-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/covera-problem-types.yml
- group: design
  href: https://artifacts.apis.io/covera/conformance/covera-conformance.yml
  title: ''
  type: Conformance
  url: conformance/covera-conformance.yml
- group: agent
  href: https://artifacts.apis.io/covera/llms/covera-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/covera-llms.txt
- group: auth
  href: https://artifacts.apis.io/covera/well-known/covera-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/covera-security.txt
- group: agent
  href: https://artifacts.apis.io/covera/well-known/covera-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/covera-well-known.yml
- group: other
  href: https://artifacts.apis.io/covera/hosts/covera-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/covera-hosts.yml
- group: other
  href: https://artifacts.apis.io/covera/vendors/covera-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/covera-vendors.yml
- group: build
  href: https://artifacts.apis.io/covera/packages/covera-packages.yml
  title: ''
  type: SDKs
  url: packages/covera-packages.yml
- group: build
  href: https://artifacts.apis.io/covera/packages/covera-packages.yml
  title: ''
  type: Packages
  url: packages/covera-packages.yml
- group: start
  title: ''
  type: SignUp
  url: https://app.covera-agents.com/signup
- group: auth
  href: https://artifacts.apis.io/covera/authentication/covera-authentication.yml
  title: ''
  type: Authentication
  url: authentication/covera-authentication.yml
- group: auth
  href: https://artifacts.apis.io/covera/security/covera-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/covera-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/covera/security/covera-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/covera-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.covera-agents.com
- group: company
  title: ''
  type: Blog
  url: https://www.covera-agents.com/blog
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.covera-agents.com/privacy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.covera-agents.com/legal
created: '2026-12-14'
description: Covera provides AI-powered tools for insurance agents and brokers, automating data collection, quote comparison, renewal timelines, and workflow management across carrier portals. The platform offers free calculators, integration with major insurers, and a secure workspace to streamline sales and compliance, while ensuring data is hosted in the US and never used to train models. Backed by Y Combinator, Covera aims to reduce administrative overhead and boost productivity for independent agencies.
image: https://www.covera-agents.com/en/opengraph-image?f283311ff9ee267e
json_schemas:
- name: File
  property_count: 7
  slug: covera-file
- name: FileUpload
  property_count: 2
  slug: covera-file-upload
- name: Me
  property_count: 6
  slug: covera-me
- name: QuoteRequestCreate
  property_count: 7
  slug: covera-quote-request-create
- name: QuoteRequestList
  property_count: 4
  slug: covera-quote-request-list
- name: QuoteRequest
  property_count: 13
  slug: covera-quote-request
jsonld:
- class_count: 23
  name: Covera Context
  property_count: 73
  slug: covera-context
layout: provider
modified: '2026-12-14'
name: Covera
nav: Providers
network: true
overview: 'Covera is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Artificial Intelligence, Insurance, Agents, Automation, and Software-as-a-Service.


  The Covera catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Covera''s developer surface includes signup flow, authentication, engineering blog, and 22 more developer resources.'
random_paper: 0
rules:
- authorship: generated
  effective_rule_count: 98
  extends:
  - spectral:oas
  name: Covera API Rules
  rule_count: 57
  severity_counts:
    error: 52
    hint: 0
    info: 2
    warn: 3
  slug: covera-rules
score:
  band: developing
  composite: 39.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.66
      facet: regulatory
      mean: 16.6
      score: 27.7
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 38.49
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 39.45
  coverage:
    artifact_dirs: 21
    catalog_earned: 53.8
    catalog_earned_first_party: 0.0
    catalog_gap: 61.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 24.0
  facets:
    access_clarity: 27.7
    contract_governance: 35.6
    contract_quality: 59.5
    developer_ergonomics: 20.9
    discoverability: 83.9
    operational_transparency: 9.5
  previous_composite: 15.5
  provenance:
    agentic_access: derived
    conformance: first-party
    mcp: derived
  regulatory:
    applies: true
    jurisdictions:
    - jurisdiction: EU
      standard: gdpr
    jurisdictions_satisfied: 1
    matched_via: tags
    regime: Insurance
    regime_id: insurance
    score: 27.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: rising
  upsert:
    applies: true
    score: 0.0
security:
- kind: authentication
  name: Covera Authentication
  slug: covera-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: Covera Domain Security
  slug: covera-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
- kind: vulnerability-disclosure
  name: Covera Vulnerability Disclosure
  slug: covera-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: covera
tags:
- Artificial Intelligence
- Insurance
- Agents
- Automation
- Software-as-a-Service
website: https://www.covera-agents.com
---
