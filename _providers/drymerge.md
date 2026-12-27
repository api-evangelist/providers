---
access_model:
  confidence: medium
  gated: none
  gated_source:
  - onboarding
  label: Paid · Self-serve signup
  onboarding: self-serve
  pricing: paid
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
    agent_skills: false
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: derived
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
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
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 35.7
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 6
  human_in_the_loop: 0
  name: DryMerge Agentic Access
  operation_count: 6
  slug: drymerge-agentic-access
  summary_line: 6 operations · 6 acting
api_count: 1
apis:
- baseURL: https://api.drymerge.com
  baseurl_source: declared
  description: The Agent API from DryMerge, for agent.
  name: DryMerge Agent API
  slug: drymerge-agent-api
- baseURL: https://api.drymerge.com
  baseurl_source: declared
  description: The Generate API from DryMerge, for generate.
  name: DryMerge Generate API
  slug: drymerge-generate-api
- baseURL: https://api.drymerge.com
  baseurl_source: declared
  description: The Tenant API from DryMerge, for tenant.
  name: DryMerge Tenant API
  slug: drymerge-tenant-api
artifact_total: 14
common:
- group: agent
  href: https://artifacts.apis.io/drymerge/agentic-access/drymerge-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/drymerge-agentic-access.yml
- group: commercial
  href: https://artifacts.apis.io/drymerge/plans/drymerge-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/drymerge-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/drymerge/rules/drymerge-rules.yml
  title: ''
  type: Spectral
  url: rules/drymerge-rules.yml
- group: design
  href: https://artifacts.apis.io/drymerge/json-ld/drymerge-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/drymerge-context.jsonld
- group: design
  href: https://artifacts.apis.io/drymerge/vocabulary/drymerge-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/drymerge-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/drymerge/data-model/drymerge-data-model.yml
  title: ''
  type: DataModel
  url: data-model/drymerge-data-model.yml
- group: design
  href: https://artifacts.apis.io/drymerge/components/drymerge-components.yml
  title: ''
  type: Components
  url: components/drymerge-components.yml
- group: design
  href: https://artifacts.apis.io/drymerge/conventions/drymerge-conventions.yml
  title: ''
  type: Conventions
  url: conventions/drymerge-conventions.yml
- group: design
  href: https://artifacts.apis.io/drymerge/lifecycle/drymerge-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/drymerge-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/drymerge/errors/drymerge-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/drymerge-problem-types.yml
- group: design
  href: https://artifacts.apis.io/drymerge/conformance/drymerge-conformance.yml
  title: ''
  type: Conformance
  url: conformance/drymerge-conformance.yml
- group: other
  href: https://artifacts.apis.io/drymerge/overlays/drymerge-openapi-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/drymerge-openapi-overlay.yaml
- group: agent
  href: https://artifacts.apis.io/drymerge/llms/drymerge-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/drymerge-llms.txt
- group: other
  href: https://artifacts.apis.io/drymerge/a2a/drymerge-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/drymerge-a2a.yml
- group: agent
  href: https://artifacts.apis.io/drymerge/well-known/drymerge-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/drymerge-well-known.yml
- group: other
  href: https://artifacts.apis.io/drymerge/hosts/drymerge-hosts.yml
  title: ''
  type: Hosts
  url: hosts/drymerge-hosts.yml
- group: build
  href: https://artifacts.apis.io/drymerge/integrations/drymerge-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/drymerge-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/drymerge/vendors/drymerge-vendors.yml
  title: ''
  type: Vendors
  url: vendors/drymerge-vendors.yml
- group: build
  href: https://artifacts.apis.io/drymerge/packages/drymerge-packages.yml
  title: ''
  type: SDKs
  url: packages/drymerge-packages.yml
- group: build
  href: https://artifacts.apis.io/drymerge/packages/drymerge-packages.yml
  title: ''
  type: Packages
  url: packages/drymerge-packages.yml
- group: auth
  href: https://artifacts.apis.io/drymerge/authentication/drymerge-authentication.yml
  title: ''
  type: Authentication
  url: authentication/drymerge-authentication.yml
- group: auth
  href: https://artifacts.apis.io/drymerge/security/drymerge-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/drymerge-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://drymerge.com
- group: docs
  title: ''
  type: Documentation
  url: https://docs.drymerge.com
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.drymerge.com/introduction/what-is-dry-merge/page
- group: commercial
  title: ''
  type: Pricing
  url: https://drymerge.com/pricing
- group: company
  title: ''
  type: Blog
  url: https://drymerge.com/blog
- group: start
  title: ''
  type: SignUp
  url: https://auth.drymerge.com/en/signup
- group: start
  title: ''
  type: Login
  url: https://auth.drymerge.com/en/login
- group: operate
  title: ''
  type: StatusPage
  url: https://status.drymerge.com
- group: commercial
  title: ''
  type: TermsOfService
  url: https://drymerge.com/legal-policies/terms-of-service.html
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://drymerge.com/legal-policies/privacy-policy.html
- group: commercial
  title: ''
  type: DataProcessingAgreement
  url: https://drymerge.com/legal-policies/data-processing-agreement.html
- group: other
  title: ''
  type: Subprocessors
  url: https://drymerge.com/legal-policies/subprocessors.html
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/drymerge/
- group: operate
  title: ''
  type: Support
  url: mailto:founders@drymerge.com
created: '2026-12-15'
description: DryMerge is a Y Combinator-backed company that builds AI agents which automatically keep a CRM up to date. Its agents continuously monitor email, calendar, calls, meetings and messaging tools such as Gmail, Outlook, Slack, Teams and Zoom, extract activity, context, relationship dynamics, next steps and deal insights, and write them into the customer's CRM using its custom fields and existing deal workflows, running in the background without manual data entry. DryMerge publishes product documentation, integration guides, pricing, legal policies and a public status page.
image: https://drymerge.com/og/landing-1200x630.jpg
json_schemas:
- name: GenerateFromTemplateEndpointArgs
  property_count: 3
  slug: drymerge-generate-from-template-endpoint-args
- name: GenerateFromTemplateEndpointResponse
  property_count: 1
  slug: drymerge-generate-from-template-endpoint-response
- name: StartTenantSessionEndpointApiArgs
  property_count: 3
  slug: drymerge-start-tenant-session-endpoint-api-args
- name: StartTenantSessionEndpointApiResponse
  property_count: 1
  slug: drymerge-start-tenant-session-endpoint-api-response
jsonld:
- class_count: 16
  name: Drymerge Context
  property_count: 33
  slug: drymerge-context
layout: provider
modified: '2026-12-15'
name: DryMerge
nav: Providers
network: true
overview: 'DryMerge publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 3 APIs: Agent API, Generate API, and Tenant API. Tagged areas include Company, Artificial Intelligence, AI Agents, CRM, and Sales Automation.


  The DryMerge catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  DryMerge''s developer surface includes authentication, documentation, getting-started guide, pricing, engineering blog, signup flow, support, and 29 more developer resources.'
plans:
- name: DryMerge Plans Pricing
  plan_count: 3
  slug: drymerge-plans-pricing
random_paper: 23
rate_limits:
- limit_count: 0
  name: DryMerge Rate Limits
  slug: drymerge-rate-limits
rules:
- authorship: generated
  effective_rule_count: 72
  extends:
  - spectral:oas
  name: DryMerge API Rules
  rule_count: 31
  severity_counts:
    error: 29
    hint: 0
    info: 1
    warn: 1
  slug: drymerge-rules
score:
  band: developing
  composite: 51.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.9
      facet: regulatory
      mean: 15.1
      score: 21.1
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 50.85
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 51.04
  coverage:
    artifact_dirs: 28
    catalog_earned: 74.8
    catalog_earned_first_party: 12.0
    catalog_gap: 40.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 1.7
  facets:
    access_clarity: 53.2
    contract_governance: 35.6
    contract_quality: 69.1
    developer_ergonomics: 46.5
    discoverability: 75.0
    operational_transparency: 14.3
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 49.3
  provenance:
    agentic_access: derived
    conformance: first-party
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 100.0
      total: 3
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 21.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
security:
- kind: authentication
  name: DryMerge Authentication
  slug: drymerge-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: DryMerge Domain Security
  slug: drymerge-domain-security
  summary_line: TLSv1.3 · DMARC
slug: drymerge
tags:
- Company
- Artificial Intelligence
- AI Agents
- CRM
- Sales Automation
- Data Entry Automation
- Integration
website: https://drymerge.com
---
