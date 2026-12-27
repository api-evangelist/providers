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
  band_gated_from: agent-native
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: true
    dynamic_client_registration: true
    error_semantics: derived
    event_surface_described: verified
    idempotency: verified
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: partial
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
    well_known_catalog: true
  schema_version: '0.2'
  score: 53.1
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 19
  human_in_the_loop: 0
  name: Kaizen Agentic Access
  operation_count: 24
  slug: kaizenautomation-com-agentic-access
  summary_line: 24 operations · 19 acting
api_count: 1
apis:
- baseURL: https://api.kaizenautomation.com
  baseurl_source: declared
  description: The Agents API from Kaizen, for agents.
  name: Kaizen Agents API
  slug: kaizenautomation-com-agents-api
- baseURL: https://api.kaizenautomation.com
  baseurl_source: declared
  description: The Authentication API from Kaizen, for authentication.
  name: Kaizen Authentication API
  slug: kaizenautomation-com-authentication-api
- baseURL: https://api.kaizenautomation.com
  baseurl_source: declared
  description: The Browser Sessions API from Kaizen, for browser sessions.
  name: Kaizen Browser Sessions API
  slug: kaizenautomation-com-browser-sessions-api
- baseURL: https://api.kaizenautomation.com
  baseurl_source: declared
  description: The Executions API from Kaizen, for executions.
  name: Kaizen Executions API
  slug: kaizenautomation-com-executions-api
- baseURL: https://api.kaizenautomation.com
  baseurl_source: declared
  description: The Files API from Kaizen, for files.
  name: Kaizen Files API
  slug: kaizenautomation-com-files-api
- baseURL: https://api.kaizenautomation.com
  baseurl_source: declared
  description: The Instructor API from Kaizen, for instructor.
  name: Kaizen Instructor API
  slug: kaizenautomation-com-instructor-api
- baseURL: https://api.kaizenautomation.com
  baseurl_source: declared
  description: The Logins API from Kaizen, for logins.
  name: Kaizen Logins API
  slug: kaizenautomation-com-logins-api
- baseURL: https://api.kaizenautomation.com
  baseurl_source: declared
  description: The Webhooks API from Kaizen, for webhooks.
  name: Kaizen Webhooks API
  slug: kaizenautomation-com-webhooks-api
- baseURL: https://api.kaizenautomation.com
  baseurl_source: declared
  description: The Workflows API from Kaizen, for workflows.
  name: Kaizen Workflows API
  slug: kaizenautomation-com-workflows-api
artifact_total: 20
asyncapis:
- description: ''
  name: Kaizenautomation Com Webhooks
  slug: kaizenautomation-com-webhooks
common:
- group: agent
  href: https://artifacts.apis.io/kaizenautomation-com/agentic-access/kaizenautomation-com-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/kaizenautomation-com-agentic-access.yml
- group: design
  href: https://artifacts.apis.io/kaizenautomation-com/rules/kaizenautomation-com-rules.yml
  title: ''
  type: Spectral
  url: rules/kaizenautomation-com-rules.yml
- group: design
  href: https://artifacts.apis.io/kaizenautomation-com/json-ld/kaizenautomation-com-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/kaizenautomation-com-context.jsonld
- group: design
  href: https://artifacts.apis.io/kaizenautomation-com/vocabulary/kaizenautomation-com-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/kaizenautomation-com-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/kaizenautomation-com/asyncapi/kaizenautomation-com-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/kaizenautomation-com-webhooks.yml
- group: design
  href: https://artifacts.apis.io/kaizenautomation-com/data-model/kaizenautomation-com-data-model.yml
  title: ''
  type: DataModel
  url: data-model/kaizenautomation-com-data-model.yml
- group: design
  href: https://artifacts.apis.io/kaizenautomation-com/conventions/kaizenautomation-com-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/kaizenautomation-com-conventions.yml
- group: design
  href: https://artifacts.apis.io/kaizenautomation-com/conventions/kaizenautomation-com-conventions.yml
  title: ''
  type: Conventions
  url: conventions/kaizenautomation-com-conventions.yml
- group: design
  href: https://artifacts.apis.io/kaizenautomation-com/errors/kaizenautomation-com-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/kaizenautomation-com-problem-types.yml
- group: design
  href: https://artifacts.apis.io/kaizenautomation-com/conformance/kaizenautomation-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/kaizenautomation-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/kaizenautomation-com/llms/kaizenautomation-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/kaizenautomation-com-llms.txt
- group: other
  href: https://artifacts.apis.io/kaizenautomation-com/a2a/kaizenautomation-com-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/kaizenautomation-com-a2a.yml
- group: agent
  href: https://artifacts.apis.io/kaizenautomation-com/well-known/kaizenautomation-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/kaizenautomation-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/kaizenautomation-com/hosts/kaizenautomation-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/kaizenautomation-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/kaizenautomation-com/vendors/kaizenautomation-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/kaizenautomation-com-vendors.yml
- group: auth
  title: ''
  type: TrustCenter
  url: https://trust.kaizenautomation.com/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://app.kaizenautomation.com/terms-of-service
- group: operate
  title: ''
  type: StatusPage
  url: https://status.kaizenautomation.com/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://app.kaizenautomation.com/privacy-policy
- group: company
  title: ''
  type: Blog
  url: https://www.kaizenautomation.com/blog
- group: docs
  title: ''
  type: Documentation
  url: https://docs.kaizenautomation.com/
- group: docs
  title: ''
  type: APIReference
  url: https://docs.kaizenautomation.com/llms.txt
- group: auth
  href: https://artifacts.apis.io/kaizenautomation-com/security/kaizenautomation-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/kaizenautomation-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://kaizenautomation.com
created: '2026-12-17'
description: 'Kaizen is a company surfaced via the API Evangelist harvest backlog (source: vc-portfolio; backed by y-combinator) and added to the network as a stub for full-pipeline profiling.'
json_schemas:
- name: LoginConfiguration
  property_count: 3
  slug: kaizenautomation-com-login-configuration
- name: LoginConfigurationWithSensitiveCredentials
  property_count: 4
  slug: kaizenautomation-com-login-configuration-with-sensitive-credentials
- name: Object_latestAuthentication_lastUsedBy_usedBy_0
  property_count: 22
  slug: kaizenautomation-com-object-latest-authentication-last-used-by-used-by-0
- name: Object_workflowId_workflowName_loginId_63
  property_count: 11
  slug: kaizenautomation-com-object-workflow-id-workflow-name-login-id-63
- name: Union_1
  property_count: 0
  slug: kaizenautomation-com-union-1
- name: Workflow
  property_count: 26
  slug: kaizenautomation-com-workflow
jsonld:
- class_count: 120
  name: Kaizenautomation Com Context
  property_count: 159
  slug: kaizenautomation-com-context
layout: provider
modified: '2026-12-17'
name: Kaizen
nav: Providers
network: true
overview: 'Kaizen publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 9 APIs, including Agents API, Authentication API, Browser Sessions API, and 6 more. Tagged areas include Healthcare Automation, Eligibility Verification, Claim Research, Credentialing, and Patient Intake.


  The Kaizen catalog on APIs.io includes 1 event-driven AsyncAPI specification, 1 JSON-LD context, and 1 Spectral governance ruleset.


  Kaizen''s developer surface includes engineering blog, documentation, API reference, and 21 more developer resources.'
random_paper: 15
rules:
- authorship: generated
  effective_rule_count: 77
  extends:
  - spectral:oas
  name: Kaizen API Rules
  rule_count: 36
  severity_counts:
    error: 28
    hint: 0
    info: 2
    warn: 6
  slug: kaizenautomation-com-rules
score:
  band: developing
  composite: 40.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.14
      facet: regulatory
      mean: 12.1
      score: 19.7
      weight: 0.15
    - against: peer mean
      contribution: 2.07
      facet: upsert
      mean: 7.06
      score: 27.8
      weight: 0.1
    base: 37.04
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 40.26
  coverage:
    artifact_dirs: 22
    catalog_earned: 55.8
    catalog_earned_first_party: 0.0
    catalog_gap: 59.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 23.4
    contract_governance: 22.0
    contract_quality: 68.6
    developer_ergonomics: 18.6
    discoverability: 60.7
    operational_transparency: 21.4
  previous_composite: 40.3
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 9
    mcp: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 19.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 27.8
security:
- kind: domain-security
  name: Kaizen Domain Security
  slug: kaizenautomation-com-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: kaizenautomation-com
tags:
- Healthcare Automation
- Eligibility Verification
- Claim Research
- Credentialing
- Patient Intake
website: https://kaizenautomation.com
---
