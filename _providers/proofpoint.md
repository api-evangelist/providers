---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - authentication
  - rate-limits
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
    auth_clarity: bearer
    cli: quarter
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: documented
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
  score: 9.3
  scored_at: '2026-12-26'
api_count: 7
apis:
- description: 'The TAP v2 API exposes the Threat Insight Dashboard to machines: SIEM event download (blocked/permitted clicks, blocked/delivered messages, issues, all), campaign identifiers and detail, forensic evid'
  name: Proofpoint Targeted Attack Protection (TAP) API v2
  slug: proofpoint-tap
- description: The Dashboard Reports API returns the same executive-summary, effectiveness, people, organization and threat-landscape report cards the Threat Protection dashboard renders, plus mail-bomb (email bomb)
  name: Proofpoint Threat Protection Dashboard Reports API v1
  slug: proofpoint-threat-protection-reports
- description: The ET Intelligence Query API is Proofpoint's threat-intelligence lookup service, reached at api.emergingthreats.net. Thirty-six documented GET endpoints pivot across domains, IP addresses, malware sa
  name: Emerging Threats (ET) Intelligence Query API v1
  slug: proofpoint-et-intelligence
- description: 'The Results API exports Security Awareness Training outcomes for business-intelligence and LMS integration: CyberStrength knowledge assessments, PhishAlarm reports, ThreatSim simulated-phishing events'
  name: Proofpoint Security Awareness Training (ZenGuide) Results API
  slug: proofpoint-psat-results
- description: Secure Email Relay lets applications send authenticated transactional mail through Proofpoint rather than through an unmanaged relay, which is what makes a strict DMARC policy achievable. The Email Su
  name: Proofpoint Secure Email Relay (SER) Email Submission API
  slug: proofpoint-secure-email-relay
- description: Proofpoint Essentials — the SMB and MSP edition of the platform — exposes the same /v2/siem shape as TAP on its own regional hosts, returning blocked and permitted clicks and blocked and delivered mes
  name: Proofpoint Essentials Threat (SIEM) API
  slug: proofpoint-essentials-siem
- description: 'The PoD Log API is Proofpoint''s streaming surface rather than a request/response one: a client opens a WebSocket to logstream.proofpoint.com and subscribes to either the filter (message) log or the MT'
  name: Proofpoint on Demand (PoD) Log API
  slug: proofpoint-pod-log
artifact_total: 14
common:
- group: company
  title: ''
  type: Website
  url: https://www.proofpoint.com/us
- group: start
  title: ''
  type: DeveloperPortal
  url: https://help.proofpoint.com/Threat_Insight_Dashboard/API_Documentation
- group: docs
  title: ''
  type: Documentation
  url: https://help.proofpoint.com/Threat_Insight_Dashboard/API_Documentation
- group: docs
  title: ''
  type: APIReference
  url: https://apidocs.emergingthreats.net/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.proofpoint.com/us/legal/api-terms-of-use
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.proofpoint.com/us/legal/privacy-policy
- group: company
  title: ''
  type: Blog
  url: https://www.proofpoint.com/us/blog
- group: operate
  title: ''
  type: Support
  url: https://www.proofpoint.com/us/support-services
- group: operate
  title: ''
  type: Community
  url: https://proofpoint.my.site.com/community/s/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/pfptcommunity
- group: build
  href: https://artifacts.apis.io/proofpoint/packages/proofpoint-packages.yml
  title: ''
  type: Packages
  url: packages/proofpoint-packages.yml
- group: build
  href: https://artifacts.apis.io/proofpoint/packages/proofpoint-packages.yml
  title: ''
  type: SDKs
  url: packages/proofpoint-packages.yml
- group: build
  href: https://artifacts.apis.io/proofpoint/cli/proofpoint-cli.yml
  title: ''
  type: CLI
  url: cli/proofpoint-cli.yml
- group: auth
  href: https://artifacts.apis.io/proofpoint/authentication/proofpoint-authentication.yml
  title: ''
  type: Authentication
  url: authentication/proofpoint-authentication.yml
- group: operate
  href: https://artifacts.apis.io/proofpoint/rate-limits/proofpoint-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/proofpoint-rate-limits.yml
- group: design
  href: https://artifacts.apis.io/proofpoint/errors/proofpoint-error-codes.yml
  title: ''
  type: ErrorCatalog
  url: errors/proofpoint-error-codes.yml
- group: design
  href: https://artifacts.apis.io/proofpoint/conventions/proofpoint-conventions.yml
  title: ''
  type: Conventions
  url: conventions/proofpoint-conventions.yml
- group: design
  href: https://artifacts.apis.io/proofpoint/lifecycle/proofpoint-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/proofpoint-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/proofpoint/conformance/proofpoint-conformance.yml
  title: ''
  type: Conformance
  url: conformance/proofpoint-conformance.yml
- group: auth
  title: ''
  type: Compliance
  url: https://www.proofpoint.com/us/legal/trust/product-certifications
- group: auth
  href: https://artifacts.apis.io/proofpoint/security/proofpoint-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/proofpoint-trust-center.yml
- group: auth
  title: ''
  type: Trust
  url: https://www.proofpoint.com/us/legal/trust
- group: auth
  href: https://artifacts.apis.io/proofpoint/security/proofpoint-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/proofpoint-vulnerability-disclosure.yml
- group: auth
  title: ''
  type: Security
  url: https://www.proofpoint.com/us/security/vulnerability-disclosure-policy
- group: auth
  href: https://artifacts.apis.io/proofpoint/security/proofpoint-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/proofpoint-domain-security.yml
- group: commercial
  href: https://artifacts.apis.io/proofpoint/plans/proofpoint-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/proofpoint-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/proofpoint/data-model/proofpoint-data-model.yml
  title: ''
  type: DataModel
  url: data-model/proofpoint-data-model.yml
- group: agent
  href: https://artifacts.apis.io/proofpoint/llms/proofpoint-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/proofpoint-llms.txt
- group: commercial
  href: https://artifacts.apis.io/proofpoint/terms/proofpoint-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/proofpoint-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/proofpoint/privacy/proofpoint-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/proofpoint-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/proofpoint/compliance/proofpoint-compliance.yml
  title: ''
  type: Attestations
  url: compliance/proofpoint-compliance.yml
- group: other
  href: https://artifacts.apis.io/proofpoint/eligibility/proofpoint-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/proofpoint-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/proofpoint/data-license/proofpoint-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/proofpoint-data-license.yml
created: '2026-09-13'
description: 'Proofpoint is an enterprise cybersecurity company focused on human-centric security — email and collaboration security, data loss prevention, insider threat management, digital communications governance, security awareness training and threat intelligence. Its public API surface is substantial but gateway-shaped rather than developer-portal-shaped: the Targeted Attack Protection (TAP) v2 API, the Threat Protection dashboard Reports API, the Emerging Threats (ET) Intelligence Query API, the ZenGuide / Security Awareness Training Results API, the Secure Email Relay email submission API, the Proofpoint Essentials SIEM API and the Proofpoint on Demand (PoD) log stream. Every one of them is documented in public HTML and every one of them is credential-gated at runtime; Proofpoint publishes no OpenAPI, AsyncAPI, GraphQL or MCP contract for any of them.'
finops:
- has_sources: true
  method: derived
  name: Proofpoint Finops
  primary_unit: ''
  service_category: ''
  slug: proofpoint-finops
  template: true
image: https://kinlane-productions2.s3.amazonaws.com/api-evangelist-site/company-logos/proofpoint.png
layout: provider
modified: '2026-09-13'
name: Proofpoint
nav: Providers
network: true
overview: 'Proofpoint is listed with 7 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Security, Cybersecurity, Email Security, Threat Intelligence, and Data Loss Prevention.


  Proofpoint''s developer surface includes documentation, API reference, engineering blog, support, CLI, authentication, and 27 more developer resources.'
plans:
- name: Proofpoint Plans Pricing
  plan_count: 0
  slug: proofpoint-plans-pricing
random_paper: 24
rate_limits:
- limit_count: 14
  name: Proofpoint Rate Limits
  slug: proofpoint-rate-limits
score:
  band: developing
  composite: 41.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 3.24
      facet: regulatory
      mean: 15.1
      score: 36.7
      weight: 0.15
    base: 38.48
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 41.72
  coverage:
    artifact_dirs: 29
    catalog_earned: 52.0
    catalog_earned_first_party: 12.0
    catalog_gap: 63.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 57.4
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 60.5
    discoverability: 71.4
    operational_transparency: 42.9
  previous_composite: 41.7
  provenance:
    conformance: first-party
    mcp: derived
  regulatory:
    applies: true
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
screenshot: https://apis.io/screenshots/proofpoint/proofpoint-2026-10-11T112846.png
security:
- kind: authentication
  name: Proofpoint Authentication
  slug: proofpoint-authentication
  summary_line: 5 schemes
- kind: domain-security
  name: Proofpoint Domain Security
  slug: proofpoint-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Proofpoint Vulnerability Disclosure
  slug: proofpoint-vulnerability-disclosure
  summary_line: Hackerone · contact published
- kind: trust-center
  name: Proofpoint Trust Center
  slug: proofpoint-trust-center
  summary_line: ISO/IEC 42001, ISO/IEC 27001, SOC 2, FedRAMP, IRAP, ENS (Esquema Nacional de Seguridad), EU-U.S. / UK Extension / Swiss-U.S. Data Privacy Framework, PCI DSS, FIPS 140 validated cryptographic modules, CSA STAR Registry
slug: proofpoint
tags:
- Security
- Cybersecurity
- Email Security
- Threat Intelligence
- Data Loss Prevention
- Security Awareness Training
- Insider Threat
- SIEM
- Compliance
- Email
website: https://www.proofpoint.com/us
---
