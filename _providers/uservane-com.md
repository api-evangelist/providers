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
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: bearer
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: derived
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
    protected_resource_metadata: false
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 19.7
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 6
  human_in_the_loop: 0
  name: UserVane Agentic Access
  operation_count: 8
  slug: uservane-com-agentic-access
  summary_line: 8 operations · 6 acting
api_count: 1
apis:
- baseURL: https://api.uservane.com
  baseurl_source: declared
  description: DSAR export and erase (secret key)
  name: UserVane Privacy API
  slug: uservane-com-privacy-api
- baseURL: https://api.uservane.com
  baseurl_source: declared
  description: Publishable-key routes used by browser and agent SDKs
  name: UserVane Public SDK API
  slug: uservane-com-public-sdk-api
- baseURL: https://api.uservane.com
  baseurl_source: declared
  description: Secret-key routes for customer servers only
  name: UserVane Secret SDK API
  slug: uservane-com-secret-sdk-api
artifact_total: 17
common:
- group: other
  href: https://artifacts.apis.io/uservane-com/capabilities/uservane-com-capability-edges.yml
  title: UserVane Business Capability Map
  type: CapabilityMap
  url: capabilities/uservane-com-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/uservane-com/agentic-access/uservane-com-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/uservane-com-agentic-access.yml
- group: design
  href: https://artifacts.apis.io/uservane-com/rules/uservane-com-rules.yml
  title: ''
  type: Spectral
  url: rules/uservane-com-rules.yml
- group: design
  href: https://artifacts.apis.io/uservane-com/json-ld/uservane-com-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/uservane-com-context.jsonld
- group: design
  href: https://artifacts.apis.io/uservane-com/vocabulary/uservane-com-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/uservane-com-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/uservane-com/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/uservane-com/data-model/uservane-com-data-model.yml
  title: ''
  type: DataModel
  url: data-model/uservane-com-data-model.yml
- group: auth
  href: https://artifacts.apis.io/uservane-com/security/uservane-com-vulnerability-disclosure.yml
  title: ''
  type: Security
  url: security/uservane-com-vulnerability-disclosure.yml
- group: design
  href: https://artifacts.apis.io/uservane-com/errors/uservane-com-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/uservane-com-problem-types.yml
- group: design
  href: https://artifacts.apis.io/uservane-com/conformance/uservane-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/uservane-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/uservane-com/llms/uservane-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/uservane-com-llms.txt
- group: auth
  href: https://artifacts.apis.io/uservane-com/well-known/uservane-com-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/uservane-com-security.txt
- group: agent
  href: https://artifacts.apis.io/uservane-com/well-known/uservane-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/uservane-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/uservane-com/hosts/uservane-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/uservane-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/uservane-com/vendors/uservane-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/uservane-com-vendors.yml
- group: build
  href: https://artifacts.apis.io/uservane-com/packages/uservane-com-packages.yml
  title: ''
  type: SDKs
  url: packages/uservane-com-packages.yml
- group: build
  href: https://artifacts.apis.io/uservane-com/packages/uservane-com-packages.yml
  title: ''
  type: Packages
  url: packages/uservane-com-packages.yml
- group: start
  title: ''
  type: Login
  url: https://api.uservane.com/auth/login
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/uservane
- group: auth
  href: https://artifacts.apis.io/uservane-com/authentication/uservane-com-authentication.yml
  title: ''
  type: Authentication
  url: authentication/uservane-com-authentication.yml
- group: auth
  href: https://artifacts.apis.io/uservane-com/security/uservane-com-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/uservane-com-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/uservane-com/security/uservane-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/uservane-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://uservane.com/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.uservane.com/
- group: docs
  title: ''
  type: APIReference
  url: https://api.uservane.com/
- group: company
  title: ''
  type: Blog
  url: https://uservane.com/blog
- group: commercial
  title: ''
  type: TermsOfService
  url: https://uservane.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://uservane.com/privacy
created: '2026-11-27'
description: UserVane provides a modern satisfaction program tailored for AI‑agent workflows. It lets product teams run NPS, CSAT, CES and product‑market‑fit surveys directly within their applications, capturing user sentiment at the moment an AI agent resolves a task. The platform offers real‑time metrics with margins of error, sample sizes and source attribution, ensuring every number is defensible. UserVane integrates with popular AI toolkits such as Vercel‑AI, OpenAI‑Agents and CopilotKit, and supports export of raw data for deeper analysis. Free to start, it scales with paid plans that add advanced features, data export, and enterprise‑grade security.
image: https://uservane.com/og.png
json_schemas:
- name: BootstrapResponse
  property_count: 3
  slug: uservane-com-bootstrap-response
- name: PrivacyEraseResponse
  property_count: 8
  slug: uservane-com-privacy-erase-response
- name: PrivacyExportResponse
  property_count: 4
  slug: uservane-com-privacy-export-response
- name: SdkResponseBody
  property_count: 12
  slug: uservane-com-sdk-response-body
- name: SdkTokensBody
  property_count: 5
  slug: uservane-com-sdk-tokens-body
- name: SdkTokensResponse
  property_count: 3
  slug: uservane-com-sdk-tokens-response
jsonld:
- class_count: 14
  name: Uservane Com Context
  property_count: 48
  slug: uservane-com-context
layout: provider
modified: '2026-11-27'
name: UserVane
nav: Providers
network: true
overview: 'UserVane publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 3 APIs: Privacy API, Public SDK API, and Secret SDK API. Tagged areas include Company, Software-as-a-Service, Surveys, Artificial Intelligence, and Customer Feedback.


  The UserVane catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  UserVane''s developer surface includes authentication, documentation, API reference, engineering blog, and 24 more developer resources.'
random_paper: 37
rules:
- authorship: generated
  effective_rule_count: 99
  extends:
  - spectral:oas
  name: UserVane API Rules
  rule_count: 58
  severity_counts:
    error: 56
    hint: 0
    info: 1
    warn: 1
  slug: uservane-com-rules
score:
  band: developing
  composite: 45.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.06
      facet: regulatory
      mean: 15.1
      score: 28.8
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 43.75
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 45.1
  coverage:
    artifact_dirs: 24
    catalog_earned: 62.8
    catalog_earned_first_party: 0.0
    catalog_gap: 52.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 27.7
    contract_governance: 22.0
    contract_quality: 70.1
    developer_ergonomics: 39.0
    discoverability: 83.9
    operational_transparency: 14.3
  previous_composite: 45.1
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 3
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 28.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
security:
- kind: authentication
  name: UserVane Authentication
  slug: uservane-com-authentication
  summary_line: apiKey/http · 2 schemes
- kind: domain-security
  name: UserVane Domain Security
  slug: uservane-com-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: UserVane Vulnerability Disclosure
  slug: uservane-com-vulnerability-disclosure
  summary_line: security.txt · contact published
skill_count: 2
skills:
- name: uservane-com-mint-and-ack-pending-scores
  slug: uservane-com-mint-and-ack-pending-scores
  url: https://artifacts.apis.io/uservane-com/skills/uservane-com-mint-and-ack-pending-scores.md
- name: uservane-com-survey-response
  slug: uservane-com-survey-response
  url: https://artifacts.apis.io/uservane-com/skills/uservane-com-survey-response.md
slug: uservane-com
tags:
- Company
- Software-as-a-Service
- Surveys
- Artificial Intelligence
- Customer Feedback
website: https://uservane.com/
---
