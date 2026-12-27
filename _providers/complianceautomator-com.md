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
    auth_clarity: open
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
    mcp_registry_listing: hosted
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
    protected_resource_metadata: false
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 16.9
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Public, read-only, stateless MCP server (streamable HTTP, protocol 2025-03-26) for ComplianceAutomator products, supported compliance frameworks, guides, methodology and blog metadata. It does not exp
  name: ComplianceAutomator Public MCP
  slug: public-mcp
artifact_total: 8
common:
- group: commercial
  href: https://artifacts.apis.io/complianceautomator-com/plans/complianceautomator-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/complianceautomator-com-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/complianceautomator-com/conventions/complianceautomator-com-conventions.yml
  title: ''
  type: Conventions
  url: conventions/complianceautomator-com-conventions.yml
- group: auth
  title: ''
  type: Compliance
  url: https://www.complianceautomator.com/compliance
- group: auth
  href: https://artifacts.apis.io/complianceautomator-com/authentication/complianceautomator-com-authentication.yml
  title: ''
  type: Authentication
  url: authentication/complianceautomator-com-authentication.yml
- group: design
  href: https://artifacts.apis.io/complianceautomator-com/errors/complianceautomator-com-error-codes.yml
  title: ''
  type: ErrorCatalog
  url: errors/complianceautomator-com-error-codes.yml
- group: design
  href: https://artifacts.apis.io/complianceautomator-com/conformance/complianceautomator-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/complianceautomator-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/complianceautomator-com/mcp/complianceautomator-com-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/complianceautomator-com-mcp.yml
- group: other
  href: https://artifacts.apis.io/complianceautomator-com/hosts/complianceautomator-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/complianceautomator-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/complianceautomator-com/vendors/complianceautomator-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/complianceautomator-com-vendors.yml
- group: auth
  href: https://artifacts.apis.io/complianceautomator-com/security/complianceautomator-com-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/complianceautomator-com-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/complianceautomator-com/security/complianceautomator-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/complianceautomator-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.complianceautomator.com/
- group: company
  title: ''
  type: Blog
  url: https://www.complianceautomator.com/blog
- group: operate
  title: ''
  type: Support
  url: https://www.complianceautomator.com/contact
- group: operate
  title: ''
  type: FAQ
  url: https://www.complianceautomator.com/faq
- group: start
  title: ''
  type: SignUp
  url: https://www.complianceautomator.com/portal/subscribe
- group: start
  title: ''
  type: Login
  url: https://www.complianceautomator.com/portal/login
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.complianceautomator.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.complianceautomator.com/privacy
- group: commercial
  href: https://artifacts.apis.io/complianceautomator-com/terms/complianceautomator-com-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/complianceautomator-com-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/complianceautomator-com/privacy/complianceautomator-com-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/complianceautomator-com-privacy-policy.yml
created: '2026-11-04'
description: ComplianceAutomator is an audit-readiness workspace for SaaS startups and lean teams preparing for SOC 2, ISO 27001, HIPAA and GDPR. It organizes readiness tasks, evidence collection, team ownership and role-based auditor review in one portal, and sells generated policy documents and toolkits (such as a SOC 2 Starter Pack and GDPR Compliance Kit) as a structured baseline. The Launch membership is published at $49/month or $490/year with billing through Stripe. The company states it supports preparation and organization and does not replace an auditor, legal counsel or a continuous-monitoring platform.
image: https://www.complianceautomator.com/ca-logo.png
json_schemas:
- name: Complianceautomator Com Mcp Tools List
  property_count: 0
  slug: complianceautomator-com-mcp-tools-list
layout: provider
mcp_servers:
- description: Remote MCP server at www.complianceautomator.com over streamable HTTP; 9 tools listed.
  name: ComplianceAutomator Public MCP
  slug: complianceautomator-public-mcp
modified: '2026-11-04'
name: ComplianceAutomator
nav: Providers
network: true
overview: 'ComplianceAutomator is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Compliance, Audit Readiness, SOC 2, and ISO 27001.


  ComplianceAutomator''s developer surface includes authentication, engineering blog, support, FAQ, signup flow, and 16 more developer resources.'
plans:
- name: ComplianceAutomator Plans Pricing
  plan_count: 4
  slug: complianceautomator-com-plans-pricing
random_paper: 3
rate_limits:
- limit_count: 0
  name: ComplianceAutomator Rate Limits
  slug: complianceautomator-com-rate-limits
score:
  band: thin
  composite: 30.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.39
      facet: regulatory
      mean: 15.1
      score: 24.4
      weight: 0.15
    base: 29.46
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 30.86
  coverage:
    artifact_dirs: 19
    catalog_earned: 54.4
    catalog_earned_first_party: 12.0
    catalog_gap: 60.6
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 74.5
    contract_governance: 0.0
    contract_quality: 8.6
    developer_ergonomics: 27.9
    discoverability: 68.3
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 30.9
  provenance:
    conformance: first-party
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 24.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: ComplianceAutomator Authentication
  slug: complianceautomator-com-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: ComplianceAutomator Domain Security
  slug: complianceautomator-com-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: trust-center
  name: ComplianceAutomator Trust Center
  slug: complianceautomator-com-trust-center
  summary_line: SOC 2, ISO 27001, PCI DSS, HIPAA, GDPR
slug: complianceautomator-com
tags:
- Company
- Compliance
- Audit Readiness
- SOC 2
- ISO 27001
- HIPAA
- GDPR
- Governance Risk and Compliance
- Software-as-a-Service
website: https://www.complianceautomator.com/
---
