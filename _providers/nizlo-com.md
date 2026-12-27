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
  band: agent-native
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
    dry_run_mode: na
    dynamic_client_registration: false
    error_semantics: verified
    event_surface_described: verified
    idempotency: na
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: partial
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: paginated
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: na
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 43.5
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 0
  human_in_the_loop: 0
  name: Nizlo Agentic Access
  operation_count: 9
  slug: nizlo-com-agentic-access
  summary_line: 9 operations
api_count: 2
apis:
- baseURL: https://app.nizlo.com/api/v1
  baseurl_source: declared
  description: Tenant-scoped operational alerts.
  name: Nizlo Alerts API
  slug: nizlo-com-alerts-api
- baseURL: https://app.nizlo.com/api/v1
  baseurl_source: declared
  description: Tenant-scoped managed customers.
  name: Nizlo Customers API
  slug: nizlo-com-customers-api
- baseURL: https://app.nizlo.com/api/v1
  baseurl_source: declared
  description: Managed endpoint inventory and state.
  name: Nizlo Devices API
  slug: nizlo-com-devices-api
- baseURL: https://app.nizlo.com/api/v1
  baseurl_source: declared
  description: The authenticated technician context.
  name: Nizlo Identity API
  slug: nizlo-com-identity-api
- baseURL: https://app.nizlo.com/api/v1
  baseurl_source: declared
  description: Unauthenticated reference data.
  name: Nizlo Public API
  slug: nizlo-com-public-api
- baseURL: https://app.nizlo.com/api/v1
  baseurl_source: declared
  description: Customer locations and logical sites.
  name: Nizlo Sites API
  slug: nizlo-com-sites-api
- baseURL: https://app.nizlo.com/api/v1
  baseurl_source: declared
  conformant_ops: 1
  description: Unauthenticated reference data.
  name: Nizlo Public API
  slug: nizlo-com-nizlo-rmm-api
artifact_total: 22
asyncapis:
- description: ''
  name: Nizlo Com Webhooks
  slug: nizlo-com-webhooks
common:
- group: agent
  href: https://artifacts.apis.io/nizlo-com/agentic-access/nizlo-com-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/nizlo-com-agentic-access.yml
- group: design
  href: https://artifacts.apis.io/nizlo-com/json-ld/nizlo-com-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/nizlo-com-context.jsonld
- group: design
  href: https://artifacts.apis.io/nizlo-com/asyncapi/nizlo-com-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/nizlo-com-webhooks.yml
- group: design
  href: https://artifacts.apis.io/nizlo-com/data-model/nizlo-com-data-model.yml
  title: ''
  type: DataModel
  url: data-model/nizlo-com-data-model.yml
- group: design
  href: https://artifacts.apis.io/nizlo-com/conventions/nizlo-com-conventions.yml
  title: ''
  type: Conventions
  url: conventions/nizlo-com-conventions.yml
- group: design
  href: https://artifacts.apis.io/nizlo-com/errors/nizlo-com-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/nizlo-com-problem-types.yml
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/izikipizi
- group: auth
  href: https://artifacts.apis.io/nizlo-com/security/nizlo-com-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/nizlo-com-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/nizlo-com/authentication/nizlo-com-authentication.yml
  title: ''
  type: Authentication
  url: authentication/nizlo-com-authentication.yml
- group: commercial
  href: https://artifacts.apis.io/nizlo-com/plans/nizlo-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/nizlo-com-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/nizlo-com/rules/nizlo-com-rules.yml
  title: ''
  type: Spectral
  url: rules/nizlo-com-rules.yml
- group: design
  href: https://artifacts.apis.io/nizlo-com/vocabulary/nizlo-com-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/nizlo-com-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/nizlo-com/conformance/nizlo-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/nizlo-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/nizlo-com/llms/nizlo-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/nizlo-com-llms.txt
- group: auth
  href: https://artifacts.apis.io/nizlo-com/well-known/nizlo-com-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/nizlo-com-security.txt
- group: auth
  href: https://artifacts.apis.io/nizlo-com/well-known/nizlo-com-app-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/nizlo-com-app-security.txt
- group: agent
  href: https://artifacts.apis.io/nizlo-com/well-known/nizlo-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/nizlo-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/nizlo-com/hosts/nizlo-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/nizlo-com-hosts.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://nizlo.com/terms
- group: auth
  title: ''
  type: Security
  url: https://nizlo.com/security
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://nizlo.com/privacy
- group: start
  title: ''
  type: Login
  url: https://nizlo.com/login
- group: start
  title: ''
  type: GettingStarted
  url: https://nizlo.com/guides/msp-client-onboarding-checklist
- group: auth
  href: https://artifacts.apis.io/nizlo-com/security/nizlo-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/nizlo-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://nizlo.com/
- group: docs
  title: ''
  type: Documentation
  url: https://nizlo.com/rmm-api
- group: commercial
  title: ''
  type: Pricing
  url: https://nizlo.com/pricing
- group: operate
  title: ''
  type: Support
  url: https://nizlo.com/support
- group: docs
  title: ''
  type: Documentation
  url: https://nizlo.com/rmm-api
- group: commercial
  href: https://artifacts.apis.io/nizlo-com/terms/nizlo-com-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/nizlo-com-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/nizlo-com/privacy/nizlo-com-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/nizlo-com-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/nizlo-com/eligibility/nizlo-com-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/nizlo-com-eligibility.yml
created: '2026-11-05'
description: Nizlo is an earlier-stage, Windows-first remote monitoring and management (RMM) platform for MSPs and IT teams. It offers public flat monthly pricing, unlimited RMM endpoints, and a self‑serve 14‑day trial. The service enables monitoring, patching, automation, and remote support of Windows endpoints from a single console, targeting managed service providers and internal IT departments.
image: https://nizlo.com/opengraph-image
json_schemas:
- name: Alert
  property_count: 9
  slug: nizlo-com-alert
- name: AuthContext
  property_count: 7
  slug: nizlo-com-auth-context
- name: Customer
  property_count: 5
  slug: nizlo-com-customer
- name: Device
  property_count: 9
  slug: nizlo-com-device
- name: PlanCatalog
  property_count: 5
  slug: nizlo-com-plan-catalog
- name: Site
  property_count: 6
  slug: nizlo-com-site
jsonld:
- class_count: 6
  name: Nizlo Com Context
  property_count: 30
  slug: nizlo-com-context
layout: provider
modified: '2026-12-06'
name: Nizlo
nav: Providers
network: true
overview: 'Nizlo publishes 2 API contracts, indexed on the [APIs.io](https://apis.io/) network as 7 APIs, including Alerts API, Customers API, Devices API, and 4 more. Tagged areas include Company, RMM, Remote Monitoring, MSP, and Windows.


  The Nizlo catalog on APIs.io includes 1 event-driven AsyncAPI specification, 1 JSON-LD context, and 1 Spectral governance ruleset.


  Nizlo''s developer surface includes authentication, getting-started guide, documentation, pricing, support, and 27 more developer resources.'
plans:
- name: Nizlo Plans Pricing
  plan_count: 3
  slug: nizlo-com-plans-pricing
random_paper: 0
rate_limits:
- limit_count: 0
  name: Nizlo Rate Limits
  slug: nizlo-com-rate-limits
rules:
- authorship: generated
  effective_rule_count: 102
  extends:
  - spectral:oas
  name: Nizlo API Rules
  rule_count: 61
  severity_counts:
    error: 58
    hint: 0
    info: 2
    warn: 1
  slug: nizlo-com-rules
score:
  band: strong
  composite: 57.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.53
      facet: regulatory
      mean: 15.1
      score: 32.0
      weight: 0.15
    base: 54.66
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 57.19
  coverage:
    artifact_dirs: 31
    catalog_earned: 74.8
    catalog_earned_first_party: 12.0
    catalog_gap: 40.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 72.3
    contract_governance: 22.0
    contract_quality: 72.9
    developer_ergonomics: 37.2
    discoverability: 91.1
    operational_transparency: 21.4
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 57.2
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 1
      marker_coverage: 100.0
      total: 8
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 32.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: this provider''s published contracts declare no write operations, and a read-only API cannot create-or-update. Excluded from the denominator, not zeroed.'
    reason: read_only
security:
- kind: authentication
  name: Nizlo Authentication
  slug: nizlo-com-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: Nizlo Domain Security
  slug: nizlo-com-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Nizlo Vulnerability Disclosure
  slug: nizlo-com-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: nizlo-com
tags:
- Company
- RMM
- Remote Monitoring
- MSP
- Windows
website: https://nizlo.com/
---
