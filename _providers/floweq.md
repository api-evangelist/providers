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
    openapi_examples: verified
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: paginated
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 36.7
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 9
  human_in_the_loop: 0
  name: FlowEQ Agentic Access
  operation_count: 18
  slug: floweq-agentic-access
  summary_line: 18 operations · 9 acting
api_count: 4
apis:
- baseURL: https://api.floweq.com/v1
  baseurl_source: declared
  description: The Checks API from FlowEQ, for checks.
  name: FlowEQ Checks API
  slug: floweq-checks-api
- baseURL: https://api.floweq.com/v1
  baseurl_source: declared
  description: The Connections API from FlowEQ, for connections.
  name: FlowEQ Connections API
  slug: floweq-connections-api
- baseURL: https://api.floweq.com/v1
  baseurl_source: declared
  description: The Events API from FlowEQ, for events.
  name: FlowEQ Events API
  slug: floweq-events-api
- baseURL: https://api.floweq.com/v1
  baseurl_source: declared
  description: The Records API from FlowEQ, for records.
  name: FlowEQ Records API
  slug: floweq-records-api
artifact_total: 22
common:
- group: agent
  href: https://artifacts.apis.io/floweq/agentic-access/floweq-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/floweq-agentic-access.yml
- group: commercial
  href: https://artifacts.apis.io/floweq/plans/floweq-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/floweq-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/floweq/rules/floweq-rules.yml
  title: ''
  type: Spectral
  url: rules/floweq-rules.yml
- group: design
  href: https://artifacts.apis.io/floweq/json-ld/floweq-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/floweq-context.jsonld
- group: design
  href: https://artifacts.apis.io/floweq/vocabulary/floweq-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/floweq-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/floweq/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/floweq/data-model/floweq-data-model.yml
  title: ''
  type: DataModel
  url: data-model/floweq-data-model.yml
- group: design
  href: https://artifacts.apis.io/floweq/conventions/floweq-conventions.yml
  title: ''
  type: Conventions
  url: conventions/floweq-conventions.yml
- group: operate
  href: https://artifacts.apis.io/floweq/lifecycle/floweq-lifecycle.yml
  title: ''
  type: Deprecation
  url: lifecycle/floweq-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/floweq/lifecycle/floweq-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/floweq-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/floweq/errors/floweq-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/floweq-problem-types.yml
- group: design
  href: https://artifacts.apis.io/floweq/conformance/floweq-conformance.yml
  title: ''
  type: Conformance
  url: conformance/floweq-conformance.yml
- group: other
  href: https://artifacts.apis.io/floweq/overlays/floweq-beta-api-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/floweq-beta-api-overlay.yaml
- group: agent
  href: https://artifacts.apis.io/floweq/llms/floweq-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/floweq-llms.txt
- group: other
  href: https://artifacts.apis.io/floweq/a2a/floweq-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/floweq-a2a.yml
- group: agent
  href: https://artifacts.apis.io/floweq/well-known/floweq-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/floweq-well-known.yml
- group: other
  href: https://artifacts.apis.io/floweq/hosts/floweq-hosts.yml
  title: ''
  type: Hosts
  url: hosts/floweq-hosts.yml
- group: build
  href: https://artifacts.apis.io/floweq/integrations/floweq-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/floweq-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/floweq/vendors/floweq-vendors.yml
  title: ''
  type: Vendors
  url: vendors/floweq-vendors.yml
- group: auth
  href: https://artifacts.apis.io/floweq/authentication/floweq-authentication.yml
  title: ''
  type: Authentication
  url: authentication/floweq-authentication.yml
- group: company
  title: ''
  type: Website
  url: https://www.floweq.com
- group: auth
  href: https://artifacts.apis.io/floweq/security/floweq-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/floweq-domain-security.yml
- group: docs
  title: ''
  type: Documentation
  url: https://support.floweq.com/introduction
- group: docs
  title: ''
  type: APIReference
  url: https://support.floweq.com/api/introduction
- group: start
  title: ''
  type: GettingStarted
  url: https://support.floweq.com/docs/gettingstarted/overview
- group: operate
  title: ''
  type: Support
  url: https://support.floweq.com
- group: company
  title: ''
  type: Blog
  url: https://www.floweq.com/blog
- group: commercial
  title: ''
  type: Pricing
  url: https://www.floweq.com/pricing/pricing-overview
- group: start
  title: ''
  type: Login
  url: https://app.floweq.com/signin
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.floweq.com/legal/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.floweq.com/legal/privacy
- group: auth
  title: ''
  type: Security
  url: https://www.floweq.com/company/security
- group: other
  title: ''
  type: Leadership
  url: https://www.floweq.com/company/leadership
- group: operate
  title: ''
  type: Contact
  url: https://www.floweq.com/company/contact-info
- group: build
  title: ''
  type: Integrations
  url: https://www.floweq.com/integrations/integrations-overview
- group: agent
  title: ''
  type: LLMsTxt
  url: https://support.floweq.com/llms.txt
- group: company
  title: ''
  type: Twitter
  url: https://twitter.com/teamfloweq
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/floweq
created: '2026-12-16'
description: FlowEQ is a no-code workflow automation platform that embeds within existing systems such as Salesforce, Zendesk, Freshdesk and Zoho to guide and accelerate important recurring workflows. Teams build Flows of steps and decision trees that automate work behind the scenes and streamline steps needing human judgment, for customer service, member services, product-quality tracking and UCC filing automation. FlowEQ publishes a knowledgebase and an API reference covering Workboard records, events, connections and Lob checks. Backed by Y Combinator.
image: https://cdn.prod.website-files.com/620b38163ad9173da4a0ea88/67043552dfd7088f2e976d64_FlowEQ_Logo_Horizontal.svg
json_schemas:
- name: Check
  property_count: 27
  slug: floweq-check
- name: CreateRecordBody
  property_count: 0
  slug: floweq-create-record-body
- name: Event
  property_count: 20
  slug: floweq-event
- name: EventsListResponse
  property_count: 2
  slug: floweq-events-list-response
- name: Record
  property_count: 12
  slug: floweq-record
- name: RecordStepRequest
  property_count: 2
  slug: floweq-record-step-request
- name: RecordTokenResponse
  property_count: 11
  slug: floweq-record-token-response
- name: RecordsListResponse
  property_count: 4
  slug: floweq-records-list-response
jsonld:
- class_count: 13
  name: Floweq Context
  property_count: 73
  slug: floweq-context
layout: provider
modified: '2026-12-16'
name: FlowEQ
nav: Providers
network: true
overview: 'FlowEQ publishes 4 API contracts indexed on the [APIs.io](https://apis.io/) network, including Checks API, Connections API, Events API, and 1 more. Tagged areas include Company, Workflow Automation, No-Code, Decision Trees, and Customer Service.


  The FlowEQ catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  FlowEQ''s developer surface includes authentication, documentation, API reference, getting-started guide, support, engineering blog, pricing, and 31 more developer resources.'
plans:
- name: FlowEQ Plans Pricing
  plan_count: 3
  slug: floweq-plans-pricing
random_paper: 14
rate_limits:
- limit_count: 0
  name: FlowEQ Rate Limits
  slug: floweq-rate-limits
rules:
- authorship: generated
  effective_rule_count: 95
  extends:
  - spectral:oas
  name: FlowEQ API Rules
  rule_count: 54
  severity_counts:
    error: 46
    hint: 0
    info: 1
    warn: 7
  slug: floweq-rules
score:
  band: developing
  composite: 53.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.83
      facet: regulatory
      mean: 15.1
      score: 27.3
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 52.45
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 53.58
  coverage:
    artifact_dirs: 27
    catalog_earned: 77.8
    catalog_earned_first_party: 12.0
    catalog_gap: 37.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: -6.8
  facets:
    access_clarity: 53.2
    contract_governance: 22.0
    contract_quality: 77.2
    developer_ergonomics: 48.3
    discoverability: 80.4
    operational_transparency: 16.7
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 60.4
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 25.0
      total: 4
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 27.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: falling
  upsert:
    applies: true
    score: 0.0
security:
- kind: authentication
  name: FlowEQ Authentication
  slug: floweq-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: FlowEQ Domain Security
  slug: floweq-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
skill_count: 3
skills:
- name: floweq-delegate-record-access
  slug: floweq-delegate-record-access
  url: https://artifacts.apis.io/floweq/skills/floweq-delegate-record-access.md
- name: floweq-review-flow-activity
  slug: floweq-review-flow-activity
  url: https://artifacts.apis.io/floweq/skills/floweq-review-flow-activity.md
- name: floweq-work-a-workboard-record
  slug: floweq-work-a-workboard-record
  url: https://artifacts.apis.io/floweq/skills/floweq-work-a-workboard-record.md
slug: floweq
tags:
- Company
- Workflow Automation
- No-Code
- Decision Trees
- Customer Service
- Process Management
- Salesforce
- Zendesk
website: https://www.floweq.com
---
