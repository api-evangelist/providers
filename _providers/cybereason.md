---
access_model:
  confidence: medium
  gated: none
  gated_source:
  - onboarding
  label: Free · Self-serve signup
  onboarding: self-serve
  pricing: free
  public: false
  source:
  - plans
  - authentication
  - security
  trial: false
  try_now: true
agent_readiness:
  band: agent-aware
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
    openapi_examples: partial
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: false
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: derived
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 20.9
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 15
  human_in_the_loop: 0
  name: Cybereason Agentic Access
  operation_count: 26
  slug: cybereason-agentic-access
  summary_line: 26 operations · 15 acting
api_count: 1
apis:
- description: The Cybereason REST API is a gated, region-scoped API hosted at api.<region>.cybereason.net that allows customers and integration partners to query MalOps, retrieve sensor inventory and status, run th
  name: Cybereason REST API
  slug: cybereason-rest-api
- baseURL: https://api.cybereason.net
  baseurl_source: declared
  description: The Authentication API from Cybereason — 2 operation(s) for authentication.
  name: Cybereason Authentication API
  slug: cybereason-authentication-api
- baseURL: https://api.cybereason.net
  baseurl_source: declared
  description: The CustomDetectionRules API from Cybereason — 3 operation(s) for customdetectionrules.
  name: Cybereason CustomDetectionRules API
  slug: cybereason-customdetectionrules-api
- baseURL: https://api.cybereason.net
  baseurl_source: declared
  description: The IsolationRules API from Cybereason — 2 operation(s) for isolationrules.
  name: Cybereason IsolationRules API
  slug: cybereason-isolationrules-api
- baseURL: https://api.cybereason.net
  baseurl_source: declared
  description: The Malops API from Cybereason — 2 operation(s) for malops.
  name: Cybereason Malops API
  slug: cybereason-malops-api
- baseURL: https://api.cybereason.net
  baseurl_source: declared
  description: The Remediation API from Cybereason — 3 operation(s) for remediation.
  name: Cybereason Remediation API
  slug: cybereason-remediation-api
- baseURL: https://api.cybereason.net
  baseurl_source: declared
  description: The Reputation API from Cybereason — 1 operation(s) for reputation.
  name: Cybereason Reputation API
  slug: cybereason-reputation-api
- baseURL: https://api.cybereason.net
  baseurl_source: declared
  description: The Sensors API from Cybereason — 6 operation(s) for sensors.
  name: Cybereason Sensors API
  slug: cybereason-sensors-api
- baseURL: https://api.cybereason.net
  baseurl_source: declared
  description: The Threat Intel API from Cybereason — 3 operation(s) for threat intel.
  name: Cybereason Threat Intel API
  slug: cybereason-threat-intel-api
- baseURL: https://api.cybereason.net
  baseurl_source: declared
  description: The Visual search API from Cybereason — 1 operation(s) for visual search.
  name: Cybereason Visual search API
  slug: cybereason-visual-search-api
artifact_total: 48
collections:
- collection_type: open
  name: Cybereason Authentication API
  slug: open-cybereason-authentication-api
- collection_type: open
  name: Cybereason Authentication CustomDetectionRules API
  slug: open-cybereason-customdetectionrules-api
- collection_type: open
  name: Cybereason Authentication IsolationRules API
  slug: open-cybereason-isolationrules-api
- collection_type: open
  name: Cybereason Authentication Malops API
  slug: open-cybereason-malops-api
- collection_type: open
  name: Cybereason Authentication Remediation API
  slug: open-cybereason-remediation-api
- collection_type: open
  name: Cybereason Authentication Reputation API
  slug: open-cybereason-reputation-api
- collection_type: open
  name: Cybereason Authentication Sensors API
  slug: open-cybereason-sensors-api
- collection_type: open
  name: Cybereason Authentication ThreatIntel API
  slug: open-cybereason-threatintel-api
- collection_type: open
  name: Cybereason Authentication VisualSearch API
  slug: open-cybereason-visualsearch-api
- collection_type: open
  name: Cybereason API
  slug: open-cybereason
common:
- group: commercial
  href: https://artifacts.apis.io/cybereason/plans/cybereason-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/cybereason-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/cybereason/rate-limits/cybereason-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/cybereason-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/cybereason/finops/cybereason-finops.yml
  title: ''
  type: FinOps
  url: finops/cybereason-finops.yml
- group: other
  href: https://artifacts.apis.io/cybereason/capabilities/cybereason-capability-edges.yml
  title: Cybereason Business Capability Map
  type: CapabilityMap
  url: capabilities/cybereason-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/cybereason/agentic-access/cybereason-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/cybereason-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/cybereason/security/cybereason-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/cybereason-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/cybereason/security/cybereason-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/cybereason-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/cybereason/security/cybereason-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/cybereason-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/cybereason/authentication/cybereason-authentication.yml
  title: ''
  type: Authentication
  url: authentication/cybereason-authentication.yml
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/cybereason
- group: company
  title: ''
  type: Website
  url: https://www.cybereason.com/
- group: start
  title: Cybereason Nest (Customer Portal)
  type: Portal
  url: https://nest.cybereason.com/
- group: docs
  title: ''
  type: Documentation
  url: https://nest.cybereason.com/documentation/api-documentation
- group: company
  title: ''
  type: Blog
  url: https://www.cybereason.com/blog
- group: operate
  title: ''
  type: Support
  url: https://www.cybereason.com/services/incident-response
- group: operate
  title: ''
  type: ContactSales
  url: https://www.cybereason.com/contact
- group: company
  title: ''
  type: Careers
  url: https://www.cybereason.com/company/careers
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.cybereason.com/privacy-policy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.cybereason.com/terms-of-use
created: '2026-05-23'
description: Cybereason is an enterprise cybersecurity company (now part of LevelBlue) that provides a defense platform spanning Extended Detection and Response (XDR), Endpoint Detection and Response (EDR), Next-Generation Antivirus (NGAV), Managed Detection and Response (MDR), mobile threat defense, and digital forensics and incident response. Its signature MalOp (Malicious Operation) engine correlates alerts across endpoints and identities into a single operation-centric attack story. Cybereason exposes a gated regional REST API (api.<region>.cybereason.net) for partner and customer integrations with SIEMs, SOARs, and security tooling.
features:
- description: Operation-centric detection that consolidates alerts and telemetry into a single contextualized attack story
  name: MalOp Engine
- description: Extended Detection and Response correlating endpoint, identity, network, and cloud signals
  name: XDR
- description: AI-powered Endpoint Detection and Response with deep behavioral analytics
  name: EDR
- description: Multi-layered Next-Generation Antivirus prevention including anti-ransomware
  name: NGAV
- description: 24x7 Managed Detection and Response across MDR Essentials, Essentials + XR, and MDR Complete tiers
  name: MDR
- description: Threat detection and response for iOS and Android endpoints
  name: Mobile Threat Defense
- description: Proactive risk reduction across the endpoint estate
  name: Vulnerability Management
- description: Proactive hunting across historical and live endpoint telemetry
  name: Threat Hunting
- description: DFIR services and 24x7 incident response on-call retainers
  name: Digital Forensics and Incident Response
- description: Threat intelligence and research from the Cybereason Nocturnus team
  name: Threat Intelligence
finops:
- has_sources: false
  method: generated
  name: Cybereason Finops
  primary_unit: ''
  service_category: API
  slug: cybereason-finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/cybereason.png
integrations:
- description: REST API and event forwarding integrations with Splunk, Microsoft Sentinel, Google Chronicle, and others
  name: SIEM
- description: Bidirectional integrations with SOAR platforms for automated containment and response actions
  name: SOAR
- description: Identity-based detections across major IdPs as part of the XDR coverage
  name: Identity Providers
- description: Mobile Threat Defense integrations with leading UEM/MDM platforms
  name: Mobile Device Management
layout: provider
modified: '2026-05-23'
name: Cybereason
nav: Providers
network: true
overview: 'Cybereason publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 10 APIs, including Authentication API, CustomDetectionRules API, IsolationRules API, and 7 more. Tagged areas include Cybersecurity, XDR, Endpoint Detection and Response, NGAV, and MDR.


  The Cybereason catalog on APIs.io includes 1 Spectral governance ruleset.


  Cybereason''s developer surface includes authentication, developer portal, documentation, engineering blog, support, and 14 more developer resources.'
plans:
- name: Cybereason Plans Pricing
  plan_count: 1
  slug: cybereason-plans-pricing
random_paper: 27
rate_limits:
- limit_count: 2
  name: Cybereason Rate Limits
  slug: cybereason-rate-limits
rules:
- authorship: generated
  effective_rule_count: 101
  extends:
  - spectral:oas
  name: Cybereason API Rules
  rule_count: 60
  severity_counts:
    error: 57
    hint: 0
    info: 1
    warn: 2
  slug: cybereason-rules
score:
  band: thin
  composite: 36.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.98
      facet: regulatory
      mean: 15.1
      score: 28.3
      weight: 0.15
    - against: peer mean
      contribution: 1.51
      facet: upsert
      mean: 7.06
      score: 22.2
      weight: 0.1
    base: 32.82
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 36.31
  coverage:
    artifact_dirs: 17
    catalog_earned: 45.5
    catalog_earned_first_party: 0.0
    catalog_gap: 69.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 19.1
    contract_governance: 13.6
    contract_quality: 49.5
    developer_ergonomics: 32.6
    discoverability: 66.1
    operational_transparency: 14.3
  previous_composite: 36.3
  provenance:
    agentic_access: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 9
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 28.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 22.2
screenshot: https://apis.io/screenshots/cybereason/cybereason-2026-06-20T175410.png
security:
- kind: authentication
  name: Cybereason Authentication
  slug: cybereason-authentication
  summary_line: apiKey/http · 2 schemes
- kind: domain-security
  name: Cybereason Domain Security
  slug: cybereason-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Cybereason Vulnerability Disclosure
  slug: cybereason-vulnerability-disclosure
  summary_line: no policy recorded
- kind: trust-center
  name: Cybereason Trust Center
  slug: cybereason-trust-center
  summary_line: SOC 2, ISO 27001, ISO 27017, ISO 27018, GDPR
slug: cybereason
tags:
- Cybersecurity
- XDR
- Endpoint Detection and Response
- NGAV
- MDR
- Endpoint Security
- Threat Detection
use_cases:
- description: Surface and triage MalOps directly inside the SOC with full attack-story context
  name: SOC Operations
- description: Stream detections and MalOps into Splunk, Sentinel, Chronicle, and other SIEMs via REST API
  name: SIEM Enrichment
- description: Outsource 24x7 detection and response to the Cybereason MDR team
  name: Managed Detection and Response
- description: Engage Cybereason DFIR services for breach investigation, containment, and recovery
  name: Incident Response
- description: Run targeted compromise assessments and cyber posture assessments across the environment
  name: Compromise Assessment
website: https://www.cybereason.com/
---
