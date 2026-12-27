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
    error_semantics: false
    event_surface_described: verified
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
  score: 20.0
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 14
  human_in_the_loop: 0
  name: Statuspage Agentic Access
  operation_count: 29
  slug: statuspage-agentic-access
  summary_line: 29 operations · 14 acting
api_count: 1
apis:
- description: REST API for managing Statuspage pages, components, component groups, incidents, incident templates, scheduled maintenances, metrics, subscribers, users, and page access groups. Authentication uses an
  name: Statuspage Manage API
  slug: manage-api
- description: Public, read-only REST API exposed by every Statuspage at /api/v2 that returns current status, components, incidents, maintenances, and uptime data as JSON. Useful for embedding status data in applica
  name: Statuspage Status API (v2)
  slug: status-api
- description: 'Outbound webhook notifications Statuspage POSTs to subscriber endpoints for component status changes, incident lifecycle updates, and scheduled maintenance lifecycle updates. Subscribers must respond '
  name: Statuspage Webhook Notifications
  slug: webhooks
- baseURL: https://api.statuspage.io/v1
  baseurl_source: declared
  description: The Pages API from Statuspage — 17 operation(s) for pages.
  name: Statuspage Pages API
  phrasing_intents:
  - id: getPages
    intent: List status pages
    question: Which status pages do I have?
  - id: getPagesByPageId
    intent: Get a status page
    question: What are the settings of one status page?
  - id: patchPagesByPageId
    intent: Update a status page
    question: How do I rename or reconfigure a status page?
  - id: getPagesByPageIdComponents
    intent: List components on a page
    question: Which components are on a status page?
  - id: postPagesByPageIdComponents
    intent: Create a component on a page
    question: How do I add a new component to a status page?
  - id: getPagesByPageIdComponentsByComponentId
    intent: Get a component on a page
    question: What is the status of one component on a page?
  - id: patchPagesByPageIdComponentsByComponentId
    intent: Update a component on a page
    question: How do I change a component's status on a page?
  - id: deletePagesByPageIdComponentsByComponentId
    intent: Delete a component from a page
    question: How do I remove a component from a status page?
  phrasing_ops: 29
  slug: statuspage-pages-api
artifact_total: 16
asyncapis:
- description: AsyncAPI description of the webhook notifications that Atlassian Statuspage delivers to subscriber endpoints. Statuspage POSTs a JSON body to a customer-configured URL whenever a component changes sta
  name: Statuspage Webhook Notifications
  slug: statuspage-webhooks-asyncapi
collections:
- collection_type: open
  name: Statuspage REST Pages API
  slug: open-statuspage-pages-api
- collection_type: open
  name: Statuspage REST API
  slug: open-statuspage
common:
- group: commercial
  href: https://artifacts.apis.io/statuspage/plans/statuspage-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/statuspage-plans-pricing.yml
- group: agent
  href: https://artifacts.apis.io/statuspage/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: auth
  href: https://artifacts.apis.io/statuspage/well-known/statuspage-status-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/statuspage-status-security.txt
- group: auth
  href: https://artifacts.apis.io/statuspage/well-known/statuspage-developer-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/statuspage-developer-security.txt
- group: design
  href: https://artifacts.apis.io/statuspage/rules/statuspage-rules.yml
  title: ''
  type: Spectral
  url: rules/statuspage-rules.yml
- group: design
  href: https://artifacts.apis.io/statuspage/rules/statuspage-asyncapi-spectral-rules.yml
  title: ''
  type: Spectral
  url: rules/statuspage-asyncapi-spectral-rules.yml
- group: design
  href: https://artifacts.apis.io/statuspage/vocabulary/statuspage-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/statuspage-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/statuspage/asyncapi/statuspage-webhooks-asyncapi.yml
  title: ''
  type: Webhooks
  url: asyncapi/statuspage-webhooks-asyncapi.yml
- group: docs
  href: https://artifacts.apis.io/statuspage/asyncapi/statuspage-webhooks-asyncapi.yml
  title: ''
  type: AsyncAPI
  url: asyncapi/statuspage-webhooks-asyncapi.yml
- group: auth
  title: ''
  type: Compliance
  url: https://www.atlassian.com/trust
- group: design
  href: https://artifacts.apis.io/statuspage/conformance/statuspage-conformance.yml
  title: ''
  type: Conformance
  url: conformance/statuspage-conformance.yml
- group: other
  href: https://artifacts.apis.io/statuspage/overlays/statuspage-pages-api-phrasing-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/statuspage-pages-api-phrasing-overlay.yaml
- group: agent
  href: https://artifacts.apis.io/statuspage/llms/statuspage-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/statuspage-llms.txt
- group: auth
  href: https://artifacts.apis.io/statuspage/well-known/statuspage-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/statuspage-security.txt
- group: agent
  href: https://artifacts.apis.io/statuspage/well-known/statuspage-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/statuspage-well-known.yml
- group: build
  href: https://artifacts.apis.io/statuspage/integrations/statuspage-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/statuspage-integration-edges.yml
- group: build
  href: https://artifacts.apis.io/statuspage/packages/statuspage-packages.yml
  title: ''
  type: SDKs
  url: packages/statuspage-packages.yml
- group: build
  href: https://artifacts.apis.io/statuspage/packages/statuspage-packages.yml
  title: ''
  type: Packages
  url: packages/statuspage-packages.yml
- group: operate
  title: ''
  type: StatusPage
  url: https://status.developer.atlassian.com
- group: auth
  title: ''
  type: Security
  url: https://www.atlassian.com/software/jira/security
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.atlassian.com/legal/privacy-policy
- group: company
  title: ''
  type: Newsroom
  url: https://www.atlassian.com/company/news/press-kit
- group: operate
  title: ''
  type: ChangeLog
  url: https://developer.atlassian.com/changelog/
- group: company
  title: ''
  type: Blog
  url: https://www.atlassian.com/blog
- group: start
  title: ''
  type: GettingStarted
  url: https://developer.atlassian.com/cloud/jira/platform/getting-started-with-connect/
- group: other
  href: https://artifacts.apis.io/statuspage/vendor-facets/statuspage-vendor-facets.yml
  title: ''
  type: VendorFacets
  url: vendor-facets/statuspage-vendor-facets.yml
- group: agent
  href: https://artifacts.apis.io/statuspage/agentic-access/statuspage-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/statuspage-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/statuspage/security/statuspage-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/statuspage-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/statuspage/security/statuspage-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/statuspage-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/statuspage/security/statuspage-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/statuspage-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/statuspage/authentication/statuspage-authentication.yml
  title: ''
  type: Authentication
  url: authentication/statuspage-authentication.yml
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/StatusPage
- group: company
  title: ''
  type: Website
  url: https://www.atlassian.com/software/statuspage
- group: start
  title: ''
  type: DeveloperPortal
  url: https://developer.statuspage.io/
- group: docs
  title: ''
  type: Documentation
  url: https://support.atlassian.com/statuspage/
- group: commercial
  title: ''
  type: Pricing
  url: https://www.atlassian.com/software/statuspage/pricing
- group: start
  title: ''
  type: Login
  url: https://manage.statuspage.io/login
- group: operate
  title: ''
  type: Support
  url: https://support.atlassian.com/statuspage/
- group: build
  title: ''
  type: Integrations
  url: https://www.atlassian.com/software/statuspage/integrations
- group: other
  title: ''
  type: Parent Company
  url: https://www.atlassian.com/
created: '2026-05-11'
description: Statuspage by Atlassian is a hosted status page and incident communication platform that helps companies communicate real-time service status, incident updates, scheduled maintenance, and component health to customers and internal stakeholders. It supports public and private pages, audience-specific pages, subscriber notifications via email, SMS, webhooks, Slack, and Teams, and 150+ third-party component integrations. The Statuspage REST API provides programmatic access to pages, components, incidents, maintenances, metrics, subscribers, and users authenticated with an OAuth-prefixed API key.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/statuspage.png
layout: provider
modified: '2026-05-30'
name: Statuspage
nav: Providers
network: true
overview: 'Statuspage publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 4 APIs, including Webhook Notifications, Pages API, and 2 more. Tagged areas include Status Pages, Incident Communication, Incident Management, Uptime, and Reliability.


  The Statuspage catalog on APIs.io includes 1 event-driven AsyncAPI specification and 2 Spectral governance rulesets.


  Statuspage''s developer surface includes changelog, engineering blog, getting-started guide, authentication, documentation, pricing, support, and 33 more developer resources.'
plans:
- name: Statuspage Plans Pricing
  plan_count: 10
  slug: statuspage-plans-pricing
random_paper: 9
rules:
- authorship: generated
  effective_rule_count: 33
  extends:
  - spectral:asyncapi
  name: Statuspage — asyncapi rules
  rule_count: 6
  severity_counts:
    error: 1
    hint: 0
    info: 0
    warn: 5
  slug: statuspage-asyncapi-spectral-rules
- authorship: generated
  effective_rule_count: 84
  extends:
  - spectral:oas
  name: Statuspage API Rules
  rule_count: 43
  severity_counts:
    error: 41
    hint: 0
    info: 1
    warn: 1
  slug: statuspage-rules
score:
  band: strong
  composite: 57.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.68
      facet: regulatory
      mean: 15.1
      score: 33.0
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 55.62
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 57.6
  coverage:
    artifact_dirs: 26
    catalog_earned: 49.8
    catalog_earned_first_party: 12.0
    catalog_gap: 65.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 66.0
    contract_governance: 22.0
    contract_quality: 50.8
    developer_ergonomics: 64.5
    discoverability: 76.8
    operational_transparency: 50.0
  previous_composite: 57.6
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 1
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 33.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/statuspage/statuspage-2026-06-20T194529.png
security:
- kind: authentication
  name: Statuspage Authentication
  slug: statuspage-authentication
  summary_line: apiKey · 1 scheme
- kind: domain-security
  name: Statuspage Domain Security
  slug: statuspage-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
- kind: vulnerability-disclosure
  name: Statuspage Vulnerability Disclosure
  slug: statuspage-vulnerability-disclosure
  summary_line: security.txt · contact published
- kind: trust-center
  name: Statuspage Trust Center
  slug: statuspage-trust-center
  summary_line: FedRAMP
skill_count: 1
skills:
- name: statuspage-create-component
  slug: statuspage-create-component
  url: https://artifacts.apis.io/statuspage/skills/statuspage-create-component.md
slug: statuspage
tags:
- Status Pages
- Incident Communication
- Incident Management
- Uptime
- Reliability
- Atlassian
- Monitoring
website: https://www.atlassian.com/software/statuspage
---
