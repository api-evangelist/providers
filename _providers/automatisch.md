---
access_model:
  confidence: low
  label: Freemium
  onboarding: unknown
  pricing: freemium
  public: false
  source:
  - plans
  - security
  trial: false
  try_now: false
agent_readiness:
  band: human-only
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: false
    agentic_commerce: false
    auth_clarity: false
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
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
    rate_limit_signal: derived
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 0.6
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Automatisch exposes a REST API used by its web application for managing flows (automated workflows), connections (service credentials), users, and integrations. The API supports webhook trigger endpoi
  name: Automatisch REST API
  slug: automatisch-rest-api
artifact_total: 21
common:
- group: commercial
  href: https://artifacts.apis.io/automatisch/plans/automatisch-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/automatisch-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/automatisch/rate-limits/automatisch-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/automatisch-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/automatisch/finops/automatisch-finops.yml
  title: ''
  type: FinOps
  url: finops/automatisch-finops.yml
- group: operate
  title: ''
  type: IssueTracker
  url: https://github.com/automatisch/automatisch/issues
- group: build
  title: ''
  type: CodeOfConduct
  url: https://github.com/automatisch/automatisch/blob/main/CODE_OF_CONDUCT.md
- group: auth
  href: https://artifacts.apis.io/automatisch/security/automatisch-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/automatisch-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://automatisch.io
- group: docs
  title: ''
  type: Documentation
  url: https://automatisch.io/docs
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/automatisch
- group: build
  title: ''
  type: GitHubRepository
  url: https://github.com/automatisch/automatisch
- group: start
  title: ''
  type: GettingStarted
  url: https://automatisch.io/docs/installation/docker
- group: operate
  title: ''
  type: ReleaseNotes
  url: https://github.com/automatisch/automatisch/releases
created: '2026-03-27'
description: Automatisch is an open source business automation tool and self-hosted alternative to Zapier that connects different services to automate workflows without programming knowledge. Built with JavaScript/Node.js, it supports 100+ integrations including Slack, GitHub, Gmail, PostgreSQL, and AI services. Licensed under AGPL-3.0 for the community edition, with an enterprise edition for commercial deployments.
features:
- description: Automatisch ships with over 100 pre-built connectors for popular services including Slack, Discord, GitHub, GitLab, Gmail, Google Sheets, Airtable, Notion, Trello, OpenAI, Anthropic, PostgreSQL, and many more.
  name: 100+ Built-In Integrations
- description: Deploy Automatisch on your own infrastructure using Docker Compose, keeping all workflow data and credentials under your control with no data sent to third-party cloud services.
  name: Self-Hosted Deployment
- description: Built-in webhook trigger support allows external services to trigger Automatisch flows via HTTP POST, enabling event-driven automation from any service that supports outbound webhooks.
  name: Webhook Triggers
- description: A visual drag-and-drop interface for building multi-step automation workflows connecting triggers from one service to actions in another without writing code.
  name: No-Code Workflow Builder
- description: The community edition is licensed under AGPL-3.0, allowing free use, modification, and distribution. An enterprise edition with additional features is available for commercial deployments.
  name: AGPL-3.0 Open Source
- description: Extend Automatisch by developing custom app integrations using the JavaScript SDK. Custom apps follow the same trigger/action pattern as built-in integrations.
  name: Custom App Development
finops:
- has_sources: false
  method: generated
  name: Automatisch Finops
  primary_unit: request
  service_category: API
  slug: automatisch-finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/automatisch.png
integrations:
- description: Send messages, create channels, and respond to Slack events in automated flows.
  name: Slack
- description: Trigger flows from GitHub events and create issues, PRs, and comments programmatically.
  name: GitHub
- description: Send emails and trigger flows from incoming Gmail messages.
  name: Gmail
- description: Read and write rows in Google Sheets as steps in automated workflows.
  name: Google Sheets
- description: Call OpenAI APIs (GPT, DALL-E, Whisper) as steps within Automatisch automation flows.
  name: OpenAI
- description: Query and write to PostgreSQL databases as steps in automation flows.
  name: PostgreSQL
layout: provider
modified: '2026-04-19'
name: Automatisch
nav: Providers
network: true
overview: 'Automatisch is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Workflow Automation, Self-Hosted, Open Source, Zapier Alternative, and No-Code.


  Automatisch''s developer surface includes documentation, getting-started guide, release notes, and 9 more developer resources.'
plans:
- name: Automatisch Plans Pricing
  plan_count: 3
  slug: automatisch-plans-pricing
random_paper: 26
rate_limits:
- limit_count: 5
  name: Automatisch Rate Limits
  slug: automatisch-rate-limits
score:
  band: minimal
  composite: 10.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -2.26
      facet: regulatory
      mean: 15.1
      score: 0.0
      weight: 0.15
    base: 12.26
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 9.99
  coverage:
    artifact_dirs: 8
    catalog_earned: 38.0
    catalog_earned_first_party: 0.0
    catalog_gap: 77.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 6.4
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 9.3
    discoverability: 57.1
    operational_transparency: 26.2
  previous_composite: 10.0
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 0.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/automatisch/automatisch-2026-06-20T172657.png
security:
- kind: domain-security
  name: Automatisch Domain Security
  slug: automatisch-domain-security
  summary_line: TLSv1.3 · DMARC
slug: automatisch
tags:
- Workflow Automation
- Self-Hosted
- Open Source
- Zapier Alternative
- No-Code
- JavaScript
- Node.js
- AGPL
use_cases:
- description: Automate repetitive business processes such as lead routing, support ticket triage, and data synchronization between SaaS tools without relying on cloud automation vendors.
  name: Business Process Automation
- description: Self-host workflow automation to keep sensitive business data on-premises or in private cloud infrastructure, meeting GDPR and data residency requirements.
  name: Data Privacy Compliance
- description: Automate developer workflows including GitHub issue-to-Slack notifications, CI/CD status updates, and pull request review reminders.
  name: Developer Workflow Automation
- description: Connect CRM tools with marketing platforms to automate lead nurturing, email sequences, and customer data synchronization across tools.
  name: CRM and Marketing Automation
website: https://automatisch.io
---
