---
access_model:
  confidence: high
  label: Paid
  onboarding: unknown
  pricing: paid
  public: false
  source:
  - plans
  - authentication
  - rate-limits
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
    error_semantics: documented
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
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 8.1
  scored_at: '2026-12-26'
api_count: 2
apis:
- description: GraphQL API for MSPs covering clients, tickets, assets, users, invoices, knowledge base, and service catalog. US and EU data centers.
  name: SuperOps MSP GraphQL API
  slug: superops-msp-graphql-api
- description: GraphQL API for internal IT teams covering assets, tickets, users, knowledge base, service catalog, and IT documentation. US and EU data centers.
  name: SuperOps IT GraphQL API
  slug: superops-it-graphql-api
artifact_total: 11
common:
- group: commercial
  href: https://artifacts.apis.io/superops/plans/superops-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/superops-plans-pricing.yml
- group: company
  title: ''
  type: Website
  url: https://superops.com
- group: start
  title: ''
  type: DeveloperPortal
  url: https://developer.superops.com
- group: docs
  title: ''
  type: Documentation
  url: https://support.superops.com/en/collections/3666305-api-documentation
- group: start
  title: ''
  type: GettingStarted
  url: https://support.superops.com/en/articles/6632215-how-to-integrate-applications-using-superops-ai-graphql-apis
- group: operate
  title: ''
  type: Support
  url: https://support.superops.com
- group: company
  title: ''
  type: Blog
  url: https://superops.com/blog
- group: commercial
  title: ''
  type: Pricing
  url: https://superops.com/pricing
- group: start
  title: ''
  type: SignUp
  url: https://superops.com/signup
- group: commercial
  title: ''
  type: TermsOfService
  url: https://superops.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://superops.com/privacy
- group: operate
  title: ''
  type: StatusPage
  url: https://status.superops.com
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/superopsai
- group: auth
  href: https://artifacts.apis.io/superops/authentication/superops-authentication.yml
  title: ''
  type: Authentication
  url: authentication/superops-authentication.yml
- group: design
  href: https://artifacts.apis.io/superops/conventions/superops-conventions.yml
  title: ''
  type: Conventions
  url: conventions/superops-conventions.yml
- group: operate
  href: https://artifacts.apis.io/superops/rate-limits/superops-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/superops-rate-limits.yml
- group: design
  href: https://artifacts.apis.io/superops/errors/superops-error-codes.yml
  title: ''
  type: ErrorCatalog
  url: errors/superops-error-codes.yml
- group: design
  href: https://artifacts.apis.io/superops/lifecycle/superops-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/superops-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/superops/conformance/superops-conformance.yml
  title: ''
  type: Conformance
  url: conformance/superops-conformance.yml
- group: auth
  title: ''
  type: Compliance
  url: https://superops.com/security
- group: auth
  href: https://artifacts.apis.io/superops/security/superops-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/superops-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/superops/security/superops-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/superops-vulnerability-disclosure.yml
- group: auth
  title: ''
  type: Security
  url: https://superops.com/security/responsible-disclosure
- group: auth
  href: https://artifacts.apis.io/superops/security/superops-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/superops-domain-security.yml
- group: operate
  href: https://artifacts.apis.io/superops/changelog/superops-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/superops-changelog.yml
- group: agent
  href: https://artifacts.apis.io/superops/mcp/superops-mcp.yml
  title: ''
  type: X-MCPServerCandidate
  url: mcp/superops-mcp.yml
- group: agent
  href: https://artifacts.apis.io/superops/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: agent
  href: https://artifacts.apis.io/superops/llms/superops-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/superops-llms.txt
- group: commercial
  href: https://artifacts.apis.io/superops/terms/superops-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/superops-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/superops/privacy/superops-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/superops-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/superops/compliance/superops-compliance.yml
  title: ''
  type: Attestations
  url: compliance/superops-compliance.yml
- group: other
  href: https://artifacts.apis.io/superops/eligibility/superops-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/superops-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/superops/ai-preferences/superops-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/superops-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/superops/data-license/superops-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/superops-data-license.yml
created: '2026-07-17'
description: SuperOps is a unified PSA (Professional Services Automation) and RMM (Remote Monitoring and Management) platform for managed service providers (MSPs) and internal IT teams, spanning service desk and ticketing, endpoint monitoring, patch management, asset and IT documentation, project management, billing and invoicing, and AI-assisted operations. SuperOps exposes a public GraphQL API with separate MSP and IT surfaces across US and EU data centers, giving programmatic access to clients, tickets, assets, users, invoices, knowledge base, and service catalog data. Requests authenticate with a bearer API token plus a CustomerSubDomain header and are limited to 800 requests per minute.
finops:
- has_sources: true
  method: derived
  name: SuperOps Finops
  primary_unit: ''
  service_category: ''
  slug: superops-finops
  template: true
image: https://us-west-2.graphassets.com/AsRMKMrtKTFW6TGbr4KgUz/cmo8lbrrc1xga07n3l58jhure
layout: provider
modified: '2026-07-21'
name: SuperOps
nav: Providers
network: true
overview: 'SuperOps is listed with 2 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Company, It Management Software, PSA, RMM, and MSP.


  SuperOps'' developer surface includes documentation, getting-started guide, support, engineering blog, pricing, signup flow, authentication, and 27 more developer resources.'
plans:
- name: SuperOps Plans Pricing
  plan_count: 2
  slug: superops-plans-pricing
random_paper: 17
rate_limits:
- limit_count: 2
  name: SuperOps Rate Limits
  slug: superops-rate-limits
score:
  band: developing
  composite: 47.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 3.08
      facet: regulatory
      mean: 15.1
      score: 35.6
      weight: 0.15
    base: 44.08
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 47.15
  coverage:
    artifact_dirs: 29
    catalog_earned: 53.0
    catalog_earned_first_party: 16.0
    catalog_gap: 62.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 76.6
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 57.6
    discoverability: 73.2
    operational_transparency: 59.5
  previous_composite: 47.2
  provenance:
    conformance: first-party
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    jurisdictions:
    - jurisdiction: EU
      standard: gdpr
    - jurisdiction: US
      standard: hipaa
    jurisdictions_satisfied: 2
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 35.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/superops/superops-2026-09-02T161249.png
security:
- kind: authentication
  name: SuperOps Authentication
  slug: superops-authentication
  summary_line: http-bearer/apiKey · 2 schemes
- kind: domain-security
  name: SuperOps Domain Security
  slug: superops-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: SuperOps Vulnerability Disclosure
  slug: superops-vulnerability-disclosure
  summary_line: contact published
- kind: trust-center
  name: SuperOps Trust Center
  slug: superops-trust-center
  summary_line: SOC 2 Type 2, ISO 27001, HIPAA, GDPR
skill_count: 2
skills:
- name: Manage SuperOps clients and invoices
  slug: superops-manage-clients-and-invoices
  url: https://artifacts.apis.io/superops/skills/superops-manage-clients-and-invoices.md
- name: Manage SuperOps service desk tickets
  slug: superops-manage-tickets
  url: https://artifacts.apis.io/superops/skills/superops-manage-tickets.md
slug: superops
tags:
- Company
- It Management Software
- PSA
- RMM
- MSP
- Service Desk
- Endpoint Management
- IT Documentation
- GraphQL
website: https://superops.com
---
