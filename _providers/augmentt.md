---
access_model:
  confidence: medium
  label: Freemium
  onboarding: unknown
  pricing: freemium
  public: false
  source:
  - pricing
  - docs
  trial: true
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
    dry_run_mode: na
    dynamic_client_registration: false
    error_semantics: derived
    event_surface_described: false
    idempotency: na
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
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: na
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 27.9
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Augmentt Discover provides SaaS discovery and Shadow IT detection capabilities for MSPs, identifying all cloud applications used across managed client environments.
  name: Augmentt Discover
  slug: augmentt-discover
- description: Augmentt Optimize tracks SaaS usage and spend across client environments to identify unused licenses, redundant applications, and cost savings opportunities for MSPs.
  name: Augmentt Optimize
  slug: augmentt-optimize
- description: Augmentt Engage provides SaaS administration, management, and automation capabilities allowing MSPs to centralize SaaS security policy enforcement and user lifecycle management across Microsoft 365 an
  name: Augmentt Engage
  slug: augmentt-engage
- baseURL: https://api.augmentt.com
  baseurl_source: declared
  description: Companies (tenants) configured under Configuration > Companies in the Augmentt portal.
  name: Augmentt Customers API
  phrasing_intents:
  - id: listCustomers
    intent: List active customers
    question: Which companies are active under my organization?
  - id: getCustomer
    intent: Get one customer
    question: What are the details of a single company?
  phrasing_ops: 2
  slug: augmentt-customers-api
- baseURL: https://api.augmentt.com
  baseurl_source: declared
  description: Augmentt module license consumption and Microsoft 365 licensing reports.
  name: Augmentt Licensing API
  phrasing_intents:
  - id: listCustomerLicenses
    intent: List Augmentt module seat consumption per customer
    question: How many Secure, Engage and Discover seats am I consuming across all my customers?
  - id: getCustomerLicenses
    intent: Get Augmentt module seat consumption for one customer
    question: How many Augmentt seats does a specific customer have?
  - id: getMicrosoftLicenseReportAllCompanies
    intent: Get the Microsoft 365 license report across all companies
    question: What is the Microsoft 365 license roll-up across all my customers?
  - id: getMicrosoftLicenseReport
    intent: Get the Microsoft 365 license report for one company
    question: What Microsoft 365 licenses does one customer have, and when do their subscriptions renew?
  phrasing_ops: 4
  slug: augmentt-licensing-api
- baseURL: https://api.augmentt.com
  baseurl_source: declared
  description: MFA, security posture, threat and summary reporting for managed tenants.
  name: Augmentt Security Reports API
  phrasing_intents:
  - id: getMfaReportAllCompanies
    intent: Get the MFA report for all companies
    question: What MFA configuration mix do all my customers have?
  - id: getMfaReport
    intent: Get the MFA report for one company
    question: Which employees at a single customer are registered for MFA?
  - id: getPostureReportAllCompanies
    intent: Get the security posture report for all companies
    question: What is the overall security posture across all my customers?
  - id: getPostureReport
    intent: Get the security posture report for one company
    question: What posture recommendations does one customer have?
  - id: getThreatReport
    intent: Get the threat report for one company
    question: How many risk detections did one customer have in the last 90 days?
  - id: getSummaryReport
    intent: Get the summary report for one company
    question: How many prevented incidents did one customer have?
  phrasing_ops: 6
  slug: augmentt-security-reports-api
artifact_total: 35
common:
- group: commercial
  href: https://artifacts.apis.io/augmentt/finops/augmentt-finops.yml
  title: ''
  type: FinOps
  url: finops/augmentt-finops.yml
- group: auth
  href: https://artifacts.apis.io/augmentt/security/augmentt-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/augmentt-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/augmentt/security/augmentt-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/augmentt-domain-security.yml
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/Augmentt
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/augmentt
- group: company
  title: ''
  type: Website
  url: https://www.augmentt.com
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.augmentt.com/privacy-policy/
- group: operate
  title: ''
  type: Contact
  url: https://www.augmentt.com/contact/
- group: company
  title: ''
  type: Blog
  url: https://www.augmentt.com/blog/
- group: commercial
  title: ''
  type: Pricing
  url: https://www.augmentt.com/pricing/
- group: build
  title: ''
  type: Integrations
  url: https://www.augmentt.com/integrations/
- group: docs
  title: ''
  type: Documentation
  url: https://support.augmentt.com/kb/en
- group: start
  title: ''
  type: DeveloperPortal
  url: https://support.augmentt.com/kb/en/augmentt-api-548051
- group: docs
  title: ''
  type: APIReference
  url: https://support.augmentt.com/kb/en/augmentt-api-548051
- group: start
  title: ''
  type: GettingStarted
  url: https://support.augmentt.com/kb/en/getting-started-548027
- group: operate
  title: ''
  type: Support
  url: https://support.augmentt.com/kb/en/submit-a-support-ticket-377576
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.augmentt.com/subscription-agreement/
- group: start
  title: ''
  type: SignUp
  url: https://www.augmentt.com/free-sign-up/
- group: operate
  title: ''
  type: Roadmap
  url: https://www.augmentt.com/product-roadmap/
- group: operate
  title: ''
  type: StatusPage
  url: https://status.augmentt.com/
- group: design
  href: https://artifacts.apis.io/augmentt/lifecycle/augmentt-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/augmentt-lifecycle.yml
- group: operate
  title: ''
  type: ChangeLog
  url: https://www.augmentt.com/blog/category/product/
- group: auth
  title: ''
  type: Security
  url: https://www.augmentt.com/responsible-disclosure-policy/
- group: auth
  title: ''
  type: TrustCenter
  url: https://trust.augmentt.com/
- group: auth
  href: https://artifacts.apis.io/augmentt/security/augmentt-trust-center.yml
  title: ''
  type: Compliance
  url: security/augmentt-trust-center.yml
- group: design
  href: https://artifacts.apis.io/augmentt/conformance/augmentt-conformance.yml
  title: ''
  type: Conformance
  url: conformance/augmentt-conformance.yml
- group: auth
  href: https://artifacts.apis.io/augmentt/authentication/augmentt-authentication.yml
  title: ''
  type: Authentication
  url: authentication/augmentt-authentication.yml
- group: design
  href: https://artifacts.apis.io/augmentt/errors/augmentt-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/augmentt-problem-types.yml
- group: design
  href: https://artifacts.apis.io/augmentt/conventions/augmentt-conventions.yml
  title: ''
  type: Conventions
  url: conventions/augmentt-conventions.yml
- group: design
  href: https://artifacts.apis.io/augmentt/data-model/augmentt-data-model.yml
  title: ''
  type: DataModel
  url: data-model/augmentt-data-model.yml
- group: build
  href: https://artifacts.apis.io/augmentt/packages/augmentt-packages.yml
  title: ''
  type: Packages
  url: packages/augmentt-packages.yml
- group: operate
  href: https://artifacts.apis.io/augmentt/rate-limits/augmentt-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/augmentt-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/augmentt/plans/augmentt-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/augmentt-plans-pricing.yml
- group: other
  href: https://artifacts.apis.io/augmentt/overlays/augmentt-api-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/augmentt-api-overlay.yaml
- group: agent
  href: https://artifacts.apis.io/augmentt/mcp/augmentt-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/augmentt-mcp.yml
- group: agent
  href: https://artifacts.apis.io/augmentt/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: agent
  title: ''
  type: LLMsTxt
  url: https://augmentt.com/llms.txt
- group: company
  title: ''
  type: Careers
  url: https://www.augmentt.com/careers/
- group: company
  title: ''
  type: Newsroom
  url: https://www.augmentt.com/newsroom/
- group: commercial
  href: https://artifacts.apis.io/augmentt/terms/augmentt-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/augmentt-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/augmentt/privacy/augmentt-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/augmentt-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/augmentt/compliance/augmentt-compliance.yml
  title: ''
  type: Attestations
  url: compliance/augmentt-compliance.yml
- group: other
  href: https://artifacts.apis.io/augmentt/eligibility/augmentt-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/augmentt-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/augmentt/ai-preferences/augmentt-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/augmentt-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/augmentt/data-license/augmentt-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/augmentt-data-license.yml
created: '2026-03-27'
description: Augmentt is a Canadian software company (Kanata, Ontario) whose platform gives managed service providers one place to run Microsoft 365 across every client tenant. It combines SaaS and Shadow IT discovery, Microsoft 365 license and spend optimization, user lifecycle automation, Intune device baselines, and a framework-mapped security posture engine that measures each tenant against CIS Microsoft 365 Foundations, CISA SCuBA, NIST CSF 2.0, Essential Eight, CMMC and HIPAA. It integrates with the PSA and RMM tools MSPs already run, including ConnectWise and N-able, and is distributed through the Pax8 marketplace. Augmentt publishes a read-only reporting API - twelve GET endpoints across three regional hosts - that lets partners pull customer, license, MFA, posture, threat and summary report data into their own BI, PSA or billing systems.
features:
- description: Manage SaaS applications across multiple client tenants from a single MSP dashboard with hierarchical access control.
  name: Multi-Tenant Management
- description: Automatically discover all cloud applications in use across client environments including Shadow IT not approved by IT.
  name: SaaS Discovery
- description: Track license utilization, identify unused seats, and generate recommendations to reduce SaaS spend across clients.
  name: License Optimization
- description: Enforce security policies across SaaS applications including MFA requirements, conditional access, and app permissions.
  name: SaaS Security Policies
- description: Automate user onboarding and offboarding across SaaS applications when employees join or leave client organizations.
  name: User Lifecycle Management
- description: Integrate discovery and optimization data with PSA platforms for automated billing and service delivery.
  name: PSA Integration
finops:
- has_sources: true
  method: derived
  name: Augmentt Finops
  primary_unit: subscription at minimum seat volume
  service_category: ''
  slug: augmentt-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/augmentt.png
integrations:
- description: Native integration with ConnectWise PSA for automated ticketing and billing based on SaaS discovery and license data.
  name: ConnectWise
- description: Integration with N-able RMM for combined endpoint and SaaS management visibility for MSPs.
  name: N-able
- description: Deep integration with Microsoft 365 tenant data for SaaS license, usage, and security policy management.
  name: Microsoft 365
- description: Augmentt data surfaced in CloudRadial customer portal for self-service SaaS app visibility.
  name: CloudRadial
layout: provider
mcp_servers:
- description: Augmentt ships no MCP server. Searched the company site, the customer knowledge base, npm, PyPI and the public MCP registries on 2026-09-14 and found nothing first-party; the GitHub account github.com
  name: Augmentt MCP Server
  slug: augmentt-mcp-yml
modified: '2026-09-14'
name: Augmentt
nav: Providers
network: true
overview: 'Augmentt publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 6 APIs, including Customers API, Licensing API, Security Reports API, and 3 more. Tagged areas include MSP, Microsoft 365, SaaS Management, SaaS Security, and Shadow IT.


  The Augmentt catalog on APIs.io includes 1 Spectral governance ruleset.


  Augmentt''s developer surface includes engineering blog, pricing, documentation, API reference, getting-started guide, support, signup flow, and 38 more developer resources.'
plans:
- name: Augmentt Plans Pricing
  plan_count: 6
  slug: augmentt-plans-pricing
- name: Augmentt Price Estimates
  plan_count: 0
  slug: augmentt-price-estimates
random_paper: 29
rate_limits:
- limit_count: 0
  name: Augmentt Rate Limits
  slug: augmentt-rate-limits
rules:
- authorship: generated
  effective_rule_count: 97
  extends:
  - spectral:oas
  name: Augmentt API Rules
  rule_count: 56
  severity_counts:
    error: 54
    hint: 0
    info: 1
    warn: 1
  slug: augmentt-rules
score:
  band: strong
  composite: 54.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 3.24
      facet: regulatory
      mean: 15.1
      score: 36.7
      weight: 0.15
    base: 51.14
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 54.38
  coverage:
    artifact_dirs: 36
    catalog_earned: 56.5
    catalog_earned_first_party: 12.0
    catalog_gap: 58.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 100.0
    contract_governance: 13.6
    contract_quality: 17.2
    developer_ergonomics: 57.6
    discoverability: 75.0
    operational_transparency: 47.6
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - canada
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
  previous_composite: 54.4
  provenance:
    conformance: first-party
    contracts:
      callable: 100.0
      derived: 3
      marker_coverage: 100.0
      total: 3
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    jurisdictions:
    - jurisdiction: EU
      standard: gdpr
    jurisdictions_satisfied: 1
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 36.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: this provider''s published contracts declare no write operations, and a read-only API cannot create-or-update. Excluded from the denominator, not zeroed.'
    reason: read_only
screenshot: https://apis.io/screenshots/augmentt/augmentt-2026-07-25T201708.png
security:
- kind: authentication
  name: Augmentt Authentication
  slug: augmentt-authentication
  summary_line: 0 schemes
- kind: domain-security
  name: Augmentt Domain Security
  slug: augmentt-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Augmentt Vulnerability Disclosure
  slug: augmentt-vulnerability-disclosure
  summary_line: Hackerone
- kind: trust-center
  name: Augmentt Trust Center
  slug: augmentt-trust-center
  summary_line: SOC 2 Type 2, GDPR
skill_count: 3
skills:
- name: augmentt-license-waste-review
  slug: augmentt-license-waste-review
  url: https://artifacts.apis.io/augmentt/skills/augmentt-license-waste-review.md
- name: augmentt-mfa-gap-sweep
  slug: augmentt-mfa-gap-sweep
  url: https://artifacts.apis.io/augmentt/skills/augmentt-mfa-gap-sweep.md
- name: augmentt-tenant-security-posture-brief
  slug: augmentt-tenant-security-posture-brief
  url: https://artifacts.apis.io/augmentt/skills/augmentt-tenant-security-posture-brief.md
slug: augmentt
solutions:
- description: Package and deliver SaaS management as a managed service offering including discovery, optimization, and security monitoring.
  name: MSP SaaS Management Service
- description: Extend M365 security posture management with SaaS-specific controls, policy enforcement, and compliance reporting.
  name: Microsoft 365 Security
tags:
- MSP
- Microsoft 365
- SaaS Management
- SaaS Security
- Shadow IT
- Security Posture
- Compliance
- License Management
- Multi-Tenant
- Reporting
use_cases:
- description: Identify and eliminate wasted SaaS spend by discovering unused licenses and redundant applications across client portfolios.
  name: SaaS Spend Management
- description: Detect and manage unsanctioned cloud applications to reduce security risk and enforce acceptable use policies.
  name: Shadow IT Control
- description: Manage M365 licenses, security settings, and user access across all client tenants from a unified MSP console.
  name: Microsoft 365 Management
- description: Automate secure offboarding of departing employees by revoking access to all SaaS applications simultaneously.
  name: Employee Offboarding
website: https://www.augmentt.com
---
