---
access_model:
  confidence: high
  gated: none
  gated_source:
  - onboarding
  label: Freemium (free trial) · Self-serve signup
  onboarding: self-serve
  pricing: freemium
  public: false
  source:
  - plans
  - authentication
  - rate-limits
  - security
  trial: true
  try_now: true
agent_readiness:
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: false
    agentic_commerce: false
    auth_clarity: served
    cli: three_quarters
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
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
    operation_distinctiveness: na
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 27.5
  scored_at: '2026-12-26'
api_count: 2
apis:
- description: The tenant-scoped REST API behind the MontyCloud DAY2 platform. Requests are authenticated with an API key and API secret key issued in the DAY2 platform and are scoped to a tenant via the x-tenant-id
  name: MontyCloud DAY2 API
  slug: montycloud-day2-api
- description: 'MontyCloud''s hosted, remote Model Context Protocol server for the DAY2 platform. MontyCloud''s own MCP Server Security Statement places it at the api.montycloud.com endpoint, states it is cloud-hosted '
  name: MontyCloud CloudOps MCP Server
  slug: montycloud-cloudops-mcp-server
artifact_total: 11
common:
- group: operate
  href: https://artifacts.apis.io/montycloud/rate-limits/montycloud-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/montycloud-rate-limits.yml
- group: auth
  href: https://artifacts.apis.io/montycloud/security/montycloud-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/montycloud-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/montycloud/security/montycloud-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/montycloud-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://montycloud.com/
- group: docs
  title: ''
  type: Documentation
  url: https://support.montycloud.com/support/solutions
- group: operate
  title: ''
  type: Support
  url: https://support.montycloud.com/support/home
- group: company
  title: ''
  type: Blog
  url: https://montycloud.com/category/blog/
- group: company
  title: ''
  type: BlogRSS
  url: https://montycloud.com/feed/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/montycloud
- group: commercial
  title: ''
  type: Pricing
  url: https://montycloud.com/pricing/
- group: start
  title: ''
  type: SignUp
  url: https://montycloud.com/msp-free-trial/
- group: start
  title: ''
  type: Login
  url: https://app.montycloud.com/login
- group: commercial
  title: ''
  type: TermsOfService
  url: https://montycloud.com/wp-content/uploads/2025/10/2026.08-MontyCloud-Subscription-Terms.pdf
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://montycloud.com/wp-content/uploads/2025/09/platform-privacy-policy.pdf
- group: auth
  href: https://artifacts.apis.io/montycloud/conformance/montycloud-conformance.yml
  title: ''
  type: Compliance
  url: conformance/montycloud-conformance.yml
- group: design
  href: https://artifacts.apis.io/montycloud/conformance/montycloud-conformance.yml
  title: ''
  type: Conformance
  url: conformance/montycloud-conformance.yml
- group: auth
  title: ''
  type: Security
  url: https://montycloud.com/data-security-statement/
- group: auth
  href: https://artifacts.apis.io/montycloud/security/montycloud-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/montycloud-vulnerability-disclosure.yml
- group: build
  href: https://artifacts.apis.io/montycloud/packages/montycloud-packages.yml
  title: ''
  type: Packages
  url: packages/montycloud-packages.yml
- group: agent
  href: https://artifacts.apis.io/montycloud/llms/montycloud-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/montycloud-llms.txt
- group: agent
  href: https://artifacts.apis.io/montycloud/well-known/montycloud-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/montycloud-well-known.yml
- group: commercial
  href: https://artifacts.apis.io/montycloud/plans/montycloud-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/montycloud-plans-pricing.yml
- group: company
  title: ''
  type: Newsroom
  url: https://montycloud.com/company/newsroom/
- group: commercial
  href: https://artifacts.apis.io/montycloud/terms/montycloud-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/montycloud-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/montycloud/privacy/montycloud-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/montycloud-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/montycloud/compliance/montycloud-compliance.yml
  title: ''
  type: Attestations
  url: compliance/montycloud-compliance.yml
- group: other
  href: https://artifacts.apis.io/montycloud/eligibility/montycloud-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/montycloud-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/montycloud/ai-preferences/montycloud-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/montycloud-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/montycloud/data-license/montycloud-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/montycloud-data-license.yml
created: '2026-08-26'
description: 'MontyCloud is a Bellevue, Washington software company whose DAY2 platform is a no-code, autonomous CloudOps product for AWS-focused managed service providers and enterprise cloud teams. DAY2 connects to customer AWS (and Azure) accounts through a scoped cross-account IAM role and delivers multi-tenant inventory and discovery, AWS Well-Architected Framework Reviews, compliance and security bots, patching and server management, cost and AWS Billing Conductor reporting, MAP project tracking, blueprints and governance automation. The platform is programmable: MontyCloud publishes a first-party Python SDK and CLI (`day2` on PyPI) against a tenant-scoped REST API at api.montycloud.com, and ships a hosted CloudOps MCP Server so AI agents can drive cloud operations directly. MontyCloud is an AWS Cloud Operations Software Competency and AWS Built-in partner, is SOC 2 Type II audited and GDPR aligned, and also open-sources Moya, a multi-agent orchestration framework.'
finops:
- has_sources: true
  method: derived
  name: MontyCloud Finops
  primary_unit: server workload
  service_category: ''
  slug: montycloud-finops
  template: false
image: https://montycloud.com/wp-content/uploads/2025/07/full-color-favicon.svg
layout: provider
mcp_servers:
- description: MontyCloud ships a first-party, cloud-hosted MCP server for the DAY2 platform, marketed as the "CloudOps MCP Server" and surfaced in the product as MCP Integrations (Beta) inside the CloudOps Assistan
  name: MontyCloud CloudOps MCP Server
  slug: montycloud-cloudops-mcp-server
modified: '2026-08-26'
name: MontyCloud
nav: Providers
network: true
overview: 'MontyCloud is listed with 2 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Cloud, Cloud Operations, Amazon Web Services, Managed Service Providers, and Governance.


  MontyCloud''s developer surface includes documentation, support, engineering blog, pricing, signup flow, and 24 more developer resources.'
plans:
- name: MontyCloud Plans Pricing
  plan_count: 3
  slug: montycloud-plans-pricing
- name: MontyCloud Price Estimates
  plan_count: 0
  slug: montycloud-price-estimates
random_paper: 22
rate_limits:
- limit_count: 0
  name: MontyCloud Rate Limits
  slug: montycloud-rate-limits
score:
  band: developing
  composite: 43.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.7
      facet: regulatory
      mean: 15.1
      score: 33.1
      weight: 0.15
    base: 40.55
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 43.25
  coverage:
    artifact_dirs: 29
    catalog_earned: 52.0
    catalog_earned_first_party: 12.0
    catalog_gap: 63.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 100.0
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 44.2
    discoverability: 76.7
    operational_transparency: 14.3
  previous_composite: 43.3
  provenance:
    conformance: first-party
    mcp: first-party
  regulatory:
    applies: true
    jurisdictions:
    - jurisdiction: EU
      standard: gdpr
    jurisdictions_satisfied: 1
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 33.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/montycloud/montycloud-2026-09-02T150629.png
security:
- kind: authentication
  name: MontyCloud Authentication
  slug: montycloud-authentication
  summary_line: 3 schemes
- kind: domain-security
  name: MontyCloud Domain Security
  slug: montycloud-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: MontyCloud Vulnerability Disclosure
  slug: montycloud-vulnerability-disclosure
  summary_line: Hackerone
- kind: trust-center
  name: MontyCloud Trust Center
  slug: montycloud-trust-center
  summary_line: SOC 2, ISO 27001, PCI DSS, GDPR
slug: montycloud
tags:
- Cloud
- Cloud Operations
- Amazon Web Services
- Managed Service Providers
- Governance
- Compliance
- Cost Management
- Artificial Intelligence
- Agents
- MCP
- Multi-Tenant
- Infrastructure
website: https://montycloud.com/
---
