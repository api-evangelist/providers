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
  band: agent-aware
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
    error_semantics: derived
    event_surface_described: false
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
    pagination_ratio: false
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: derived
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 23.9
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 1
  human_in_the_loop: 0
  name: Apifuse Agentic Access
  operation_count: 7
  slug: apifuse-agentic-access
  summary_line: 7 operations · 1 acting
api_count: 5
apis:
- baseURL: https://api.apifuse.io
  baseurl_source: declared
  description: Integration usage analytics and monitoring.
  name: Apifuse Analytics API
  slug: apifuse-analytics-api
- baseURL: https://api.apifuse.io
  baseurl_source: declared
  description: Available connectors and their configurations.
  name: Apifuse Connectors API
  slug: apifuse-connectors-api
- baseURL: https://api.apifuse.io
  baseurl_source: declared
  description: Manage and configure embedded integrations.
  name: Apifuse Integrations API
  slug: apifuse-integrations-api
- baseURL: https://api.apifuse.io
  baseurl_source: declared
  description: User authentication and management.
  name: Apifuse Users API
  slug: apifuse-users-api
- baseURL: https://api.apifuse.io
  baseurl_source: declared
  description: Create and manage integration workflows.
  name: Apifuse Workflows API
  slug: apifuse-workflows-api
artifact_total: 57
collections:
- collection_type: postman
  name: Apifuse Analytics API
  slug: postman-apifuse-analytics-api
- collection_type: postman
  name: Apifuse Analytics Connectors API
  slug: postman-apifuse-connectors-api
- collection_type: postman
  name: Apifuse Analytics Integrations API
  slug: postman-apifuse-integrations-api
- collection_type: postman
  name: Apifuse Analytics Users API
  slug: postman-apifuse-users-api
- collection_type: postman
  name: Apifuse Analytics Workflows API
  slug: postman-apifuse-workflows-api
- collection_type: open
  name: Apifuse Analytics API
  slug: open-apifuse-analytics-api
- collection_type: open
  name: Apifuse Analytics Connectors API
  slug: open-apifuse-connectors-api
- collection_type: open
  name: Apifuse Analytics Integrations API
  slug: open-apifuse-integrations-api
- collection_type: open
  name: Apifuse Analytics Users API
  slug: open-apifuse-users-api
- collection_type: open
  name: Apifuse Analytics Workflows API
  slug: open-apifuse-workflows-api
common:
- group: commercial
  href: https://artifacts.apis.io/apifuse/plans/apifuse-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/apifuse-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/apifuse/rate-limits/apifuse-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/apifuse-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/apifuse/finops/apifuse-finops.yml
  title: ''
  type: FinOps
  url: finops/apifuse-finops.yml
- group: build
  title: ''
  type: PostmanWorkspace
  url: https://www.postman.com/kinlaneapi/apifuse/overview
- group: agent
  href: https://artifacts.apis.io/apifuse/agentic-access/apifuse-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/apifuse-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/apifuse/security/apifuse-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/apifuse-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/apifuse/authentication/apifuse-authentication.yml
  title: ''
  type: Authentication
  url: authentication/apifuse-authentication.yml
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/api-fuse
- group: company
  title: ''
  type: Website
  url: https://apifuse.io/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.apifuse.io/
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.apifuse.io/getting-started
- group: commercial
  title: ''
  type: Pricing
  url: https://apifuse.io/pricing
- group: company
  title: ''
  type: Blog
  url: https://apifuse.io/blog
- group: start
  title: ''
  type: Signup
  url: https://app.apifuse.io/register
- group: start
  title: ''
  type: Login
  url: https://app.apifuse.io/login
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/apifuse
- group: build
  title: ''
  type: Integrations
  url: https://apifuse.io/integrations
created: '2026-03-16'
description: Apifuse is a native integration platform that enables SaaS companies to build and embed integrations directly into their products. It provides a white-label integration solution with pre-built connectors across 20+ categories, an embeddable UI, workflow automation, and analytics tools that help developers add native integrations without building from scratch.
examples:
- key_count: 4
  name: Apifuse Analytics Example
  slug: apifuse-analytics-example
- key_count: 4
  name: Apifuse Connector Example
  slug: apifuse-connector-example
- key_count: 5
  name: Apifuse Integration Example
  slug: apifuse-integration-example
- key_count: 4
  name: Apifuse Workflow Example
  slug: apifuse-workflow-example
features:
- description: Build a branded integration marketplace within your SaaS product, allowing customers to connect their preferred business tools.
  name: Embedded Integration Marketplace
- description: 150+ pre-built connectors across 20+ categories including CRM, Accounting, Email, Project Management, and more.
  name: Pre-Built Connectors
- description: Visual workflow builder with triggers (polling, realtime, scheduled, webhook) and steps (actions, conditionals, loops, delays, scripts).
  name: Workflow Builder
- description: Fully white-labeled integration UI that embeds seamlessly into your product's look and feel.
  name: White-Label Solution
- description: Build custom connectors for proprietary or internal systems using the Apifuse SDK.
  name: Custom Connector SDK
- description: Track integration usage, task counts, active users, and monitor workflow health in real time.
  name: Analytics and Monitoring
- description: Manage user OAuth connections, API keys, and integration authentication within your platform.
  name: User Authentication
finops:
- has_sources: false
  method: generated
  name: Apifuse Finops
  primary_unit: request
  service_category: API
  slug: apifuse-finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/apifuse.png
integrations:
- description: CRM integration for managing leads, contacts, and opportunities.
  name: Salesforce
- description: Email marketing integration for campaign management and audience sync.
  name: Mailchimp
- description: E-signature integration for document workflow automation.
  name: DocuSign
- description: Communication integration for notifications and workflow triggers.
  name: Slack
- description: Accounting integration for financial data synchronization.
  name: QuickBooks
- description: CRM and marketing automation integration.
  name: HubSpot
json_schemas:
- name: Analytics
  property_count: 4
  slug: apifuse-analytics
- name: Connector
  property_count: 4
  slug: apifuse-connector
- name: Integration
  property_count: 5
  slug: apifuse-integration
- name: UserList
  property_count: 2
  slug: apifuse-user-list
- name: Workflow
  property_count: 4
  slug: apifuse-workflow
json_structures:
- name: Apifuse Analytics Structure
  property_count: 4
  slug: apifuse-analytics-structure
- name: Apifuse Connector Structure
  property_count: 4
  slug: apifuse-connector-structure
- name: Apifuse Integration Structure
  property_count: 5
  slug: apifuse-integration-structure
- name: Apifuse Workflow Structure
  property_count: 4
  slug: apifuse-workflow-structure
jsonld:
- class_count: 6
  name: Apifuse Context
  property_count: 8
  slug: apifuse-context
layout: provider
modified: '2026-05-19'
name: Apifuse
nav: Providers
network: true
overview: 'Apifuse is listed with 5 APIs on the [APIs.io](https://apis.io/) network, including Analytics API, Connectors API, Integrations API, and 2 more. Tagged areas include Embedded Integrations, Integration Platform, Integration, iPaaS, and Marketplace.


  The Apifuse catalog on APIs.io includes 1 JSON-LD context and 2 Spectral governance rulesets.


  Apifuse''s developer surface includes authentication, documentation, getting-started guide, pricing, engineering blog, signup flow, and 11 more developer resources.'
plans:
- name: Apifuse Plans Pricing
  plan_count: 3
  slug: apifuse-plans-pricing
random_paper: 29
rate_limits:
- limit_count: 5
  name: Apifuse Rate Limits
  slug: apifuse-rate-limits
rules:
- authorship: generated
  effective_rule_count: 5
  extends: []
  name: Apifuse — jsonschema rules
  rule_count: 5
  severity_counts:
    error: 0
    hint: 0
    info: 2
    warn: 3
  slug: apifuse-jsonschema-spectral-rules
- authorship: generated
  effective_rule_count: 60
  extends:
  - spectral:oas
  name: Apifuse API Rules
  rule_count: 19
  severity_counts:
    error: 4
    hint: 0
    info: 1
    warn: 14
  slug: apifuse-spectral-rules
score:
  band: emerging
  composite: 25.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.57
      facet: regulatory
      mean: 15.1
      score: 11.3
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 27.22
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 25.95
  coverage:
    artifact_dirs: 21
    catalog_earned: 63.9
    catalog_earned_first_party: 0.0
    catalog_gap: 51.1
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 25.5
    contract_governance: 13.6
    contract_quality: 27.7
    developer_ergonomics: 24.4
    discoverability: 71.4
    operational_transparency: 11.9
  previous_composite: 25.9
  provenance:
    agentic_access: derived
    contracts:
      callable: 100.0
      derived: 6
      marker_coverage: 100.0
      total: 6
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 11.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/apifuse/apifuse-2026-06-20T172232.png
security:
- kind: authentication
  name: Apifuse Authentication
  slug: apifuse-authentication
  summary_line: apiKey · 1 scheme
- kind: domain-security
  name: Apifuse Domain Security
  slug: apifuse-domain-security
  summary_line: TLSv1.3 · DMARC
slug: apifuse
solutions:
- description: Up to 500,000 tasks/month with 6 pre-built connectors for companies starting with embedded integrations.
  name: Growth Plan
- description: Up to 5,000,000 tasks/month with unlimited pre-built connectors for established SaaS companies.
  name: Platform Plan
- description: Custom task volume, fully managed integrations, and dedicated support for enterprise SaaS platforms.
  name: Enterprise Plan
tags:
- Embedded Integrations
- Integration Platform
- Integration
- iPaaS
- Marketplace
- Software-as-a-Service
- Workflow Automation
use_cases:
- description: Embed a branded integration marketplace into your SaaS product to let customers connect Salesforce, Mailchimp, DocuSign, and 150+ other tools.
  name: SaaS Integration Marketplace
- description: Allow customers to build no-code automation workflows between their connected apps and your platform.
  name: Workflow Automation
- description: Transform a product into a comprehensive platform by adding native integration capabilities without building each connector from scratch.
  name: Platform Expansion
- description: Keep customer data synchronized across CRM, marketing automation, and your platform in real time.
  name: Customer Data Sync
website: https://apifuse.io/
---
