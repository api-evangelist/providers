---
access_model:
  confidence: high
  label: Contact sales
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - plans/adaptive-shield-plans-pricing.yml
  - https://www.crowdstrike.com/en-us/pricing/
  trial: false
  try_now: false
agent_readiness:
  band: human-only
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: false
    agentic_commerce: false
    auth_clarity: bearer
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
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 4.9
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: 'The Adaptive Shield REST API v1 provides programmatic access to SaaS security posture data including alerts, user and device inventory, integration configurations, security check results, violations, '
  name: Adaptive Shield REST API
  slug: adaptive-shield-api
artifact_total: 28
common:
- group: operate
  href: https://artifacts.apis.io/adaptive-shield/rate-limits/adaptive-shield-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/adaptive-shield-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/adaptive-shield/finops/adaptive-shield-finops.yml
  title: ''
  type: FinOps
  url: finops/adaptive-shield-finops.yml
- group: auth
  href: https://artifacts.apis.io/adaptive-shield/security/adaptive-shield-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/adaptive-shield-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/adaptive-shield/security/adaptive-shield-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/adaptive-shield-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/adaptive-shield/security/adaptive-shield-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/adaptive-shield-domain-security.yml
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/adaptiveshield
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/adaptiveshield
- group: company
  title: ''
  type: Website
  url: https://www.crowdstrike.com/en-us/platform/falcon-shield/
- group: start
  title: ''
  type: Portal
  url: https://www.crowdstrike.com/en-us/platform/falcon-shield/
- group: company
  title: ''
  type: Blog
  url: https://www.crowdstrike.com/en-us/blog/
- group: other
  title: ''
  type: Resources
  url: https://www.crowdstrike.com/en-us/resources/
- group: build
  title: ''
  type: Integrations
  url: https://www.crowdstrike.com/en-us/platform/falcon-shield/integrations/
- group: operate
  title: ''
  type: Support
  url: https://supportportal.crowdstrike.com/
- group: agent
  href: https://artifacts.apis.io/adaptive-shield/well-known/adaptive-shield-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/adaptive-shield-well-known.yml
- group: auth
  href: https://artifacts.apis.io/adaptive-shield/well-known/adaptive-shield-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/adaptive-shield-security.txt
- group: auth
  href: https://artifacts.apis.io/adaptive-shield/security/adaptive-shield-vulnerability-disclosure.yml
  title: ''
  type: Security
  url: security/adaptive-shield-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/adaptive-shield/security/adaptive-shield-trust-center.yml
  title: ''
  type: Compliance
  url: security/adaptive-shield-trust-center.yml
- group: design
  href: https://artifacts.apis.io/adaptive-shield/conformance/adaptive-shield-conformance.yml
  title: ''
  type: Conformance
  url: conformance/adaptive-shield-conformance.yml
- group: build
  href: https://artifacts.apis.io/adaptive-shield/packages/adaptive-shield-packages.yml
  title: ''
  type: Packages
  url: packages/adaptive-shield-packages.yml
- group: agent
  href: https://artifacts.apis.io/adaptive-shield/llms/adaptive-shield-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/adaptive-shield-llms.txt
- group: commercial
  href: https://artifacts.apis.io/adaptive-shield/plans/adaptive-shield-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/adaptive-shield-plans-pricing.yml
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.crowdstrike.com/en-us/legal/privacy-notice/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.crowdstrike.com/en-us/legal/terms-conditions/
created: '2026-03-27'
description: Adaptive Shield (now CrowdStrike Falcon Shield) is a SaaS Security Posture Management (SSPM) platform that continuously monitors, remediates, and governs SaaS application security configurations and identity risks. Acquired by CrowdStrike, the platform covers 200+ SaaS integrations with over 3,500 built-in security checks, helping organizations detect misconfigurations, manage human and non-human identities, discover shadow applications, and maintain compliance across their entire SaaS stack. The REST API (v1) enables programmatic access to alerts, user inventory, device inventory, integrations, security checks, and compliance data.
features:
- description: Continuously monitors 200+ SaaS applications with 3,500+ built-in security checks to detect and remediate misconfigurations that expose organizations to security risks.
  name: SaaS Misconfiguration Detection
- description: Manages both human and non-human identities (NHI) across SaaS platforms, detecting over-privileged accounts and suspicious access patterns.
  name: Identity And Access Governance
- description: Discovers unsanctioned and shadow SaaS applications connected to the organization's environment, providing visibility into unauthorized integrations.
  name: Shadow App Discovery
- description: Provides visibility into and governance over AI agents operating within enterprise SaaS platforms including Microsoft 365, Salesforce, and OpenAI.
  name: AI Agent Visibility And Control
- description: Tracks compliance posture across SaaS applications against frameworks such as SOC 2, ISO 27001, GDPR, and HIPAA using automated security check mappings.
  name: Compliance Monitoring
- description: Public REST API v1 with API key authentication enables programmatic access to alerts, user/device inventory, integration data, security check results, violations, and compliance controls. US and EU regional endpoints available.
  name: REST API Access
- description: Integrates with SIEM platforms (Splunk, Datadog), security platforms (CrowdStrike Falcon), and vulnerability management platforms via API and native connectors.
  name: SIEM And Platform Integrations
finops:
- has_sources: false
  method: generated
  name: Adaptive Shield Finops
  primary_unit: request
  service_category: API
  slug: adaptive-shield-finops
  template: true
image: /assets/icons/adaptive-shield.png
integrations:
- description: SaaS security monitoring for Microsoft 365 suite including Exchange, Teams, SharePoint, and OneDrive.
  name: Microsoft 365
- description: Security posture monitoring and misconfiguration detection for Salesforce CRM.
  name: Salesforce
- description: Configuration monitoring and security checks for Slack workspace settings.
  name: Slack
- description: Security configuration monitoring for Zoom video conferencing accounts.
  name: Zoom
- description: Identity provider integration for user access and authentication configuration monitoring.
  name: Okta
- description: Sends SaaS posture alerts as Datadog Events via OAuth integration.
  name: Datadog
- description: Splunk add-on for ingesting Adaptive Shield security events and alerts.
  name: Splunk
- description: Native integration with CrowdStrike Falcon platform following acquisition.
  name: CrowdStrike Falcon
layout: provider
modified: '2026-08-30'
name: Adaptive Shield
nav: Providers
network: true
overview: 'Adaptive Shield is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include SaaS Security, SSPM, Security Posture Management, Cybersecurity, and Cloud Security.


  Adaptive Shield''s developer surface includes developer portal, engineering blog, support, and 20 more developer resources.'
plans:
- name: Adaptive Shield Plans Pricing
  plan_count: 0
  slug: adaptive-shield-plans-pricing
random_paper: 4
rate_limits:
- limit_count: 0
  name: Adaptive Shield Rate Limits
  slug: adaptive-shield-rate-limits
score:
  band: thin
  composite: 28.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 3.24
      facet: regulatory
      mean: 15.1
      score: 36.7
      weight: 0.15
    base: 24.9
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 28.14
  coverage:
    artifact_dirs: 16
    catalog_earned: 37.0
    catalog_earned_first_party: 0.0
    catalog_gap: 78.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 29.8
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 27.9
    discoverability: 83.9
    operational_transparency: 21.4
  previous_composite: 28.1
  provenance:
    conformance: first-party
    mcp: derived
  regulatory:
    applies: true
    jurisdictions:
    - jurisdiction: EU
      standard: gdpr
    - jurisdiction: US
      standard: fedramp
    jurisdictions_satisfied: 2
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 36.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/adaptive-shield/adaptive-shield-2026-06-20T164619.png
security:
- kind: authentication
  name: Adaptive Shield Authentication
  slug: adaptive-shield-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: Adaptive Shield Domain Security
  slug: adaptive-shield-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
- kind: vulnerability-disclosure
  name: Adaptive Shield Vulnerability Disclosure
  slug: adaptive-shield-vulnerability-disclosure
  summary_line: security.txt · contact published
- kind: trust-center
  name: Adaptive Shield Trust Center
  slug: adaptive-shield-trust-center
  summary_line: SOC 2, ISO 27001, ISO 27017, PCI DSS, FedRAMP, GDPR, CSA STAR
slug: adaptive-shield
tags:
- SaaS Security
- SSPM
- Security Posture Management
- Cybersecurity
- Cloud Security
- Identity and Access Management
- Compliance
use_cases:
- description: Security teams can continuously monitor and remediate misconfigurations across the organization's entire SaaS stack from a single dashboard.
  name: SaaS Security Posture Management
- description: Detect and remediate over-privileged users, dormant accounts, and suspicious login behavior across all connected SaaS applications.
  name: Identity Risk Detection
- description: Automate compliance evidence collection and posture monitoring for SOC 2, ISO 27001, GDPR, and other frameworks across SaaS applications.
  name: Compliance Audit Automation
- description: Identify and assess risk from third-party OAuth apps and browser extensions connected to critical SaaS platforms.
  name: Third-Party App Risk Management
- description: Pull SaaS security alerts and posture data into SIEM and SOAR platforms via the REST API for unified security operations workflows.
  name: Security Operations Integration
website: https://www.crowdstrike.com/en-us/platform/falcon-shield/
---
