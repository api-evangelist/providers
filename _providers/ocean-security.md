---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - authentication
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-aware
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
    error_semantics: verified
    event_surface_described: false
    idempotency: false
    markdown_negotiation: true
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
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 26.5
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 3
  human_in_the_loop: 0
  name: Ocean Security Agentic Access
  operation_count: 20
  slug: ocean-security-agentic-access
  summary_line: 20 operations · 3 acting
api_count: 1
apis:
- baseURL: https://api.ocean.security
  baseurl_source: declared
  description: Security metrics and analytics endpoints
  name: Ocean Security Metrics API
  slug: ocean-security-metrics-api
- baseURL: https://api.ocean.security
  baseurl_source: declared
  description: Manage tenant allow/deny list entries
  name: Ocean Security Settings API
  slug: ocean-security-settings-api
- baseURL: https://api.ocean.security
  baseurl_source: declared
  description: Phishing report (SONAR) management and response analytics
  name: Ocean Security Sonar API
  slug: ocean-security-sonar-api
- baseURL: https://api.ocean.security
  baseurl_source: declared
  description: Operations for retrieving threat information
  name: Ocean Security Threats API
  slug: ocean-security-threats-api
artifact_total: 16
collections:
- collection_type: open
  name: Ocean Security Metrics API
  slug: open-ocean-security-metrics-api
- collection_type: open
  name: Ocean Security Metrics Settings API
  slug: open-ocean-security-settings-api
- collection_type: open
  name: Ocean Security Metrics Sonar API
  slug: open-ocean-security-sonar-api
- collection_type: open
  name: Ocean Security Metrics Threats API
  slug: open-ocean-security-threats-api
common:
- group: other
  href: https://artifacts.apis.io/ocean-security/capabilities/ocean-security-capability-edges.yml
  title: Ocean Security Business Capability Map
  type: CapabilityMap
  url: capabilities/ocean-security-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/ocean-security/skills/ocean-security-investigate-phishing-reports.md
  title: ''
  type: AgentSkill
  url: skills/ocean-security-investigate-phishing-reports.md
- group: agent
  href: https://artifacts.apis.io/ocean-security/mcp/ocean-security-mcp.yml
  title: ''
  type: X-MCPServerCandidate
  url: mcp/ocean-security-mcp.yml
- group: other
  href: https://artifacts.apis.io/ocean-security/overlays/ocean-security-openapi-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/ocean-security-openapi-overlay.yaml
- group: agent
  href: https://artifacts.apis.io/ocean-security/agentic-access/ocean-security-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/ocean-security-agentic-access.yml
- group: start
  title: ''
  type: DeveloperPortal
  url: https://docs.ocean.security/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.ocean.security/api-reference/introduction
- group: docs
  title: ''
  type: APIReference
  url: https://docs.ocean.security/api-reference/introduction
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.ocean.security/documentation/getting-started
- group: company
  title: ''
  type: Website
  url: https://ocean.security
- group: company
  title: ''
  type: Blog
  url: https://ocean.security/resources/blog
- group: auth
  title: ''
  type: TrustCenter
  url: https://trust.ocean.security/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://ocean.security/legal/terms-of-use
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://ocean.security/legal/privacy-policy
- group: start
  title: ''
  type: SignUp
  url: https://ocean.security/demo
- group: agent
  href: https://artifacts.apis.io/ocean-security/llms/ocean-security-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/ocean-security-llms.txt
- group: auth
  href: https://artifacts.apis.io/ocean-security/authentication/ocean-security-authentication.yml
  title: ''
  type: Authentication
  url: authentication/ocean-security-authentication.yml
- group: auth
  href: https://artifacts.apis.io/ocean-security/security/ocean-security-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/ocean-security-domain-security.yml
- group: design
  href: https://artifacts.apis.io/ocean-security/conventions/ocean-security-conventions.yml
  title: ''
  type: Conventions
  url: conventions/ocean-security-conventions.yml
- group: design
  href: https://artifacts.apis.io/ocean-security/lifecycle/ocean-security-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/ocean-security-lifecycle.yml
- group: agent
  href: https://artifacts.apis.io/ocean-security/well-known/ocean-security-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/ocean-security-well-known.yml
- group: commercial
  href: https://artifacts.apis.io/ocean-security/terms/ocean-security-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/ocean-security-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/ocean-security/privacy/ocean-security-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/ocean-security-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/ocean-security/compliance/ocean-security-compliance.yml
  title: ''
  type: Attestations
  url: compliance/ocean-security-compliance.yml
- group: other
  href: https://artifacts.apis.io/ocean-security/eligibility/ocean-security-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/ocean-security-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/ocean-security/data-license/ocean-security-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/ocean-security-data-license.yml
created: '2026-07-17'
description: Ocean Security (Ocean) is an AI-native, agentic email security platform that stops targeted, AI-powered email attacks that surface-level detection tools miss. At its core is Ray, an autonomous investigation engine that reviews every inbound email in real time — checking the sender, content, links, technical infrastructure, and business context to decide whether a message can be trusted — enabling enterprises to stop phishing, business email compromise (BEC), impersonation, and financial fraud. The platform pairs deep email investigation with autonomous SOC triage and real-time employee inbox guidance. Ocean's REST API gives security teams programmatic access to detected threats, phishing reports (SONAR), allow/deny list settings, and ROI/security metrics such as hours saved and financial loss prevented. Founded in Israel and backed by Lightspeed Venture Partners, Ocean protects hundreds of thousands of mailboxes across Global Fortune 500 organizations.
image: https://ocean.security/favicon.ico
layout: provider
modified: '2026-07-20'
name: Ocean Security
nav: Providers
network: true
overview: 'Ocean Security publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 4 APIs, including Metrics API, Settings API, Sonar API, and 1 more. Tagged areas include Company, Security, Email Security, Cybersecurity, and Phishing.


  The Ocean Security catalog on APIs.io includes 1 Spectral governance ruleset.


  Ocean Security''s developer surface includes documentation, API reference, getting-started guide, engineering blog, signup flow, authentication, and 20 more developer resources.'
random_paper: 11
rules:
- authorship: generated
  effective_rule_count: 100
  extends:
  - spectral:oas
  name: Ocean Security API Rules
  rule_count: 59
  severity_counts:
    error: 54
    hint: 0
    info: 1
    warn: 4
  slug: ocean-security-rules
score:
  band: developing
  composite: 41.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.81
      facet: regulatory
      mean: 15.1
      score: 20.5
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 41.35
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 41.46
  coverage:
    artifact_dirs: 28
    catalog_earned: 41.5
    catalog_earned_first_party: 0.0
    catalog_gap: 73.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 44.7
    contract_governance: 18.2
    contract_quality: 58.6
    developer_ergonomics: 41.3
    discoverability: 73.2
    operational_transparency: 0.0
  previous_composite: 41.5
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 4
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 20.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/ocean-security/ocean-security-2026-08-07T185923.png
security:
- kind: authentication
  name: Ocean Security Authentication
  slug: ocean-security-authentication
  summary_line: apiKey · 1 scheme
- kind: domain-security
  name: Ocean Security Domain Security
  slug: ocean-security-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
skill_count: 4
skills:
- name: Investigate SONAR phishing reports
  slug: ocean-security-investigate-phishing-reports
  url: https://artifacts.apis.io/ocean-security/skills/ocean-security-investigate-phishing-reports.md
- name: Manage the tenant allow/deny list
  slug: ocean-security-manage-allow-deny-list
  url: https://artifacts.apis.io/ocean-security/skills/ocean-security-manage-allow-deny-list.md
- name: Report security ROI and posture metrics
  slug: ocean-security-report-security-roi
  url: https://artifacts.apis.io/ocean-security/skills/ocean-security-report-security-roi.md
- name: Triage recent email threats
  slug: ocean-security-triage-recent-threats
  url: https://artifacts.apis.io/ocean-security/skills/ocean-security-triage-recent-threats.md
slug: ocean-security
tags:
- Company
- Security
- Email Security
- Cybersecurity
- Phishing
- Threat Detection
- Email
- Anti-Phishing
- Artificial Intelligence
- Threat Intelligence
website: https://ocean.security
---
