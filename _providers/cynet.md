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
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: false
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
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
    protected_resource_metadata: verified
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 18.3
  scored_at: '2026-12-26'
api_count: 2
apis:
- description: REST API for the Cynet 360 SaaS platform (V3). Provides programmatic access to alerts, hosts and host groups, remediation actions, scans, and account/token operations. Authenticated with a tenant-scop
  name: Cynet 360 API (SaaS V3)
  slug: cynet-360-api-saas-v3
- description: REST API for the on-premises Cynet 360 deployment (V1). Documents authentication (get token), Cynet APIs for hosts, network, and client web API operations. Access-token based authentication using Cyne
  name: Cynet 360 API (On-Prem V1)
  slug: cynet-360-api-on-prem-v1
artifact_total: 8
common:
- group: commercial
  href: https://artifacts.apis.io/cynet/plans/cynet-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/cynet-plans-pricing.yml
- group: company
  title: ''
  type: BlogRSS
  url: https://www.cynet.com/blog/feed/
- group: company
  title: ''
  type: Website
  url: https://cynet.com
- group: start
  title: ''
  type: Portal
  url: https://portal.cynet.com
- group: docs
  title: ''
  type: Documentation
  url: https://help.api.cynet.com/docs/API-V3/9g00cv3m8b10g-cynet-api-documentation
- group: docs
  title: ''
  type: APIReference
  url: https://help.api.cynet.com/docs/API-V3/9g00cv3m8b10g-cynet-api-documentation
- group: start
  title: ''
  type: GettingStarted
  url: https://help.api.cynet.com/docs/cynet/iah0dsbmetd0e-welcome-to-cynet-api-reference
- group: operate
  title: ''
  type: Support
  url: https://help.cynet.com
- group: company
  title: ''
  type: Blog
  url: https://www.cynet.com/blog/
- group: commercial
  title: ''
  type: Pricing
  url: https://www.cynet.com/packages/
- group: start
  title: ''
  type: SignUp
  url: https://www.cynet.com/request-a-demo/
- group: start
  title: ''
  type: Login
  url: https://portal.cynet.com
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.cynet.com/terms-of-use/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.cynet.com/privacy-policy/
- group: operate
  title: ''
  type: StatusPage
  url: https://cynet.statuspage.io
- group: operate
  title: ''
  type: ChangeLog
  url: https://www.cynet.com/whats-new/
- group: auth
  title: ''
  type: TrustCenter
  url: https://www.cynet.com/cynet-trust-center/
- group: auth
  title: ''
  type: Compliance
  url: https://www.cynet.com/cynet-trust-center/
- group: auth
  href: https://artifacts.apis.io/cynet/authentication/cynet-authentication.yml
  title: ''
  type: Authentication
  url: authentication/cynet-authentication.yml
- group: design
  href: https://artifacts.apis.io/cynet/conventions/cynet-conventions.yml
  title: ''
  type: Conventions
  url: conventions/cynet-conventions.yml
- group: design
  href: https://artifacts.apis.io/cynet/conformance/cynet-conformance.yml
  title: ''
  type: Conformance
  url: conformance/cynet-conformance.yml
- group: design
  href: https://artifacts.apis.io/cynet/lifecycle/cynet-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/cynet-lifecycle.yml
- group: operate
  href: https://artifacts.apis.io/cynet/changelog/cynet-changelog.yml
  title: Cynet product & API changelog
  type: ChangeLog
  url: changelog/cynet-changelog.yml
- group: auth
  href: https://artifacts.apis.io/cynet/security/cynet-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/cynet-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/cynet/security/cynet-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/cynet-vulnerability-disclosure.yml
- group: auth
  title: ''
  type: Security
  url: https://www.cynet.com/cynet-trust-center/
- group: auth
  href: https://artifacts.apis.io/cynet/security/cynet-trust-center.yml
  title: Cynet trust center artifact
  type: TrustCenter
  url: security/cynet-trust-center.yml
- group: agent
  href: https://artifacts.apis.io/cynet/llms/cynet-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/cynet-llms.txt
- group: commercial
  href: https://artifacts.apis.io/cynet/terms/cynet-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/cynet-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/cynet/privacy/cynet-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/cynet-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/cynet/compliance/cynet-compliance.yml
  title: ''
  type: Attestations
  url: compliance/cynet-compliance.yml
- group: other
  href: https://artifacts.apis.io/cynet/eligibility/cynet-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/cynet-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/cynet/data-license/cynet-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/cynet-data-license.yml
created: '2026-07-17'
description: Cynet is a unified, AI-powered cybersecurity platform built for MSPs and lean IT/security teams that consolidates endpoint (EDR/EPP), network, email, cloud/SaaS, mobile, and identity protection into a single agent and console. Its CyAI machine-learning engine automatically detects and remediates the majority of threats, CyOps delivers 24x7 managed detection and response, and built-in SOAR playbooks automate response across 80+ pre-built integrations. Cynet exposes a REST API (Cynet 360) for programmatic access to alerts, hosts, remediation, scanning, and account operations, offered as an On-Prem V1 API and a SaaS V3 API, authenticated with a tenant-scoped access token. This profile was surfaced as a portfolio company of Norwest Venture Partners and enriched by the API Evangelist pipeline.
finops:
- has_sources: true
  method: derived
  name: Cynet Finops
  primary_unit: ''
  service_category: ''
  slug: cynet-finops
  template: true
image: https://www.cynet.com/wp-content/uploads/2025/06/cn-favicon-150x150.png
layout: provider
modified: '2026-10-06'
name: Cynet
nav: Providers
network: true
overview: 'Cynet is listed with 2 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Cybersecurity, Security, XDR, and Endpoint Detection and Response.


  Cynet''s developer surface includes developer portal, documentation, API reference, getting-started guide, support, engineering blog, pricing, and 26 more developer resources.'
plans:
- name: Cynet Plans Pricing
  plan_count: 3
  slug: cynet-plans-pricing
random_paper: 27
score:
  band: developing
  composite: 44.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 3.08
      facet: regulatory
      mean: 15.1
      score: 35.6
      weight: 0.15
    base: 41.3
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 44.37
  coverage:
    artifact_dirs: 22
    catalog_earned: 49.0
    catalog_earned_first_party: 12.0
    catalog_gap: 66.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 83.0
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 51.2
    discoverability: 73.2
    operational_transparency: 38.1
  previous_composite: 44.4
  provenance:
    conformance: first-party
  regulatory:
    applies: true
    jurisdictions:
    - jurisdiction: EU
      standard: dora
    - jurisdiction: EU
      standard: gdpr
    - jurisdiction: EU
      standard: nis2
    - jurisdiction: US
      standard: cmmc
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
screenshot: https://apis.io/screenshots/cynet/cynet-2026-07-25T211051.png
security:
- kind: authentication
  name: Cynet Authentication
  slug: cynet-authentication
  summary_line: apiKey · 1 scheme
- kind: domain-security
  name: Cynet Domain Security
  slug: cynet-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Cynet Vulnerability Disclosure
  slug: cynet-vulnerability-disclosure
  summary_line: contact published
- kind: trust-center
  name: Cynet Trust Center
  slug: cynet-trust-center
  summary_line: SOC 2 Type II, ISO 27001, GDPR, HIPAA, PCI DSS, NIST CSF, NIST 800-171, DFARS 7012, CMMC, DORA, NIS2, TX-RAMP Level 2
slug: cynet
tags:
- Company
- Cybersecurity
- Security
- XDR
- Endpoint Detection and Response
- MDR
- SOAR
- Endpoint Security
- Threat Detection
- Incident Response
- MSP
website: https://cynet.com
---
