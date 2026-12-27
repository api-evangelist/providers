---
access_model:
  confidence: medium
  gated: none
  gated_source:
  - onboarding
  label: Freemium · Self-serve signup
  onboarding: self-serve
  pricing: freemium
  public: false
  source:
  - plans
  - authentication
  - security
  trial: false
  try_now: true
agent_readiness:
  band: agent-ready
  dimensions:
    agent_card: false
    agent_skills: verified
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: false
    event_surface_described: false
    idempotency: false
    markdown_negotiation: true
    mcp_registry_listing: na
    mcp_server: documented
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
    rate_limit_signal: derived
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: served
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 34.9
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 4
  human_in_the_loop: 0
  name: Google Cloud Chronicle Agentic Access
  operation_count: 9
  slug: google-cloud-chronicle-agentic-access
  summary_line: 9 operations · 4 acting
api_count: 1
apis:
- description: Google-managed remote MCP server for Google SecOps (Chronicle) exposing 74 tools for cases, alerts, rules, feeds, parsers, UDM search, data tables and investigations; OAuth via Google Application Defa
  name: Google SecOps Remote MCP Server
  slug: google-secops-remote-mcp-server
- baseURL: https://chronicle.googleapis.com
  baseurl_source: declared
  description: Operations for managing security alerts
  name: Google Cloud Chronicle Alerts API
  phrasing_intents:
  - id: listAlerts
    intent: List security alerts in Chronicle
    question: What security alerts have been raised in my Chronicle instance?
  phrasing_ops: 1
  slug: google-cloud-chronicle-alerts-api
- baseURL: https://chronicle.googleapis.com
  baseurl_source: declared
  description: Operations for managing data ingestion feeds
  name: Google Cloud Chronicle Feeds API
  phrasing_intents:
  - id: listFeeds
    intent: List Chronicle data ingestion feeds
    question: Which data ingestion feeds exist in my Chronicle instance?
  - id: createFeed
    intent: Create a Chronicle data ingestion feed
    question: How do I start ingesting data into Chronicle from a new source?
  phrasing_ops: 2
  slug: google-cloud-chronicle-feeds-api
- baseURL: https://chronicle.googleapis.com
  baseurl_source: declared
  description: Operations for managing reference lists
  name: Google Cloud Chronicle ReferenceLists API
  phrasing_intents:
  - id: listReferenceLists
    intent: List reference lists in a Chronicle instance
    question: Which reference lists are available in my Chronicle instance?
  phrasing_ops: 1
  slug: google-cloud-chronicle-referencelists-api
- baseURL: https://chronicle.googleapis.com
  baseurl_source: declared
  description: Operations for managing detection rules
  name: Google Cloud Chronicle Rules API
  phrasing_intents:
  - id: listRules
    intent: List detection rules in a Chronicle instance
    question: Which detection rules are configured in my Chronicle instance?
  - id: createRule
    intent: Create a detection rule
    question: How do I add a new YARA-L 2.0 detection rule to Chronicle?
  - id: getRule
    intent: Get a detection rule
    question: How do I read the text of one detection rule?
  - id: updateRule
    intent: Update a detection rule
    question: How do I change the text of an existing detection rule?
  - id: deleteRule
    intent: Delete a detection rule
    question: How do I remove a detection rule I no longer need?
  phrasing_ops: 5
  slug: google-cloud-chronicle-rules-api
artifact_total: 27
collections:
- collection_type: postman
  name: Google Cloud Chronicle Alerts API
  slug: postman-google-cloud-chronicle-alerts-api
- collection_type: postman
  name: Google Cloud Chronicle Alerts Feeds API
  slug: postman-google-cloud-chronicle-feeds-api
- collection_type: postman
  name: Google Cloud Chronicle Alerts ReferenceLists API
  slug: postman-google-cloud-chronicle-referencelists-api
- collection_type: postman
  name: Google Cloud Chronicle Alerts Rules API
  slug: postman-google-cloud-chronicle-rules-api
- collection_type: open
  name: Google Cloud Chronicle API
  slug: open-chronicle-api
- collection_type: open
  name: Google Cloud Chronicle Alerts API
  slug: open-google-cloud-chronicle-alerts-api
- collection_type: open
  name: Google Cloud Chronicle Alerts Feeds API
  slug: open-google-cloud-chronicle-feeds-api
- collection_type: open
  name: Google Cloud Chronicle Alerts ReferenceLists API
  slug: open-google-cloud-chronicle-referencelists-api
- collection_type: open
  name: Google Cloud Chronicle Alerts Rules API
  slug: open-google-cloud-chronicle-rules-api
common:
- group: auth
  title: ''
  type: Security
  url: https://accounts.google.com/ServiceLogin?hl=en-US&continue=https://myaccount.google.com/intro/security
- group: start
  title: ''
  type: Sandbox
  url: https://play.google.com/console/about/
- group: start
  title: ''
  type: Login
  url: https://accounts.google.com/v3/signin/identifier?continue=https://docs.google.com/&emr=1&followup=https://docs.google.com/&osid=1&passive=1209600&flowName=GlifWebSignIn&flowEntry=ServiceLogin&dsh=S-469134422:1794446615117389
- group: design
  href: https://artifacts.apis.io/google-cloud-chronicle/rules/google-cloud-chronicle-rules.yml
  title: ''
  type: Spectral
  url: rules/google-cloud-chronicle-rules.yml
- group: design
  href: https://artifacts.apis.io/google-cloud-chronicle/rules/google-cloud-chronicle-jsonschema-spectral-rules.yml
  title: ''
  type: Spectral
  url: rules/google-cloud-chronicle-jsonschema-spectral-rules.yml
- group: design
  href: https://artifacts.apis.io/google-cloud-chronicle/vocabulary/google-cloud-chronicle-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/google-cloud-chronicle-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/google-cloud-chronicle/data-model/google-cloud-chronicle-data-model.yml
  title: ''
  type: DataModel
  url: data-model/google-cloud-chronicle-data-model.yml
- group: operate
  href: https://artifacts.apis.io/google-cloud-chronicle/changelog/google-cloud-chronicle-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/google-cloud-chronicle-changelog.yml
- group: design
  href: https://artifacts.apis.io/google-cloud-chronicle/conformance/google-cloud-chronicle-conformance.yml
  title: ''
  type: Conformance
  url: conformance/google-cloud-chronicle-conformance.yml
- group: agent
  href: https://artifacts.apis.io/google-cloud-chronicle/llms/google-cloud-chronicle-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/google-cloud-chronicle-llms.txt
- group: build
  href: https://artifacts.apis.io/google-cloud-chronicle/mcp/google-cloud-chronicle-tool-crosswalk.yml
  title: ''
  type: ToolCrosswalk
  url: mcp/google-cloud-chronicle-tool-crosswalk.yml
- group: auth
  href: https://artifacts.apis.io/google-cloud-chronicle/well-known/google-cloud-chronicle-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/google-cloud-chronicle-security.txt
- group: agent
  href: https://artifacts.apis.io/google-cloud-chronicle/well-known/google-cloud-chronicle-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/google-cloud-chronicle-well-known.yml
- group: other
  href: https://artifacts.apis.io/google-cloud-chronicle/hosts/google-cloud-chronicle-hosts.yml
  title: ''
  type: Hosts
  url: hosts/google-cloud-chronicle-hosts.yml
- group: build
  href: https://artifacts.apis.io/google-cloud-chronicle/packages/google-cloud-chronicle-packages.yml
  title: ''
  type: SDKs
  url: packages/google-cloud-chronicle-packages.yml
- group: build
  href: https://artifacts.apis.io/google-cloud-chronicle/packages/google-cloud-chronicle-packages.yml
  title: ''
  type: Packages
  url: packages/google-cloud-chronicle-packages.yml
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.cloud.google.com/chronicle/docs/yara-l/getting-started
- group: commercial
  href: https://artifacts.apis.io/google-cloud-chronicle/plans/google-cloud-chronicle-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/google-cloud-chronicle-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/google-cloud-chronicle/rate-limits/google-cloud-chronicle-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/google-cloud-chronicle-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/google-cloud-chronicle/finops/google-cloud-chronicle-finops.yml
  title: ''
  type: FinOps
  url: finops/google-cloud-chronicle-finops.yml
- group: other
  href: https://artifacts.apis.io/google-cloud-chronicle/capabilities/google-cloud-chronicle-capability-edges.yml
  title: Google Cloud Chronicle Business Capability Map
  type: CapabilityMap
  url: capabilities/google-cloud-chronicle-capability-edges.yml
- group: company
  title: ''
  type: Website
  url: https://www.google.com/
- group: build
  title: ''
  type: PostmanWorkspace
  url: https://www.postman.com/kinlaneapi/google-cloud-chronicle/overview
- group: agent
  href: https://artifacts.apis.io/google-cloud-chronicle/agentic-access/google-cloud-chronicle-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/google-cloud-chronicle-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/google-cloud-chronicle/security/google-cloud-chronicle-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/google-cloud-chronicle-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/google-cloud-chronicle/security/google-cloud-chronicle-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/google-cloud-chronicle-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/google-cloud-chronicle/authentication/google-cloud-chronicle-authentication.yml
  title: ''
  type: Authentication
  url: authentication/google-cloud-chronicle-authentication.yml
- group: auth
  href: https://artifacts.apis.io/google-cloud-chronicle/scopes/google-cloud-chronicle-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/google-cloud-chronicle-scopes.yml
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/chronicle
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/chroniclesec
- group: start
  title: ''
  type: Portal
  url: https://cloud.google.com/chronicle
- group: docs
  title: ''
  type: Documentation
  url: https://cloud.google.com/chronicle/docs
- group: auth
  title: ''
  type: Authentication
  url: https://cloud.google.com/chronicle/docs/reference/rest#authentication
- group: commercial
  title: ''
  type: Pricing
  url: https://cloud.google.com/chronicle/pricing
- group: commercial
  title: ''
  type: TermsOfService
  url: https://cloud.google.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://policies.google.com/privacy
- group: operate
  title: ''
  type: StatusPage
  url: https://status.cloud.google.com
- group: operate
  title: ''
  type: Support
  url: https://cloud.google.com/chronicle/docs/support
- group: design
  href: https://artifacts.apis.io/google-cloud-chronicle/json-ld/google-cloud-chronicle-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/google-cloud-chronicle-context.jsonld
- group: build
  title: ''
  type: Integrations
  url: https://cloud.google.com/marketplace
- group: commercial
  href: https://artifacts.apis.io/google-cloud-chronicle/terms/google-cloud-chronicle-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/google-cloud-chronicle-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/google-cloud-chronicle/eligibility/google-cloud-chronicle-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/google-cloud-chronicle-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/google-cloud-chronicle/data-license/google-cloud-chronicle-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/google-cloud-chronicle-data-license.yml
created: '2026-03-13'
description: Google Cloud Chronicle is a cloud-native security information and event management (SIEM) platform that enables enterprises to store, search, and analyze massive volumes of security telemetry data. Built on Google infrastructure, Chronicle provides sub-second search across petabytes of security data, threat detection using rules and intelligence, and investigation tools for security operations teams.
finops:
- has_sources: false
  method: generated
  name: Google Cloud Chronicle Finops
  primary_unit: request
  service_category: API
  slug: google-cloud-chronicle-finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/google-cloud-chronicle.png
json_schemas:
- name: Google Cloud Chronicle UDM Event
  property_count: 7
  slug: google-cloud-chronicle-event
jsonld:
- class_count: 0
  name: Google Cloud Chronicle Context
  property_count: 4
  slug: google-cloud-chronicle-context
layout: provider
mcp_servers:
- description: Remote MCP server at chronicle.us.rep.googleapis.com requiring OAuth; 74 tools listed.
  name: Google SecOps (Chronicle) MCP servers
  slug: google-secops-chronicle-mcp-servers
modified: '2026-05-19'
name: Google Cloud Chronicle
nav: Providers
network: true
overview: 'Google Cloud Chronicle publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 5 APIs, including Alerts API, Feeds API, ReferenceLists API, and 2 more. Tagged areas include Incident Response, Log Management, Security Analytics, Security Operations, and SIEM.


  The Google Cloud Chronicle catalog on APIs.io includes 1 JSON-LD context and 2 Spectral governance rulesets.


  Google Cloud Chronicle''s developer surface includes sandbox, changelog, getting-started guide, authentication, developer portal, documentation, pricing, and 36 more developer resources.'
plans:
- name: Google Cloud Chronicle Plans Pricing
  plan_count: 3
  slug: google-cloud-chronicle-plans-pricing
random_paper: 13
rate_limits:
- limit_count: 5
  name: Google Cloud Chronicle Rate Limits
  slug: google-cloud-chronicle-rate-limits
rules:
- authorship: generated
  effective_rule_count: 6
  extends: []
  name: Google Cloud Chronicle — jsonschema rules
  rule_count: 6
  severity_counts:
    error: 0
    hint: 0
    info: 2
    warn: 4
  slug: google-cloud-chronicle-jsonschema-spectral-rules
- authorship: generated
  effective_rule_count: 102
  extends:
  - spectral:oas
  name: Google Cloud Chronicle API Rules
  rule_count: 61
  severity_counts:
    error: 59
    hint: 0
    info: 1
    warn: 1
  slug: google-cloud-chronicle-rules
scopes:
- name: Google Cloud Chronicle Scopes
  scope_count: 1
  slug: google-cloud-chronicle-scopes
  summary_line: 1 scope · authorizationCode
score:
  band: strong
  composite: 57.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 3.93
      facet: regulatory
      mean: 15.1
      score: 41.3
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 54.23
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 57.45
  coverage:
    artifact_dirs: 37
    catalog_earned: 59.2
    catalog_earned_first_party: 0.0
    catalog_gap: 55.9
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 42.6
    contract_governance: 22.0
    contract_quality: 63.0
    developer_ergonomics: 61.6
    discoverability: 85.0
    operational_transparency: 50.0
  previous_composite: 57.5
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 4
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 41.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/google-cloud-chronicle/google-cloud-chronicle-2026-06-20T182100.png
security:
- kind: authentication
  name: Google Cloud Chronicle Authentication
  slug: google-cloud-chronicle-authentication
  summary_line: oauth2 · 1 scheme
- kind: domain-security
  name: Google Cloud Chronicle Domain Security
  slug: google-cloud-chronicle-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Google Cloud Chronicle Vulnerability Disclosure
  slug: google-cloud-chronicle-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: google-cloud-chronicle
tags:
- Incident Response
- Log Management
- Security Analytics
- Security Operations
- SIEM
- Threat Detection
website: https://www.google.com/
---
