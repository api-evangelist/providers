---
access_model:
  confidence: medium
  label: Paid
  onboarding: unknown
  pricing: paid
  public: false
  source:
  - plans
  - rate-limits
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
    markdown_negotiation: true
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
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 3.1
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: ApiShare provides a unified catalog of APIs, applications, assets, MCP servers, and AI agents with role-based visibility, configurable lifecycle workflows, subscription management, and built-in audita
  name: ApiShare
  slug: apishare
artifact_total: 28
common:
- group: commercial
  href: https://artifacts.apis.io/apishare/finops/apishare-finops.yml
  title: ''
  type: FinOps
  url: finops/apishare-finops.yml
- group: company
  title: ''
  type: Website
  url: https://www.apishare.cloud/
- group: auth
  href: https://artifacts.apis.io/apishare/security/apishare-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/apishare-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/apishare/security/apishare-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/apishare-trust-center.yml
- group: design
  href: https://artifacts.apis.io/apishare/conformance/apishare-conformance.yml
  title: ''
  type: Conformance
  url: conformance/apishare-conformance.yml
- group: auth
  title: ''
  type: Compliance
  url: https://www.apishare.cloud/certifications
- group: design
  href: https://artifacts.apis.io/apishare/lifecycle/apishare-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/apishare-lifecycle.yml
- group: operate
  href: https://artifacts.apis.io/apishare/changelog/apishare-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/apishare-changelog.yml
- group: commercial
  href: https://artifacts.apis.io/apishare/plans/apishare-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/apishare-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/apishare/rate-limits/apishare-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/apishare-rate-limits.yml
- group: agent
  href: https://artifacts.apis.io/apishare/llms/apishare-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/apishare-llms.txt
- group: operate
  title: ''
  type: Support
  url: https://www.apishare.cloud/contacts
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.apishare.cloud/privacy
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/72734885
- group: docs
  title: ''
  type: Documentation
  url: https://www.apishare.cloud/documentation-2.1
- group: commercial
  title: ''
  type: Pricing
  url: https://www.apishare.cloud/pricing
- group: company
  title: ''
  type: Blog
  url: https://www.apishare.cloud/blog
- group: operate
  title: ''
  type: ReleaseNotes
  url: https://www.apishare.cloud/release-note
- group: operate
  title: ''
  type: Contact
  url: https://www.apishare.cloud/contacts
- group: other
  href: https://artifacts.apis.io/apishare/compliance/apishare-compliance.yml
  title: ''
  type: Attestations
  url: compliance/apishare-compliance.yml
created: '2025-01-08'
description: ApiShare is an API governance platform that provides a unified operational model for API lifecycle management, access control, catalog management, and asset reuse across organizations. It operates as a native component of an Internal Developer Platform, enabling self-service, standardized, and secure API governance without replacing existing systems.
features:
- description: Active catalog of APIs, applications, assets, MCP servers, and AI agents with role-based visibility.
  name: Unified API Catalog
- description: Full digital product lifecycle governance from design through retirement with version control.
  name: Lifecycle Management
- description: Configurable workflows for product lifecycle, usage approvals, and ownership management.
  name: Workflow Orchestration
- description: Structured request approval workflows with automated keyset management, key rotation, grace periods, and revocation.
  name: Subscription Management
- description: Role-based permissions and catalog visibility controls defining who can view digital products.
  name: Access Control
- description: Built-in auditability and evidence collection by design.
  name: Traceability and Audit
- description: Exposes digital products in governed, structured format for AI agent consumption.
  name: AI-Ready Architecture
- description: Interactive API testing directly from the portal with live documentation.
  name: Live API Testing
- description: AI-powered assistant for creating OpenAPI specifications.
  name: AI-Powered Agent Design Expert
- description: Public API discovery and showcase functionality for external consumers.
  name: Public Marketplace Showcase
finops:
- has_sources: false
  method: generated
  name: ApiShare Finops
  primary_unit: request
  service_category: API
  slug: apishare-finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/apishare.png
integrations:
- description: Connector for governing APIs managed through the Boomi API Management gateway.
  name: Boomi API Management
- description: Connector for governing APIs managed through the Red Hat 3scale API gateway.
  name: Red Hat 3scale
- description: Integration with Microsoft Azure API Gateway for unified governance.
  name: Microsoft Azure API Management
- description: Connector for governing APIs managed through the Kong API gateway.
  name: Kong
- description: Identity provider integration for authentication and authorization.
  name: Microsoft Azure Entra ID
- description: Open-source identity provider integration for authentication.
  name: KeyCloak
- description: Enterprise identity provider integration for access management.
  name: Oracle Access Management
layout: provider
modified: '2026-04-19'
name: ApiShare
nav: Providers
network: true
overview: 'ApiShare is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include API Governance, API Lifecycle, API Management, Catalog, and Governance.


  ApiShare''s developer surface includes changelog, support, documentation, pricing, engineering blog, release notes, and 14 more developer resources.'
plans:
- name: ApiShare Plans Pricing
  plan_count: 2
  slug: apishare-plans-pricing
random_paper: 5
rate_limits:
- limit_count: 0
  name: ApiShare Rate Limits
  slug: apishare-rate-limits
score:
  band: emerging
  composite: 25.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.01
      facet: regulatory
      mean: 15.1
      score: 15.2
      weight: 0.15
    base: 25.55
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 25.57
  coverage:
    artifact_dirs: 17
    catalog_earned: 40.0
    catalog_earned_first_party: 8.0
    catalog_gap: 75.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 51.1
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 27.9
    discoverability: 57.1
    operational_transparency: 14.3
  previous_composite: 25.6
  provenance:
    conformance: first-party
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 15.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/apishare/apishare-2026-06-20T172257.png
security:
- kind: domain-security
  name: ApiShare Domain Security
  slug: apishare-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: trust-center
  name: ApiShare Trust Center
  slug: apishare-trust-center
  summary_line: ISO 9001, ISO/IEC 27001, ISO/IEC 27017, ISO/IEC 27018, ISO 37001, ISO 45001, ISO 14001
slug: apishare
tags:
- API Governance
- API Lifecycle
- API Management
- Catalog
- Governance
- Internal Developer Platform
- Platform
use_cases:
- description: Enforce API policies, track lifecycle changes, and ensure compliance without slowing down development teams.
  name: API Governance at Scale
- description: Operate as a native governance component within an existing Internal Developer Platform.
  name: Internal Developer Platform Integration
- description: Apply governance to non-human users including AI agents consuming APIs and MCP servers.
  name: AI Agent Governance
- description: Govern APIs and digital products across multiple organizational domains with consistent policies.
  name: Multi-Domain Governance
- description: Manage consumer subscriptions, approvals, and keyset lifecycle for API access control.
  name: API Access Management
website: https://www.apishare.cloud/
---
