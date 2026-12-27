---
access_model:
  confidence: medium
  label: Paid
  onboarding: unknown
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
  band_gated_from: agent-native
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: derived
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
    pagination_ratio: false
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: served
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 40.1
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 19
  human_in_the_loop: 0
  name: GoFormz Agentic Access
  operation_count: 38
  slug: goformz-agentic-access
  summary_line: 38 operations · 19 acting
api_count: 1
apis:
- baseURL: https://api.goformz.com/v2
  baseurl_source: declared
  description: The Files API from GoFormz, for files.
  name: GoFormz Files API
  slug: goformz-files-api
- baseURL: https://api.goformz.com/v2
  baseurl_source: declared
  description: The Formz API from GoFormz, for formz.
  name: GoFormz Formz API
  slug: goformz-formz-api
- baseURL: https://api.goformz.com/v2
  baseurl_source: declared
  description: The Groups API from GoFormz, for groups.
  name: GoFormz Groups API
  slug: goformz-groups-api
- baseURL: https://api.goformz.com/v2
  baseurl_source: declared
  description: The Queue API from GoFormz, for queue.
  name: GoFormz Queue API
  slug: goformz-queue-api
- baseURL: https://api.goformz.com/v2
  baseurl_source: declared
  description: The Templates API from GoFormz, for templates.
  name: GoFormz Templates API
  slug: goformz-templates-api
- baseURL: https://api.goformz.com/v2
  baseurl_source: declared
  description: The Users API from GoFormz, for users.
  name: GoFormz Users API
  slug: goformz-users-api
- baseURL: https://api.goformz.com/v2
  baseurl_source: declared
  description: The Webhooks API from GoFormz, for webhooks.
  name: GoFormz Webhooks API
  slug: goformz-webhooks-api
- baseURL: https://api.goformz.com/v2
  baseurl_source: declared
  description: The Data Sources API from GoFormz, for data sources.
  name: GoFormz Data Sources API
  slug: goformz-data-sources-api
artifact_total: 16
asyncapis:
- description: ''
  name: Goformz Webhooks
  slug: goformz-webhooks
common:
- group: other
  href: https://artifacts.apis.io/goformz/capabilities/goformz-capability-edges.yml
  title: GoFormz Business Capability Map
  type: CapabilityMap
  url: capabilities/goformz-capability-edges.yml
- group: other
  href: https://artifacts.apis.io/goformz/vendors/goformz-vendors.yml
  title: ''
  type: Vendors
  url: vendors/goformz-vendors.yml
- group: agent
  href: https://artifacts.apis.io/goformz/agentic-access/goformz-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/goformz-agentic-access.yml
- group: commercial
  href: https://artifacts.apis.io/goformz/plans/goformz-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/goformz-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/goformz/rules/goformz-rules.yml
  title: ''
  type: Spectral
  url: rules/goformz-rules.yml
- group: agent
  href: https://artifacts.apis.io/goformz/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/goformz/asyncapi/goformz-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/goformz-webhooks.yml
- group: design
  href: https://artifacts.apis.io/goformz/conventions/goformz-conventions.yml
  title: ''
  type: Conventions
  url: conventions/goformz-conventions.yml
- group: auth
  title: ''
  type: Compliance
  url: https://trust.goformz.com/
- group: auth
  href: https://artifacts.apis.io/goformz/authentication/goformz-authentication.yml
  title: ''
  type: Authentication
  url: authentication/goformz-authentication.yml
- group: design
  href: https://artifacts.apis.io/goformz/errors/goformz-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/goformz-problem-types.yml
- group: design
  href: https://artifacts.apis.io/goformz/conformance/goformz-conformance.yml
  title: ''
  type: Conformance
  url: conformance/goformz-conformance.yml
- group: agent
  href: https://artifacts.apis.io/goformz/llms/goformz-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/goformz-llms.txt
- group: auth
  href: https://artifacts.apis.io/goformz/well-known/goformz-help-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/goformz-help-security.txt
- group: agent
  href: https://artifacts.apis.io/goformz/well-known/goformz-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/goformz-well-known.yml
- group: other
  href: https://artifacts.apis.io/goformz/hosts/goformz-hosts.yml
  title: ''
  type: Hosts
  url: hosts/goformz-hosts.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://portal.goformz.com/tos
- group: operate
  title: ''
  type: Support
  url: https://help.goformz.com/en/
- group: auth
  title: ''
  type: Security
  url: https://www.goformz.com/product/security
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.goformz.com/privacy
- group: commercial
  title: ''
  type: Pricing
  url: https://www.goformz.com/pricing
- group: company
  title: ''
  type: Newsroom
  url: https://www.goformz.com/press/goformz-earns-26-g2-awards
- group: start
  title: ''
  type: DeveloperPortal
  url: https://developers.goformz.com/
- group: company
  title: ''
  type: Blog
  url: https://blog.goformz.com/
- group: docs
  title: ''
  type: APIReference
  url: https://developers.goformz.com/reference
- group: start
  title: ''
  type: GettingStarted
  url: https://developers.goformz.com/reference/getting-started
- group: docs
  title: ''
  type: Documentation
  url: https://dev.goformz.com/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/goformz
- group: auth
  href: https://artifacts.apis.io/goformz/security/goformz-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/goformz-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/goformz/security/goformz-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/goformz-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.goformz.com/
created: '2026-12-02'
description: GoFormz provides a mobile forms and reporting solution that digitizes field data collection, automates workflows, and generates real‑time analytics for enterprises across construction, energy, engineering, and other industries. Their platform enables offline form filling, e‑signatures, and integration with existing systems, helping organizations improve compliance, reduce manual errors, and accelerate decision‑making.
image: https://goformzcdn.blob.core.windows.net/marketing/social/goformz-share-image.webp
layout: provider
modified: '2026-12-02'
name: GoFormz
nav: Providers
network: true
overview: 'GoFormz publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 8 APIs, including Files API, Formz API, Groups API, and 5 more. Tagged areas include Mobile Forms, Field Data, Enterprise Software, Automation, and Compliance.


  The GoFormz catalog on APIs.io includes 1 event-driven AsyncAPI specification and 1 Spectral governance ruleset.


  GoFormz''s developer surface includes authentication, support, pricing, engineering blog, API reference, getting-started guide, documentation, and 24 more developer resources.'
plans:
- name: GoFormz Plans Pricing
  plan_count: 2
  slug: goformz-plans-pricing
random_paper: 12
rules:
- authorship: generated
  effective_rule_count: 81
  extends:
  - spectral:oas
  name: GoFormz API Rules
  rule_count: 40
  severity_counts:
    error: 27
    hint: 0
    info: 3
    warn: 10
  slug: goformz-rules
score:
  band: developing
  composite: 50.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.07
      facet: regulatory
      mean: 15.1
      score: 28.9
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 49.39
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 50.75
  coverage:
    artifact_dirs: 24
    catalog_earned: 49.5
    catalog_earned_first_party: 8.0
    catalog_gap: 65.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 55.3
    contract_governance: 31.8
    contract_quality: 65.2
    developer_ergonomics: 34.3
    discoverability: 85.7
    operational_transparency: 21.4
  previous_composite: 50.8
  provenance:
    agentic_access: derived
    conformance: first-party
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 100.0
      total: 8
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    jurisdictions:
    - jurisdiction: US
      standard: hipaa
    jurisdictions_satisfied: 1
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 28.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/goformz/goformz-2026-12-08T212715.png
security:
- kind: authentication
  name: GoFormz Authentication
  slug: goformz-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: GoFormz Domain Security
  slug: goformz-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: trust-center
  name: GoFormz Trust Center
  slug: goformz-trust-center
  summary_line: SOC 2, HIPAA, GDPR
skill_count: 1
skills:
- name: data-sources
  slug: goformz-data-sources
  url: https://artifacts.apis.io/goformz/skills/goformz-data-sources.md
slug: goformz
tags:
- Mobile Forms
- Field Data
- Enterprise Software
- Automation
- Compliance
website: https://www.goformz.com/
---
