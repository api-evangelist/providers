---
access_model:
  confidence: medium
  gated: none
  gated_source:
  - onboarding
  label: Self-serve signup
  onboarding: self-serve
  pricing: unknown
  public: false
  source:
  - authentication
  - security
  - sandbox
  trial: false
  try_now: false
agent_readiness:
  band: agent-native
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: served
    cli: quarter
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: verified
    event_surface_described: false
    idempotency: verified
    markdown_negotiation: true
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
    rate_limit_signal: verified
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 50.8
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 2
  human_in_the_loop: 0
  name: saka-run Agentic Access
  operation_count: 5
  slug: saka-run-agentic-access
  summary_line: 5 operations · 2 acting
api_count: 1
apis:
- description: Saka Run provides a prospecting API for local business data, documented at the developer portal.
  name: Saka Run API
  slug: saka-run-api
- baseURL: https://saka.run
  baseurl_source: declared
  description: The Account API from saka-run, for account.
  name: saka-run Account API
  slug: saka-run-account-api
- baseURL: https://saka.run
  baseurl_source: declared
  description: The Data API from saka-run, for data.
  name: saka-run Data API
  slug: saka-run-data-api
- baseURL: https://saka.run
  baseurl_source: declared
  description: The Sandbox API from saka-run, for sandbox.
  name: saka-run Sandbox API
  slug: saka-run-sandbox-api
artifact_total: 12
common:
- group: other
  href: https://artifacts.apis.io/saka-run/capabilities/saka-run-capability-edges.yml
  title: saka-run Business Capability Map
  type: CapabilityMap
  url: capabilities/saka-run-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/saka-run/agentic-access/saka-run-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/saka-run-agentic-access.yml
- group: design
  href: https://artifacts.apis.io/saka-run/rules/saka-run-rules.yml
  title: ''
  type: Spectral
  url: rules/saka-run-rules.yml
- group: design
  href: https://artifacts.apis.io/saka-run/json-ld/saka-run-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/saka-run-context.jsonld
- group: design
  href: https://artifacts.apis.io/saka-run/vocabulary/saka-run-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/saka-run-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/saka-run/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/saka-run/data-model/saka-run-data-model.yml
  title: ''
  type: DataModel
  url: data-model/saka-run-data-model.yml
- group: build
  href: https://artifacts.apis.io/saka-run/cli/saka-run-cli.yml
  title: ''
  type: CLI
  url: cli/saka-run-cli.yml
- group: auth
  href: https://artifacts.apis.io/saka-run/authentication/saka-run-authentication.yml
  title: ''
  type: Authentication
  url: authentication/saka-run-authentication.yml
- group: design
  href: https://artifacts.apis.io/saka-run/errors/saka-run-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/saka-run-problem-types.yml
- group: design
  href: https://artifacts.apis.io/saka-run/conformance/saka-run-conformance.yml
  title: ''
  type: Conformance
  url: conformance/saka-run-conformance.yml
- group: agent
  href: https://artifacts.apis.io/saka-run/llms/saka-run-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/saka-run-llms.txt
- group: agent
  href: https://artifacts.apis.io/saka-run/well-known/saka-run-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/saka-run-well-known.yml
- group: other
  href: https://artifacts.apis.io/saka-run/hosts/saka-run-hosts.yml
  title: ''
  type: Hosts
  url: hosts/saka-run-hosts.yml
- group: other
  href: https://artifacts.apis.io/saka-run/vendors/saka-run-vendors.yml
  title: ''
  type: Vendors
  url: vendors/saka-run-vendors.yml
- group: start
  title: ''
  type: Sandbox
  url: https://saka.run/sandbox
- group: auth
  href: https://artifacts.apis.io/saka-run/security/saka-run-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/saka-run-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://saka.run/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://saka.run/developers
- group: docs
  title: ''
  type: Documentation
  url: https://saka.run/docs
- group: docs
  title: ''
  type: APIReference
  url: https://saka.run/docs
- group: start
  title: ''
  type: GettingStarted
  url: https://saka.run/about
- group: operate
  title: ''
  type: Support
  url: https://saka.run/support
- group: company
  title: ''
  type: Blog
  url: https://saka.run/blog/build-an-ai-sdr
- group: commercial
  title: ''
  type: Pricing
  url: https://saka.run/pricing
- group: commercial
  title: ''
  type: TermsOfService
  url: https://saka.run/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://saka.run/privacy
- group: start
  title: ''
  type: SignUp
  url: https://sire-run-inc.getrewardful.com/signup
- group: commercial
  href: https://artifacts.apis.io/saka-run/terms/saka-run-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/saka-run-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/saka-run/privacy/saka-run-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/saka-run-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/saka-run/eligibility/saka-run-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/saka-run-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/saka-run/ai-preferences/saka-run-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/saka-run-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/saka-run/data-license/saka-run-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/saka-run-data-license.yml
coverage:
  checked: '2026-10-30'
  detail: Provider documentation is HTML only and no OpenAPI, AsyncAPI, GraphQL, gRPC or WSDL contracts were found.
  evidence:
  - status: 200
    url: https://saka.run/docs
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-10-30'
description: Saka-run provides local business prospect lists with source references, enabling agencies and freelancers to build targeted outreach lists. The platform offers industry and location based searches, preview of business details, and paid export of records with contact information. It emphasizes data quality, transparent sourcing, and flexible pricing for various business needs, positioning itself as a comprehensive solution for local market intelligence and prospecting.
image: https://saka.run/assets/business-records.png
jsonld:
- class_count: 9
  name: Saka Run Context
  property_count: 68
  slug: saka-run-context
layout: provider
modified: '2026-10-30'
name: saka-run
nav: Providers
network: true
overview: 'saka-run publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 4 APIs, including Account API, Data API, Sandbox API, and 1 more. Tagged areas include Company, Data, Prospecting, Marketing, and Software-as-a-Service.


  The saka-run catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  saka-run''s developer surface includes CLI, authentication, sandbox, documentation, API reference, getting-started guide, support, and 26 more developer resources.'
random_paper: 2
rules:
- authorship: generated
  effective_rule_count: 100
  extends:
  - spectral:oas
  name: saka-run API Rules
  rule_count: 59
  severity_counts:
    error: 53
    hint: 0
    info: 4
    warn: 2
  slug: saka-run-rules
score:
  band: developing
  composite: 52.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.54
      facet: regulatory
      mean: 15.1
      score: 18.7
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 52.73
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 52.56
  coverage:
    artifact_dirs: 34
    catalog_earned: 48.8
    catalog_earned_first_party: 0.0
    catalog_gap: 66.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 51.1
    contract_governance: 22.0
    contract_quality: 66.1
    developer_ergonomics: 78.4
    discoverability: 64.3
    operational_transparency: 9.5
  previous_composite: 52.6
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 3
    mcp: derived
    skills: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 18.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/saka-run/saka-run-2026-11-03T142646.png
security:
- kind: authentication
  name: saka-run Authentication
  slug: saka-run-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: saka-run Domain Security
  slug: saka-run-domain-security
  summary_line: TLSv1.3
skill_count: 3
skills:
- name: balance
  slug: saka-run-balance
  url: https://artifacts.apis.io/saka-run/skills/saka-run-balance.md
- name: purchase
  slug: saka-run-purchase
  url: https://artifacts.apis.io/saka-run/skills/saka-run-purchase.md
- name: quote
  slug: saka-run-quote
  url: https://artifacts.apis.io/saka-run/skills/saka-run-quote.md
slug: saka-run
tags:
- Company
- Data
- Prospecting
- Marketing
- Software-as-a-Service
website: https://saka.run/
---
