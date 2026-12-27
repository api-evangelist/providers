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
    agent_skills: verified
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
  score: 27.2
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 4
  human_in_the_loop: 0
  name: Geckoboard Agentic Access
  operation_count: 5
  slug: geckoboard-agentic-access
  summary_line: 5 operations · 4 acting
api_count: 1
apis:
- description: 'REST API for pushing custom data into Geckoboard for use on dashboards. Supports creating datasets with typed schemas (number, money, percentage, date, datetime, duration, string), appending records, '
  name: Geckoboard Datasets API
  slug: datasets-api
- baseURL: https://api.geckoboard.com
  baseurl_source: declared
  description: Manage dataset schemas and records
  name: Geckoboard Datasets API
  phrasing_intents:
  - id: findOrCreateDataset
    intent: Create or get a dataset
    question: How do I create a dataset with a schema so I can push data into it?
  - id: deleteDataset
    intent: Delete a dataset
    question: How do I delete a dataset I no longer need?
  - id: appendData
    intent: Append rows to a dataset
    question: How do I add new rows to a dataset without deleting the old ones?
  - id: replaceData
    intent: Replace all data in a dataset
    question: How do I overwrite every row in a dataset with new data?
  phrasing_ops: 4
  slug: geckoboard-datasets-api
- baseURL: https://api.geckoboard.com
  baseurl_source: declared
  description: API key verification
  name: Geckoboard Health API
  phrasing_intents:
  - id: ping
    intent: Check that my API key works
    question: Is my Geckoboard API key still valid?
  phrasing_ops: 1
  slug: geckoboard-health-api
artifact_total: 12
collections:
- collection_type: open
  name: Geckoboard Datasets API
  slug: open-geckoboard-datasets-api
- collection_type: open
  name: Geckoboard Datasets Health API
  slug: open-geckoboard-health-api
- collection_type: open
  name: Geckoboard Datasets API
  slug: open-geckoboard
common:
- group: other
  href: https://artifacts.apis.io/geckoboard/capabilities/geckoboard-capability-edges.yml
  title: Geckoboard Business Capability Map
  type: CapabilityMap
  url: capabilities/geckoboard-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/geckoboard/agentic-access/geckoboard-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/geckoboard-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/geckoboard/security/geckoboard-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/geckoboard-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/geckoboard/security/geckoboard-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/geckoboard-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/geckoboard/security/geckoboard-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/geckoboard-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/geckoboard/authentication/geckoboard-authentication.yml
  title: ''
  type: Authentication
  url: authentication/geckoboard-authentication.yml
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/geckoboard
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/geckoboard
- group: company
  title: ''
  type: Website
  url: https://www.geckoboard.com
- group: docs
  title: ''
  type: Documentation
  url: https://developer.geckoboard.com/
- group: commercial
  title: ''
  type: Pricing
  url: https://www.geckoboard.com/pricing/
- group: start
  title: ''
  type: Signup
  url: https://app.geckoboard.com/signup
- group: operate
  title: ''
  type: Support
  url: https://support.geckoboard.com
- group: operate
  title: ''
  type: StatusPage
  url: https://status.geckoboard.com
- group: company
  title: ''
  type: Blog
  url: https://www.geckoboard.com/blog/rss/
- group: other
  href: https://artifacts.apis.io/geckoboard/compliance/geckoboard-compliance.yml
  title: ''
  type: Attestations
  url: compliance/geckoboard-compliance.yml
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/geckoboard/bugsnag-cli
created: '2026-05-11'
description: Geckoboard is a cloud dashboard service that lets teams build TV-ready, real-time business dashboards from spreadsheets, databases, and 90+ pre-built integrations (Salesforce, HubSpot, Stripe, Zendesk, Google Analytics, etc.). The Geckoboard Datasets API lets developers push their own data into Geckoboard by defining a schema and appending or replacing records, which can then power any dashboard visualization. The API is HTTPS-only and authenticates with HTTP Basic auth using a Geckoboard API key as the username.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/geckoboard.png
layout: provider
modified: '2026-05-11'
name: Geckoboard
nav: Providers
network: true
overview: 'Geckoboard publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 3 APIs, including Datasets API, Health API, and 1 more. Tagged areas include Dashboards, Data Visualization, Business Intelligence, KPI Tracking, and Real-Time Reporting.


  The Geckoboard catalog on APIs.io includes 1 Spectral governance ruleset.


  Geckoboard''s developer surface includes authentication, documentation, pricing, signup flow, support, engineering blog, and 11 more developer resources.'
random_paper: 1
rules:
- authorship: generated
  effective_rule_count: 93
  extends:
  - spectral:oas
  name: Geckoboard API Rules
  rule_count: 52
  severity_counts:
    error: 49
    hint: 0
    info: 2
    warn: 1
  slug: geckoboard-rules
score:
  band: thin
  composite: 38.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.26
      facet: regulatory
      mean: 15.1
      score: 23.5
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 37.6
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 38.15
  coverage:
    artifact_dirs: 16
    catalog_earned: 41.5
    catalog_earned_first_party: 0.0
    catalog_gap: 73.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 29.8
    contract_governance: 13.6
    contract_quality: 56.0
    developer_ergonomics: 28.4
    discoverability: 66.1
    operational_transparency: 28.6
  previous_composite: 38.2
  provenance:
    agentic_access: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 2
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 23.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/geckoboard/geckoboard-2026-06-20T181707.png
security:
- kind: authentication
  name: Geckoboard Authentication
  slug: geckoboard-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: Geckoboard Domain Security
  slug: geckoboard-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Geckoboard Vulnerability Disclosure
  slug: geckoboard-vulnerability-disclosure
  summary_line: no policy recorded
- kind: trust-center
  name: Geckoboard Trust Center
  slug: geckoboard-trust-center
  summary_line: PCI DSS, GDPR
slug: geckoboard
tags:
- Dashboards
- Data Visualization
- Business Intelligence
- KPI Tracking
- Real-Time Reporting
- TV Dashboards
website: https://www.geckoboard.com
---
