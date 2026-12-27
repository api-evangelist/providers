---
access_model:
  confidence: low
  label: Paid
  onboarding: unknown
  pricing: paid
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
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 0.0
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: API documentation for ElasticFlow platform, describing endpoints for workflow automation and AI agent integration.
  name: ElasticFlow API
  slug: elasticflow-api
artifact_total: 5
common:
- group: commercial
  href: https://artifacts.apis.io/elasticflow-app/plans/elasticflow-app-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/elasticflow-app-plans-pricing.yml
- group: auth
  title: ''
  type: Compliance
  url: https://elasticflow.app/security
- group: other
  href: https://artifacts.apis.io/elasticflow-app/hosts/elasticflow-app-hosts.yml
  title: ''
  type: Hosts
  url: hosts/elasticflow-app-hosts.yml
- group: other
  href: https://artifacts.apis.io/elasticflow-app/vendors/elasticflow-app-vendors.yml
  title: ''
  type: Vendors
  url: vendors/elasticflow-app-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://elasticflow.app/terms
- group: operate
  title: ''
  type: Support
  url: https://elasticflow.app/hub/tools/categories/support
- group: start
  title: ''
  type: SignUp
  url: https://elasticflow.app/hub/skills/signup-flow-cro
- group: auth
  title: ''
  type: Security
  url: https://elasticflow.app/security
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://elasticflow.app/privacy
- group: commercial
  title: ''
  type: Pricing
  url: https://elasticflow.app/pricing
- group: docs
  title: ''
  type: Documentation
  url: https://elasticflow.app/hub/anthropic/plugins/sales/skills/guides/pipeline-intelligence
- group: company
  title: ''
  type: Blog
  url: https://elasticflow.app/hub/blog
- group: auth
  href: https://artifacts.apis.io/elasticflow-app/security/elasticflow-app-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/elasticflow-app-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/elasticflow-app/security/elasticflow-app-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/elasticflow-app-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/elasticflow-app/security/elasticflow-app-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/elasticflow-app-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://elasticflow.app/
coverage:
  checked: '2026-11-06'
  detail: No OpenAPI, AsyncAPI, GraphQL, or other contract was discovered on the provider's hosts.
  evidence:
  - status: 0
    url: https://api.elasticflow.app/openapi.json
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-06'
description: ElasticFlow provides a business workflow layer for AI agents, enabling companies to automate recurring tasks such as lead qualification, contract review, and reporting across their existing toolsets. The platform connects to various services, orchestrating actions through AI-driven agents to streamline operations and improve efficiency for sales, finance, HR, and marketing teams.
image: https://elasticflow.app/en/opengraph-image?3bd2614b28051434
layout: provider
modified: '2026-11-06'
name: ElasticFlow
nav: Providers
network: true
overview: 'ElasticFlow is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Artificial Intelligence, Automation, Workflows, Business, and Integration.


  ElasticFlow''s developer surface includes support, signup flow, pricing, documentation, engineering blog, and 11 more developer resources.'
plans:
- name: ElasticFlow Plans Pricing
  plan_count: 3
  slug: elasticflow-app-plans-pricing
random_paper: 27
score:
  band: emerging
  composite: 26.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.13
      facet: regulatory
      mean: 15.1
      score: 22.6
      weight: 0.15
    base: 25.11
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 26.23
  coverage:
    artifact_dirs: 8
    catalog_earned: 44.0
    catalog_earned_first_party: 12.0
    catalog_gap: 71.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 74.5
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 16.3
    discoverability: 57.1
    operational_transparency: 9.5
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 26.2
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 22.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: ElasticFlow Domain Security
  slug: elasticflow-app-domain-security
  summary_line: TLSv1.3 · DMARC
- kind: vulnerability-disclosure
  name: ElasticFlow Vulnerability Disclosure
  slug: elasticflow-app-vulnerability-disclosure
  summary_line: no policy recorded
- kind: trust-center
  name: ElasticFlow Trust Center
  slug: elasticflow-app-trust-center
  summary_line: SOC 2, ISO 27001, FedRAMP, GDPR
slug: elasticflow-app
tags:
- Artificial Intelligence
- Automation
- Workflows
- Business
- Integration
- Company
website: https://elasticflow.app/
---
