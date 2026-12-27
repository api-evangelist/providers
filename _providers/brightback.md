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
    agent_skills: documented
    agentic_access: false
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
    operation_distinctiveness: na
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
  score: 22.8
  scored_at: '2026-12-26'
api_count: 1
apis:
- baseURL: https://app.brightback.com
  baseurl_source: declared
  description: The Retention API from brightback — 1 operation(s) for retention.
  name: brightback Retention API
  slug: brightback-retention-api
artifact_total: 6
collections:
- collection_type: open
  name: Brightback (Chargebee ) Pre-cancel Retention API
  slug: open-brightback-retention-api
common:
- group: other
  title: Chargebee
  type: ParentCompany
  url: https://apis.io/providers/chargebee/
- group: other
  href: https://artifacts.apis.io/brightback/overlays/brightback-retention-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/brightback-retention-overlay.yaml
- group: docs
  title: ''
  type: Documentation
  url: https://www.chargebee.com/docs/retention/installing-chargebee-retention.html
- group: docs
  title: ''
  type: APIReference
  url: https://help.brightback.com/article/171-precancel-api
- group: operate
  title: ''
  type: Support
  url: https://help.brightback.com
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/brightback
- group: operate
  title: ''
  type: StatusPage
  url: https://status.chargebee.com/
- group: company
  title: ''
  type: Website
  url: https://brightback.com
- group: build
  href: https://artifacts.apis.io/brightback/packages/brightback-packages.yml
  title: ''
  type: Packages
  url: packages/brightback-packages.yml
- group: build
  href: https://artifacts.apis.io/brightback/packages/brightback-packages.yml
  title: ''
  type: SDKs
  url: packages/brightback-packages.yml
- group: auth
  href: https://artifacts.apis.io/brightback/authentication/brightback-authentication.yml
  title: ''
  type: Authentication
  url: authentication/brightback-authentication.yml
- group: design
  href: https://artifacts.apis.io/brightback/conventions/brightback-conventions.yml
  title: ''
  type: Conventions
  url: conventions/brightback-conventions.yml
- group: design
  href: https://artifacts.apis.io/brightback/errors/brightback-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/brightback-problem-types.yml
- group: design
  href: https://artifacts.apis.io/brightback/lifecycle/brightback-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/brightback-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/brightback/conformance/brightback-conformance.yml
  title: ''
  type: Conformance
  url: conformance/brightback-conformance.yml
- group: design
  href: https://artifacts.apis.io/brightback/data-model/brightback-data-model.yml
  title: ''
  type: DataModel
  url: data-model/brightback-data-model.yml
- group: agent
  href: https://artifacts.apis.io/brightback/mcp/brightback-mcp.yml
  title: ''
  type: X-MCPServerCandidate
  url: mcp/brightback-mcp.yml
- group: agent
  href: https://artifacts.apis.io/brightback/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: agent
  href: https://artifacts.apis.io/brightback/llms/brightback-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/brightback-llms.txt
- group: auth
  href: https://artifacts.apis.io/brightback/security/brightback-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/brightback-domain-security.yml
created: '2026-07-17'
description: Brightback (now Chargebee Retention) is a churn-prevention and cancellation- experience platform for subscription businesses. When a customer clicks "cancel," Brightback intercepts the flow with a personalized, hosted save experience — targeted offers, surveys, and deflection paths — driven by customer and billing context passed from the merchant. Founded as a standalone SaaS backed by Point Nine and other investors, Brightback was acquired by Chargebee in 2021 and operates as Chargebee Retention. Developers integrate via the brightbackjs client library or a server-side pre-cancel API that returns a unique Cancel Session URL, with HMAC-SHA-512 signed requests for backend calls.
image: https://logo.clearbit.com/brightback.com
layout: provider
modified: '2026-07-18'
name: brightback
nav: Providers
network: true
overview: 'brightback publishes 1 API contract indexed on the [APIs.io](https://apis.io/) network: Retention API. Tagged areas include Company, Churn Prevention, Customer Retention, Subscription, and Cancellation.


  The brightback catalog on APIs.io includes 1 Spectral governance ruleset.


  brightback''s developer surface includes documentation, API reference, support, authentication, and 16 more developer resources.'
random_paper: 1
rules:
- authorship: generated
  effective_rule_count: 95
  extends:
  - spectral:oas
  name: brightback API Rules
  rule_count: 54
  severity_counts:
    error: 52
    hint: 0
    info: 1
    warn: 1
  slug: brightback-rules
score:
  band: emerging
  composite: 22.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.4
      facet: regulatory
      mean: 15.1
      score: 12.4
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 23.42
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 22.31
  coverage:
    artifact_dirs: 22
    catalog_earned: 41.5
    catalog_earned_first_party: 0.0
    catalog_gap: 73.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 0.0
    contract_governance: 18.2
    contract_quality: 17.4
    developer_ergonomics: 35.5
    discoverability: 73.2
    operational_transparency: 19.0
  previous_composite: 22.3
  provenance:
    conformance: derived
    contracts:
      callable: 100.0
      derived: 1
      marker_coverage: 100.0
      total: 1
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 12.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/brightback/brightback-2026-07-25T203931.png
security:
- kind: authentication
  name: brightback Authentication
  slug: brightback-authentication
  summary_line: apiKey · 2 schemes
- kind: domain-security
  name: brightback Domain Security
  slug: brightback-domain-security
  summary_line: TLSv1.2 · DMARC
skill_count: 1
skills:
- name: Create a Brightback pre-cancel session
  slug: brightback-create-precancel-session
  url: https://artifacts.apis.io/brightback/skills/brightback-create-precancel-session.md
slug: brightback
tags:
- Company
- Churn Prevention
- Customer Retention
- Subscription
- Cancellation
- Software-as-a-Service
website: https://brightback.com
---
