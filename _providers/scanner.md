---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - plans
  - authentication
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-ready
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: bearer
    cli: half
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: verified
    event_surface_described: verified
    idempotency: false
    markdown_negotiation: na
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
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 35.9
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 13
  human_in_the_loop: 0
  name: Scanner Agentic Access
  operation_count: 25
  slug: scanner-agentic-access
  summary_line: 25 operations · 13 acting
api_count: 1
apis:
- baseURL: https://app.scanner.dev
  baseurl_source: declared
  description: Run asynchronous or blocking full-text queries over indexed logs.
  name: Scanner Ad Hoc Queries API
  phrasing_intents:
  - id: startQuery
    intent: Start an asynchronous ad hoc query
    question: How do I run a long-running ad hoc query and check its results later?
  - id: getQueryProgress
    intent: Check an ad hoc query's progress
    question: Has my ad hoc query finished yet?
  - id: cancelQuery
    intent: Cancel an ad hoc query
    question: How do I stop an ad hoc query that is taking too long?
  - id: blockingQuery
    intent: Run an ad hoc query synchronously
    question: Can I get ad hoc query results immediately instead of polling?
  phrasing_ops: 4
  slug: scanner-ad-hoc-queries-api
- baseURL: https://app.scanner.dev
  baseurl_source: declared
  description: Create, list, update, and delete streaming detection rules.
  name: Scanner Detection Rules API
  phrasing_intents:
  - id: createDetectionRule
    intent: Create a detection rule
    question: How do I create a rule that runs a query against my logs every few minutes?
  - id: listDetectionRules
    intent: List detection rules
    question: Which detection rules are configured for my tenant?
  - id: getDetectionRule
    intent: Get a detection rule
    question: What query and sinks does a specific detection rule use?
  - id: updateDetectionRule
    intent: Update a detection rule
    question: How do I change the query text of an existing detection rule?
  - id: deleteDetectionRule
    intent: Delete a detection rule
    question: How do I remove a detection rule I no longer need?
  phrasing_ops: 5
  slug: scanner-detection-rules-api
- baseURL: https://app.scanner.dev
  baseurl_source: declared
  description: Manage alert destinations (Slack, Webhook, PagerDuty).
  name: Scanner Event Sinks API
  phrasing_intents:
  - id: createEventSink
    intent: Create an alert event sink
    question: How do I send Scanner alerts to Slack?
  - id: listEventSinks
    intent: List alert event sinks
    question: Which Slack, webhook or PagerDuty alert sinks exist for my tenant?
  - id: getEventSink
    intent: Get an event sink
    question: What type and configuration does one event sink have?
  - id: updateEventSink
    intent: Update an event sink
    question: How do I change the webhook URL on an existing alert sink?
  - id: deleteEventSink
    intent: Delete an event sink
    question: How do I stop alert notifications by removing a sink?
  phrasing_ops: 5
  slug: scanner-event-sinks-api
- baseURL: https://app.scanner.dev
  baseurl_source: declared
  description: List and retrieve searchable indexes for a tenant.
  name: Scanner Indexes API
  phrasing_intents:
  - id: listIndexes
    intent: List searchable indexes
    question: Which indexes can I search in my tenant?
  - id: getIndex
    intent: Get a searchable index
    question: How do I look up one index by id?
  phrasing_ops: 2
  slug: scanner-indexes-api
- baseURL: https://app.scanner.dev
  baseurl_source: declared
  description: Account and query-capacity metrics.
  name: Scanner Info API
  phrasing_intents:
  - id: getQueryCapacity
    intent: Get query capacity metrics for a tenant
    question: How many queries can my tenant run before hitting capacity?
  phrasing_ops: 1
  slug: scanner-info-api
- baseURL: https://app.scanner.dev
  baseurl_source: declared
  description: Upload, manage, and download lookup table files for enrichment.
  name: Scanner Lookup Tables API
  phrasing_intents:
  - id: uploadLookupTableFile
    intent: Upload a lookup table file
    question: How do I upload a CSV file to enrich my logs with custom data?
  - id: listLookupTableFiles
    intent: List lookup table files
    question: Which lookup table files have I uploaded for my tenant?
  - id: getLookupTableFile
    intent: Get a lookup table file's metadata
    question: What metadata is stored for a lookup table file?
  - id: updateLookupTableFile
    intent: Update a lookup table file's description
    question: Can I change the description on a lookup table file?
  - id: deleteLookupTableFile
    intent: Delete a lookup table file
    question: How do I remove a lookup table file I no longer need?
  - id: downloadLookupTableFile
    intent: Download a lookup table file
    question: Can I download the actual contents of a lookup table file?
  - id: previewLookupTableFile
    intent: Preview rows of a lookup table file
    question: Can I see the first few rows of a lookup table before using it?
  - id: replaceLookupTableFileData
    intent: Replace a lookup table file's contents
    question: Can I overwrite the contents of an existing lookup table file?
  phrasing_ops: 8
  slug: scanner-lookup-tables-api
artifact_total: 25
asyncapis:
- description: ''
  name: Scanner Webhooks
  slug: scanner-webhooks
collections:
- collection_type: open
  name: Scanner Ad Hoc Queries API
  slug: open-scanner-ad-hoc-queries-api
- collection_type: open
  name: Scanner Ad Hoc Queries Detection Rules API
  slug: open-scanner-detection-rules-api
- collection_type: open
  name: Scanner Ad Hoc Queries Event Sinks API
  slug: open-scanner-event-sinks-api
- collection_type: open
  name: Scanner Ad Hoc Queries Indexes API
  slug: open-scanner-indexes-api
- collection_type: open
  name: Scanner Ad Hoc Queries Info API
  slug: open-scanner-info-api
- collection_type: open
  name: Scanner Ad Hoc Queries Lookup Tables API
  slug: open-scanner-lookup-tables-api
common:
- group: commercial
  href: https://artifacts.apis.io/scanner/plans/scanner-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/scanner-plans-pricing.yml
- group: start
  title: ''
  type: DeveloperPortal
  url: https://docs.scanner.dev/scanner/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.scanner.dev/scanner/
- group: docs
  title: ''
  type: APIReference
  url: https://docs.scanner.dev/scanner/using-scanner-complete-feature-reference/developer-tools/api
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.scanner.dev/scanner/getting-started/quick-setup-overview
- group: company
  title: ''
  type: Blog
  url: https://scanner.dev/blog
- group: commercial
  title: ''
  type: Pricing
  url: https://scanner.dev/pricing
- group: start
  title: ''
  type: SignUp
  url: https://app.scanner.dev/
- group: start
  title: ''
  type: Login
  url: https://app.scanner.dev/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://scanner.dev/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://scanner.dev/privacy
- group: operate
  title: ''
  type: ChangeLog
  url: https://scanner.dev/changelog
- group: operate
  href: https://artifacts.apis.io/scanner/changelog/scanner-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/scanner-changelog.yml
- group: auth
  href: https://artifacts.apis.io/scanner/authentication/scanner-authentication.yml
  title: ''
  type: Authentication
  url: authentication/scanner-authentication.yml
- group: agent
  href: https://artifacts.apis.io/scanner/mcp/scanner-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/scanner-mcp.yml
- group: agent
  href: https://artifacts.apis.io/scanner/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: build
  href: https://artifacts.apis.io/scanner/cli/scanner-cli.yml
  title: ''
  type: CLI
  url: cli/scanner-cli.yml
- group: build
  href: https://artifacts.apis.io/scanner/packages/scanner-packages.yml
  title: ''
  type: Packages
  url: packages/scanner-packages.yml
- group: design
  href: https://artifacts.apis.io/scanner/conventions/scanner-conventions.yml
  title: ''
  type: Conventions
  url: conventions/scanner-conventions.yml
- group: design
  href: https://artifacts.apis.io/scanner/errors/scanner-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/scanner-problem-types.yml
- group: design
  href: https://artifacts.apis.io/scanner/lifecycle/scanner-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/scanner-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/scanner/data-model/scanner-data-model.yml
  title: ''
  type: DataModel
  url: data-model/scanner-data-model.yml
- group: design
  href: https://artifacts.apis.io/scanner/conformance/scanner-conformance.yml
  title: ''
  type: Conformance
  url: conformance/scanner-conformance.yml
- group: auth
  title: ''
  type: Compliance
  url: https://scanner.dev/trust
- group: design
  href: https://artifacts.apis.io/scanner/asyncapi/scanner-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/scanner-webhooks.yml
- group: other
  href: https://artifacts.apis.io/scanner/overlays/scanner-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/scanner-overlay.yaml
- group: agent
  href: https://artifacts.apis.io/scanner/llms/scanner-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/scanner-llms.txt
- group: agent
  href: https://artifacts.apis.io/scanner/agentic-access/scanner-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/scanner-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/scanner/security/scanner-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/scanner-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/scanner/security/scanner-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/scanner-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://scanner.dev/
- group: commercial
  href: https://artifacts.apis.io/scanner/terms/scanner-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/scanner-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/scanner/privacy/scanner-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/scanner-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/scanner/compliance/scanner-compliance.yml
  title: ''
  type: Attestations
  url: compliance/scanner-compliance.yml
- group: other
  href: https://artifacts.apis.io/scanner/eligibility/scanner-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/scanner-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/scanner/data-license/scanner-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/scanner-data-license.yml
created: '2026-07-17'
description: Scanner is a cloud-native security data platform that indexes security logs directly in Amazon S3 to deliver full-text search across petabytes, continuous streaming threat detection, and programmatic and agent-native access to security data — an alternative to traditional SIEMs and data lakes. Its REST API (v1) covers searchable indexes, detection rules, event sinks, lookup tables, ad hoc queries, and query-capacity info, and it ships a hosted Model Context Protocol (MCP) server plus a detection-rules-as-code CLI (scanner-cli). Authentication is a Scanner API key presented as an HTTP Bearer token; console SSO is brokered by Stytch (Okta, Google Workspace, Microsoft Entra, SCIM). SOC 2 Type II certified and GDPR compliant. Backed by CRV.
finops:
- has_sources: true
  method: derived
  name: Scanner Finops
  primary_unit: 250–500 gb daily log volume
  service_category: ''
  slug: scanner-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/scanner.png
layout: provider
mcp_servers:
- description: Remote MCP server at mcp.your-env-here.scanner.dev over HTTP; 5 tools listed.
  name: Scanner MCP Server
  slug: scanner
modified: '2026-07-21'
name: Scanner
nav: Providers
network: true
overview: 'Scanner publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 6 APIs, including Ad Hoc Queries API, Detection Rules API, Event Sinks API, and 3 more. Tagged areas include Company, Security, SIEM, Log Analytics, and Threat Detection.


  The Scanner catalog on APIs.io includes 1 event-driven AsyncAPI specification and 1 Spectral governance ruleset.


  Scanner''s developer surface includes documentation, API reference, getting-started guide, engineering blog, pricing, signup flow, changelog, and 29 more developer resources.'
plans:
- name: Scanner Plans Pricing
  plan_count: 3
  slug: scanner-plans-pricing
- name: Scanner Price Estimates
  plan_count: 0
  slug: scanner-price-estimates
random_paper: 26
rules:
- authorship: generated
  effective_rule_count: 104
  extends:
  - spectral:oas
  name: Scanner API Rules
  rule_count: 63
  severity_counts:
    error: 55
    hint: 0
    info: 2
    warn: 6
  slug: scanner-rules
score:
  band: developing
  composite: 49.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.87
      facet: regulatory
      mean: 15.1
      score: 20.9
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 49.13
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 49.29
  coverage:
    artifact_dirs: 38
    catalog_earned: 56.5
    catalog_earned_first_party: 12.0
    catalog_gap: 58.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 80.9
    contract_governance: 31.8
    contract_quality: 29.2
    developer_ergonomics: 62.2
    discoverability: 66.1
    operational_transparency: 21.4
  previous_composite: 49.3
  provenance:
    agentic_access: derived
    conformance: first-party
    contracts:
      callable: 100.0
      derived: 6
      marker_coverage: 100.0
      total: 6
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    jurisdictions:
    - jurisdiction: EU
      standard: gdpr
    jurisdictions_satisfied: 1
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 20.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/scanner/scanner-2026-08-17T081732.png
security:
- kind: authentication
  name: Scanner Authentication
  slug: scanner-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: Scanner Domain Security
  slug: scanner-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: trust-center
  name: Scanner Trust Center
  slug: scanner-trust-center
  summary_line: SOC 2 Type II, GDPR
skill_count: 3
skills:
- name: Create and manage a Scanner detection rule
  slug: scanner-manage-detection-rule
  url: https://artifacts.apis.io/scanner/skills/scanner-manage-detection-rule.md
- name: Route Scanner alerts to Slack, PagerDuty, or a webhook
  slug: scanner-route-alerts
  url: https://artifacts.apis.io/scanner/skills/scanner-route-alerts.md
- name: Run a Scanner threat-hunt query
  slug: scanner-threat-hunt-query
  url: https://artifacts.apis.io/scanner/skills/scanner-threat-hunt-query.md
slug: scanner
tags:
- Company
- Security
- SIEM
- Log Analytics
- Threat Detection
- Security Operations
- Observability
- MCP
website: https://scanner.dev/
---
