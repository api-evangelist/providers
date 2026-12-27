---
access_model:
  confidence: high
  label: Enterprise
  onboarding: unknown
  pricing: enterprise
  public: false
  source:
  - plans
  - authentication
  - rate-limits
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-ready
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: derived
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
    openapi_examples: verified
    operation_distinctiveness: mostly
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: paginated
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 33.0
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 2
  human_in_the_loop: 0
  name: SpyCloud Agentic Access
  operation_count: 69
  slug: spycloud-agentic-access
  summary_line: 69 operations · 2 acting
api_count: 9
apis:
- baseURL: https://api.spycloud.io/sp-v2
  baseurl_source: contract
  description: The Breach API from SpyCloud — 23 operation(s) for breach.
  name: SpyCloud Breach API
  phrasing_intents:
  - id: cap-get-records-by-email-address
    intent: Find data breaches involving an email
    question: Has my customer's email been exposed in a data breach?
  - id: cap-get-records-by-ip-address
    intent: Find data breaches involving an IP address
    question: Has a particular IP address been found in a data breach?
  - id: get-records-by-usernames
    intent: Check if a username was in a data breach
    question: Has my user's login name been found in any data breaches?
  - id: cap-list-all-breach-metadata
    intent: List all data breach metadata
    question: What data breaches are in the breach catalog?
  - id: get-metadata-for-a-breach
    intent: Get metadata for one data breach
    question: What is the name and description of a specific data breach?
  - id: cap-get-records-by-phone-number
    intent: Find data breaches involving a phone number
    question: Has a phone number been leaked in a data breach?
  - id: dp-get-records-by-domain
    intent: Find data breaches involving a domain
    question: Has a domain been found in a data breach?
  - id: dp-get-records-by-health-insurance-id
    intent: Check a health insurance ID against breach data
    question: Has a patient's health insurance ID been leaked in a breach?
  phrasing_ops: 23
  slug: spycloud-breach-api
- baseURL: https://api.spycloud.io/sp-v2
  baseurl_source: contract
  description: The Check API from SpyCloud — 2 operation(s) for check.
  name: SpyCloud Check API
  phrasing_intents:
  - id: cap-zero-knowledge
    intent: Check a hash prefix for compromised credentials
    question: Can I check a hash prefix against breached credentials?
  - id: nist-check-password-hash
    intent: Check whether a password hash prefix is in credential theft
    question: Is a given hash prefix found in stolen credential databases?
  phrasing_ops: 2
  slug: spycloud-check-api
- baseURL: https://api.spycloud.io/enterprise-v2
  baseurl_source: declared
  description: The Compass API from SpyCloud — 5 operation(s) for compass.
  name: SpyCloud Compass API
  phrasing_intents:
  - id: eap-list-all-compass-devices
    intent: List devices with Compass breach records
    question: Which devices have Compass breach records?
  - id: eap-get-records-for-a-device
    intent: Get Compass records for one infected machine
    question: What records exist for a specific infected machine?
  - id: eap-list-all-applications
    intent: List applications with Compass breach records
    question: Which applications have Compass breach records?
  - id: eap-get-records-for-an-application
    intent: Get Compass records for one application
    question: What records exist for a specific application?
  - id: eap-get-all-records
    intent: Get all Compass breach records
    question: Can I get every Compass breach record at once?
  phrasing_ops: 5
  slug: spycloud-compass-api
- baseURL: https://api.spycloud.io/fd-v1
  baseurl_source: contract
  description: The Data API from SpyCloud — 2 operation(s) for data.
  name: SpyCloud Data API
  phrasing_intents:
  - id: fd-get-credit-cards-by-bin
    intent: Look up credit cards by BIN
    question: Which credit cards start with a given BIN?
  - id: list-credit-cards
    intent: List credit card BINs
    question: What credit card BINs have been added recently?
  phrasing_ops: 2
  slug: spycloud-data-api
- baseURL: https://api.spycloud.io/idl-v2
  baseurl_source: contract
  description: The Query API from SpyCloud — 3 operation(s) for query.
  name: SpyCloud Query API
  phrasing_intents:
  - id: idl-get-records-by-email
    intent: Look up records by email
    question: Can I find the records tied to a person's email address?
  - id: idl-get-records-by-phone-number
    intent: Query records linked to a phone number
    question: Can I look up profile records tied to a phone number?
  - id: idl-get-records-by-username
    intent: Look up records linked to a username
    question: Can I find the breach records tied to a particular username?
  phrasing_ops: 3
  slug: spycloud-query-api
- baseURL: https://api.spycloud.io/prospecting-v2
  baseurl_source: contract
  description: The Stats API from SpyCloud — 2 operation(s) for stats.
  name: SpyCloud Stats API
  phrasing_intents:
  - id: get-stats-for-a-domain
    intent: Get prospecting stats for a domain
    question: What has been happening with a domain's prospecting activity?
  - id: prospecting-get-stats-for-an-email
    intent: Look up prospecting stats for an email address
    question: What prospecting stats does SpyCloud have for a specific email address?
  phrasing_ops: 2
  slug: spycloud-stats-api
- baseURL: https://api.spycloud.io/enterprise-v2
  baseurl_source: declared
  description: The Watchlist API from SpyCloud — 5 operation(s) for watchlist.
  name: SpyCloud Watchlist API
  phrasing_intents:
  - id: eap-list-all-identifiers
    intent: List watchlist identifiers
    question: Which emails and domains are on my watchlist?
  - id: eap-get-an-identifier
    intent: Get a watchlist identifier
    question: What is the watchlist status of a given email or domain?
  - id: eap-create-an-identifier
    intent: Add an identifier to a watchlist
    question: How do I add an email address to a watchlist?
  - id: eap-delete-an-identifier
    intent: Remove an identifier from the watchlist
    question: How do I remove a watchlist entry?
  - id: eap-verify-an-identifier
    intent: Verify a watchlist domain
    question: How do I verify a domain on the watchlist?
  phrasing_ops: 5
  slug: spycloud-watchlist-api
artifact_total: 32
collections:
- collection_type: open
  name: Spycloud Breach API
  slug: open-spycloud-breach-api
- collection_type: open
  name: Spycloud Check API
  slug: open-spycloud-check-api
- collection_type: open
  name: enterprise-ato-prevention-api Compass API
  slug: open-spycloud-compass-api
- collection_type: open
  name: compromised-credit-card-api Data API
  slug: open-spycloud-data-api
- collection_type: open
  name: idlink-api Query API
  slug: open-spycloud-query-api
- collection_type: open
  name: prospecting-api Stats API
  slug: open-spycloud-stats-api
- collection_type: open
  name: enterprise-ato-prevention-api Watchlist API
  slug: open-spycloud-watchlist-api
common:
- group: commercial
  href: https://artifacts.apis.io/spycloud/plans/spycloud-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/spycloud-plans-pricing.yml
- group: other
  href: https://artifacts.apis.io/spycloud/capabilities/spycloud-capability-edges.yml
  title: SpyCloud Business Capability Map
  type: CapabilityMap
  url: capabilities/spycloud-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/spycloud/mcp/spycloud-mcp.yml
  title: ''
  type: X-MCPServerCandidate
  url: mcp/spycloud-mcp.yml
- group: other
  href: https://artifacts.apis.io/spycloud/overlays/spycloud-compromised-credit-card-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/spycloud-compromised-credit-card-overlay.yaml
- group: agent
  href: https://artifacts.apis.io/spycloud/agentic-access/spycloud-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/spycloud-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/spycloud/security/spycloud-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/spycloud-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/spycloud/security/spycloud-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/spycloud-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/spycloud/authentication/spycloud-authentication.yml
  title: ''
  type: Authentication
  url: authentication/spycloud-authentication.yml
- group: company
  title: ''
  type: Website
  url: https://spycloud.com/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://docs.spycloud.com/public-sc
- group: docs
  title: ''
  type: Documentation
  url: https://docs.spycloud.com/public-sc/docs
- group: docs
  title: ''
  type: APIReference
  url: https://docs.spycloud.com/public-sc/reference
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.spycloud.com/public-sc/docs/api-guidelines
- group: operate
  title: ''
  type: Support
  url: https://spycloud.com/support/
- group: company
  title: ''
  type: Blog
  url: https://spycloud.com/blog/
- group: commercial
  title: ''
  type: Pricing
  url: https://spycloud.com/pricing/
- group: start
  title: ''
  type: SignUp
  url: https://spycloud.com/request-a-demo/
- group: start
  title: ''
  type: Login
  url: https://portal.spycloud.com/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://spycloud.com/legal/terms-of-use/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://spycloud.com/legal/privacy-policy/
- group: operate
  title: ''
  type: StatusPage
  url: https://status.spycloud.com/
- group: operate
  title: ''
  type: ChangeLog
  url: https://docs.spycloud.com/public-sc/page/release-notes-1
- group: auth
  title: ''
  type: Compliance
  url: https://spycloud.com/legal/governance-risk-and-compliance/
- group: auth
  title: ''
  type: TrustCenter
  url: https://app.vanta.com/spycloud.com/trust/itvhddyqxnnf6gi6aatcx
- group: auth
  title: ''
  type: Security
  url: https://spycloud.com/.well-known/security.txt
- group: auth
  href: https://artifacts.apis.io/spycloud/well-known/spycloud-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/spycloud-security.txt
- group: agent
  href: https://artifacts.apis.io/spycloud/well-known/spycloud-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/spycloud-well-known.yml
- group: other
  href: https://artifacts.apis.io/spycloud/well-known/spycloud-api-catalog.json
  title: ''
  type: APICatalog
  url: well-known/spycloud-api-catalog.json
- group: agent
  href: https://artifacts.apis.io/spycloud/llms/spycloud-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/spycloud-llms.txt
- group: design
  href: https://artifacts.apis.io/spycloud/conventions/spycloud-conventions.yml
  title: ''
  type: Conventions
  url: conventions/spycloud-conventions.yml
- group: design
  href: https://artifacts.apis.io/spycloud/errors/spycloud-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/spycloud-problem-types.yml
- group: design
  href: https://artifacts.apis.io/spycloud/lifecycle/spycloud-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/spycloud-lifecycle.yml
- group: operate
  href: https://artifacts.apis.io/spycloud/changelog/spycloud-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/spycloud-changelog.yml
- group: design
  href: https://artifacts.apis.io/spycloud/conformance/spycloud-conformance.yml
  title: ''
  type: Conformance
  url: conformance/spycloud-conformance.yml
- group: operate
  href: https://artifacts.apis.io/spycloud/rate-limits/spycloud-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/spycloud-rate-limits.yml
- group: design
  href: https://artifacts.apis.io/spycloud/data-model/spycloud-data-model.yml
  title: ''
  type: DataModel
  url: data-model/spycloud-data-model.yml
- group: auth
  href: https://artifacts.apis.io/spycloud/security/spycloud-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/spycloud-trust-center.yml
- group: agent
  href: https://artifacts.apis.io/spycloud/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: commercial
  href: https://artifacts.apis.io/spycloud/terms/spycloud-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/spycloud-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/spycloud/privacy/spycloud-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/spycloud-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/spycloud/compliance/spycloud-compliance.yml
  title: ''
  type: Attestations
  url: compliance/spycloud-compliance.yml
- group: other
  href: https://artifacts.apis.io/spycloud/eligibility/spycloud-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/spycloud-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/spycloud/ai-preferences/spycloud-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/spycloud-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/spycloud/data-license/spycloud-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/spycloud-data-license.yml
created: '2026-08-05'
description: 'SpyCloud is an Austin, Texas based identity threat protection company that operates one of the largest repositories of recaptured darknet data — breach records, infostealer malware logs, phishing captures and combolists — and exposes it programmatically through a family of high-volume REST APIs. Security, fraud, identity and investigations teams query recaptured credentials, session cookies, exposed PII and infected-device telemetry to prevent account takeover, ransomware, session hijacking and online fraud. The public API surface spans nine separately-licensed products: Enterprise (Employee) ATO Prevention, Consumer ATO Prevention, Cybercrime Investigations, Data Partnership, IDLink identity correlation, Compromised Credit Card, Prospecting, NIST Password check, and Session Identity Protection. All are REST/JSON, authenticated with an x-api-key header, IP allow-listed, cursor-paginated at 1,000 records per page, and backed by a 99.9% uptime SLA.'
finops:
- has_sources: true
  method: derived
  name: SpyCloud Finops
  primary_unit: ''
  service_category: ''
  slug: spycloud-finops
  template: true
image: https://spycloud.com/wp-content/uploads/2025/04/bg-img-dotted-lines-1920x700-1-1.png
layout: provider
modified: '2026-08-05'
name: SpyCloud
nav: Providers
network: true
overview: 'SpyCloud publishes 9 API contracts, indexed on the [APIs.io](https://apis.io/) network as 7 APIs, including Breach API, Check API, Compass API, and 4 more. Tagged areas include Cybersecurity, Threat Intelligence, Identity, Fraud Prevention, and Account Takeover.


  The SpyCloud catalog on APIs.io includes 1 Spectral governance ruleset.


  SpyCloud''s developer surface includes authentication, documentation, API reference, getting-started guide, support, engineering blog, pricing, and 37 more developer resources.'
plans:
- name: SpyCloud Plans Pricing
  plan_count: 3
  slug: spycloud-plans-pricing
random_paper: 3
rate_limits:
- limit_count: 0
  name: SpyCloud Rate Limits
  slug: spycloud-rate-limits
rules:
- authorship: generated
  effective_rule_count: 88
  extends:
  - spectral:oas
  name: SpyCloud API Rules
  rule_count: 47
  severity_counts:
    error: 33
    hint: 0
    info: 1
    warn: 13
  slug: spycloud-rules
score:
  band: strong
  composite: 57.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 3.4
      facet: regulatory
      mean: 15.1
      score: 37.8
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 54.97
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 57.67
  coverage:
    artifact_dirs: 38
    catalog_earned: 56.5
    catalog_earned_first_party: 12.0
    catalog_gap: 58.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 87.2
    contract_governance: 18.2
    contract_quality: 54.0
    developer_ergonomics: 48.3
    discoverability: 78.6
    operational_transparency: 33.3
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 57.7
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 7
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 37.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/spycloud/spycloud-2026-08-17T082052.png
security:
- kind: authentication
  name: SpyCloud Authentication
  slug: spycloud-authentication
  summary_line: apiKey · 2 schemes
- kind: domain-security
  name: SpyCloud Domain Security
  slug: spycloud-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
- kind: vulnerability-disclosure
  name: SpyCloud Vulnerability Disclosure
  slug: spycloud-vulnerability-disclosure
  summary_line: security.txt · contact published
- kind: trust-center
  name: SpyCloud Trust Center
  slug: spycloud-trust-center
  summary_line: SOC 2, ISO 27001
skill_count: 9
skills:
- name: Monitor compromised cards by BIN
  slug: spycloud-compromised-card-monitoring
  url: https://artifacts.apis.io/spycloud/skills/spycloud-compromised-card-monitoring.md
- name: Check a consumer login for credential exposure
  slug: spycloud-consumer-login-risk-check
  url: https://artifacts.apis.io/spycloud/skills/spycloud-consumer-login-risk-check.md
- name: Size up exposure for a domain or email without pulling records
  slug: spycloud-domain-exposure-assessment
  url: https://artifacts.apis.io/spycloud/skills/spycloud-domain-exposure-assessment.md
- name: Triage employee credential exposure
  slug: spycloud-employee-ato-triage
  url: https://artifacts.apis.io/spycloud/skills/spycloud-employee-ato-triage.md
- name: Correlate an identity across recaptured data with IDLink
  slug: spycloud-identity-correlation-idlink
  url: https://artifacts.apis.io/spycloud/skills/spycloud-identity-correlation-idlink.md
- name: Investigate a malware-infected device and its exposed applications
  slug: spycloud-malware-infection-remediation
  url: https://artifacts.apis.io/spycloud/skills/spycloud-malware-infection-remediation.md
- name: Screen a password against compromised-credential data
  slug: spycloud-nist-password-screening
  url: https://artifacts.apis.io/spycloud/skills/spycloud-nist-password-screening.md
- name: Find stolen session cookies for a domain
  slug: spycloud-session-hijacking-exposure
  url: https://artifacts.apis.io/spycloud/skills/spycloud-session-hijacking-exposure.md
- name: Pivot across recaptured data to profile a threat actor
  slug: spycloud-threat-actor-investigation
  url: https://artifacts.apis.io/spycloud/skills/spycloud-threat-actor-investigation.md
slug: spycloud
tags:
- Cybersecurity
- Threat Intelligence
- Identity
- Fraud Prevention
- Account Takeover
- Dark Web
- Breach Data
- Malware
- Authentication
- Security
website: https://spycloud.com/
---
