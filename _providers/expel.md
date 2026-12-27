---
access_model:
  confidence: low
  label: Free
  onboarding: unknown
  pricing: free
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
    rate_limit_signal: derived
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 0.6
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: The Expel Workbench API is a gated REST API used by customers and technology partners to integrate with the Expel MDR platform. The API powers ingest of signals from endpoint, cloud, SIEM, identity, a
  name: Expel Workbench API
  slug: expel-workbench-api
artifact_total: 27
common:
- group: commercial
  href: https://artifacts.apis.io/expel/plans/expel-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/expel-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/expel/rate-limits/expel-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/expel-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/expel/finops/expel-finops.yml
  title: ''
  type: FinOps
  url: finops/expel-finops.yml
- group: auth
  href: https://artifacts.apis.io/expel/security/expel-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/expel-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/expel/security/expel-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/expel-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/expel/security/expel-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/expel-domain-security.yml
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/expel
- group: company
  title: ''
  type: Website
  url: https://expel.com/
- group: start
  title: Expel Workbench
  type: Portal
  url: https://workbench.expel.io
- group: build
  title: ''
  type: Integrations
  url: https://expel.com/integrations/
- group: company
  title: ''
  type: Blog
  url: https://expel.com/blog/
- group: other
  title: ''
  type: Resources
  url: https://expel.com/resources/
- group: operate
  title: ''
  type: ContactSales
  url: https://expel.com/contact/
- group: company
  title: ''
  type: Careers
  url: https://expel.com/careers/
- group: company
  title: ''
  type: Partners
  url: https://expel.com/partners/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://expel.com/privacy-policy/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://expel.com/terms-of-use/
- group: agent
  title: ''
  type: LlmsText
  url: https://expel.com/llms.txt
- group: commercial
  href: https://artifacts.apis.io/expel/terms/expel-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/expel-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/expel/compliance/expel-compliance.yml
  title: ''
  type: Attestations
  url: compliance/expel-compliance.yml
- group: commercial
  href: https://artifacts.apis.io/expel/data-license/expel-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/expel-data-license.yml
created: '2026-05-23'
description: Expel is a managed detection and response (MDR) provider that delivers 24x7 security operations across endpoint, network, cloud, SaaS, identity, Kubernetes, and phishing surfaces. Customers and integration partners interact with Expel primarily through Workbench, Expel's investigation and case-management platform, which exposes a gated REST API for sending signals in from third-party tools and pulling alerts, investigations, and remediation actions back out into SIEMs, SOARs, and ticketing systems.
features:
- description: 24x7 managed detection and response across AWS, Azure, and Google Cloud
  name: MDR for Cloud
- description: Detection and response across Microsoft 365, Google Workspace, Okta, and other SaaS platforms
  name: MDR for SaaS
- description: Container and Kubernetes-aware detection and response
  name: MDR for Kubernetes
- description: Managed phishing triage, investigation, and remediation
  name: Phishing
- description: Proactive hunting across customer telemetry by Expel analysts
  name: Threat Hunting
- description: Risk-based vulnerability prioritization tied to threat context
  name: Vulnerability Prioritization
- description: Investigation, case-management, and analytics platform with REST API for customers and integration partners
  name: Workbench
finops:
- has_sources: false
  method: generated
  name: Expel Finops
  primary_unit: ''
  service_category: API
  slug: expel-finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/expel.png
integrations:
- description: Native MDR integrations for AWS accounts, GuardDuty, and related cloud signals
  name: AWS
- description: MDR coverage and integrations for Azure, Entra ID, and Microsoft Defender
  name: Microsoft Azure
- description: MDR coverage for Google Cloud workloads and security signals
  name: Google Cloud
- description: SaaS detection and response coverage for Microsoft 365 tenants
  name: Microsoft 365
- description: SaaS detection and response coverage for Google Workspace tenants
  name: Google Workspace
- description: Bidirectional integrations with Splunk, Sentinel, Chronicle, and other SIEMs
  name: SIEM Platforms
- description: Workbench connectors for CrowdStrike, SentinelOne, Microsoft Defender, and other EDR tools
  name: EDR Platforms
- description: Integrations with Okta, Entra ID, and other identity providers for identity-centric detections
  name: Identity Providers
layout: provider
modified: '2026-05-23'
name: Expel
nav: Providers
network: true
overview: 'Expel is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Cybersecurity, MDR, Managed Detection and Response, SOC, and SIEM.


  Expel''s developer surface includes developer portal, engineering blog, and 19 more developer resources.'
plans:
- name: Expel Plans Pricing
  plan_count: 1
  slug: expel-plans-pricing
random_paper: 22
rate_limits:
- limit_count: 2
  name: Expel Rate Limits
  slug: expel-rate-limits
score:
  band: emerging
  composite: 18.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.16
      facet: regulatory
      mean: 15.1
      score: 22.8
      weight: 0.15
    base: 17.46
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 18.61
  coverage:
    artifact_dirs: 13
    catalog_earned: 41.0
    catalog_earned_first_party: 0.0
    catalog_gap: 74.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 29.8
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 11.6
    discoverability: 73.2
    operational_transparency: 14.3
  previous_composite: 18.6
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 22.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/expel/expel-2026-06-20T180936.png
security:
- kind: domain-security
  name: Expel Domain Security
  slug: expel-domain-security
  summary_line: TLSv1.2 · HSTS · DNSSEC · DMARC
- kind: vulnerability-disclosure
  name: Expel Vulnerability Disclosure
  slug: expel-vulnerability-disclosure
  summary_line: security.txt · contact published
- kind: trust-center
  name: Expel Trust Center
  slug: expel-trust-center
  summary_line: SOC 2, ISO 27001, GDPR, CSA STAR, FIPS 140
slug: expel
tags:
- Cybersecurity
- MDR
- Managed Detection and Response
- SOC
- SIEM
- Workbench
use_cases:
- description: Augment or replace an internal SOC with Expel's analysts and Workbench platform
  name: 24x7 SOC Outsourcing
- description: Continuous monitoring and incident response across multi-cloud environments
  name: Cloud Security Monitoring
- description: Automated and analyst-assisted phishing investigation and remediation
  name: Phishing Triage and Response
- description: Use Expel as the analyst layer on top of existing SIEM and SOAR investments
  name: SIEM and SOAR Augmentation
- description: Use Workbench data and reports to support SOC2, PCI, and other compliance regimes
  name: Compliance and Reporting
website: https://expel.com/
---
