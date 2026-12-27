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
  dimensions:
    agent_card: false
    agent_skills: partial
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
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
    operation_distinctiveness: na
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
  score: 31.1
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 1
  human_in_the_loop: 0
  name: Expensify Agentic Access
  operation_count: 1
  slug: expensify-agentic-access
  summary_line: 1 operation · 1 acting
api_count: 1
apis:
- description: REST-style API for exporting expense reports, creating and updating policies, managing employees, and integrating Expensify data with accounting and HR systems. Authentication uses partnerUserID and p
  name: Expensify Integration Server API
  slug: integration-server
- baseURL: https://integrations.expensify.com/Integration-Server/ExpensifyIntegrations
  baseurl_source: declared
  description: The Integrations API from Expensify — 1 operation(s) for integrations.
  name: Expensify Integrations API
  phrasing_intents:
  - id: submitJob
    intent: Submit an integration job
    question: How do I send a reconciliation or file upload job to Expensify?
  phrasing_ops: 1
  slug: expensify-integrations-api
artifact_total: 7
collections:
- collection_type: open
  name: Expensify Integration Server Integrations API
  slug: open-expensify-integrations-api
- collection_type: open
  name: Expensify Integration Server API
  slug: open-expensify
common:
- group: agent
  href: https://artifacts.apis.io/expensify/agentic-access/expensify-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/expensify-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/expensify/security/expensify-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/expensify-domain-security.yml
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/Expensify
- group: company
  title: ''
  type: Website
  url: https://www.expensify.com
- group: docs
  title: ''
  type: Documentation
  url: https://integrations.expensify.com/Integration-Server/doc/
- group: operate
  title: ''
  type: Help Center
  url: https://help.expensify.com
- group: start
  title: ''
  type: Signup
  url: https://www.expensify.com/signup
- group: commercial
  title: ''
  type: Pricing
  url: https://www.expensify.com/pricing
- group: operate
  title: ''
  type: Support
  url: https://help.expensify.com
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/expensify
- group: company
  title: ''
  type: Blog
  url: https://use.expensify.com/blog?format=rss
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/expensify/expensify-plugin
created: '2026-05-11'
description: Expensify is an expense management platform that automates receipt scanning, expense reporting, reimbursement, corporate card reconciliation, bill pay, invoicing, and travel booking for individuals, small businesses, and enterprises. The Expensify Integration Server API enables programmatic export of expense data, creation and update of policies and employees, and bidirectional data flow with accounting and HR systems. Authentication uses partnerUserID and partnerUserSecret credentials passed in a requestJobDescription JSON payload on every request.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/expensify.png
layout: provider
modified: '2026-05-11'
name: Expensify
nav: Providers
network: true
overview: 'Expensify publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 2 APIs, including Integrations API, and 1 more. Tagged areas include Expense Management, Expense Reporting, Receipt-Scanning, Corporate Cards, and Bill Pay.


  The Expensify catalog on APIs.io includes 1 Spectral governance ruleset.


  Expensify''s developer surface includes documentation, signup flow, pricing, support, engineering blog, and 7 more developer resources.'
random_paper: 27
rules:
- authorship: generated
  effective_rule_count: 85
  extends:
  - spectral:oas
  name: Expensify API Rules
  rule_count: 44
  severity_counts:
    error: 42
    hint: 0
    info: 1
    warn: 1
  slug: expensify-rules
score:
  band: thin
  composite: 30.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -2.31
      facet: regulatory
      mean: 19.5
      score: 4.1
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 33.35
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 30.34
  coverage:
    artifact_dirs: 13
    catalog_earned: 41.5
    catalog_earned_first_party: 0.0
    catalog_gap: 73.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 19.1
    contract_governance: 13.6
    contract_quality: 55.3
    developer_ergonomics: 34.2
    discoverability: 66.1
    operational_transparency: 4.8
  previous_composite: 30.3
  provenance:
    agentic_access: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 1
  regulatory:
    applies: true
    matched_via: tags
    regime: Payments
    regime_id: payments
    score: 4.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/expensify/expensify-2026-06-20T180939.png
security:
- kind: domain-security
  name: Expensify Domain Security
  slug: expensify-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: expensify
tags:
- Expense Management
- Expense Reporting
- Receipt-Scanning
- Corporate Cards
- Bill Pay
- Reimbursement
- Accounting Integration
- Accounting
website: https://www.expensify.com
---
