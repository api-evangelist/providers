---
access_model:
  confidence: high
  gated: none
  gated_source:
  - onboarding
  label: Freemium · Self-serve signup
  onboarding: self-serve
  pricing: freemium
  public: false
  source:
  - plans
  - authentication
  - rate-limits
  - security
  trial: false
  try_now: true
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
    error_semantics: verified
    event_surface_described: verified
    idempotency: false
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
    rate_limit_signal: verified
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 37.0
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 48
  human_in_the_loop: 4
  name: isMalicious Agentic Access
  operation_count: 178
  slug: ismalicious-com-agentic-access
  summary_line: 178 operations · 48 acting · 4 human-in-the-loop
api_count: 1
apis:
- baseURL: https://api.ismalicious.com
  baseurl_source: declared
  description: Prioritized SOC action queue
  name: isMalicious Action Center API
  slug: ismalicious-com-action-center-api
- baseURL: https://api.ismalicious.com
  baseurl_source: declared
  description: Alerting trends and metrics
  name: isMalicious Alerts API
  slug: ismalicious-com-alerts-api
- baseURL: https://api.ismalicious.com
  baseurl_source: declared
  description: Download blocklists and read their generation stats
  name: isMalicious Blocklist API
  slug: ismalicious-com-blocklist-api
- baseURL: https://api.ismalicious.com
  baseurl_source: declared
  description: Executive risk briefs
  name: isMalicious Briefs API
  slug: ismalicious-com-briefs-api
- baseURL: https://api.ismalicious.com
  baseurl_source: declared
  description: 'SOC case workspace: cases and their evidence timeline'
  name: isMalicious Cases API
  slug: ismalicious-com-cases-api
- baseURL: https://api.ismalicious.com
  baseurl_source: declared
  description: Threat intelligence check endpoints for IPs, domains, URLs, and file hashes
  name: isMalicious Check API
  slug: ismalicious-com-check-api
- baseURL: https://api.ismalicious.com
  baseurl_source: declared
  description: 'CVE catalog: lookup by id, search and recent list (authenticated, one request each) and public statistics (EPSS, exploitation signals, time series — no authentication, not metered)'
  name: isMalicious Cve API
  slug: ismalicious-com-cve-api
- baseURL: https://api.ismalicious.com
  baseurl_source: declared
  description: 'isinjected gate: prompt-injection scanning and link reputation for AI agents (own scan meter)'
  name: isMalicious Gate API
  slug: ismalicious-com-gate-api
- baseURL: https://api.ismalicious.com
  baseurl_source: declared
  description: 'Inbound-message scan: what a mail''s structure and the dataset say about it (gate scan meter, one unit per message)'
  name: isMalicious Mail API
  slug: ismalicious-com-mail-api
- baseURL: https://api.ismalicious.com
  baseurl_source: declared
  description: Watch ownership and authenticated monitoring
  name: isMalicious Monitoring API
  slug: ismalicious-com-monitoring-api
- baseURL: https://api.ismalicious.com
  baseurl_source: declared
  description: Dataset freshness and data-ops pipeline status
  name: isMalicious Platform API
  slug: ismalicious-com-platform-api
- baseURL: https://api.ismalicious.com
  baseurl_source: declared
  description: 'Ransomware intelligence from the cached ransomware.live datasets: victims, groups, sectors, press. Authenticated, one request each except `/ransomware/live-quota`'
  name: isMalicious Ransomware API
  slug: ismalicious-com-ransomware-api
- baseURL: https://api.ismalicious.com
  baseurl_source: declared
  description: Search for similar malicious domains
  name: isMalicious Search API
  slug: ismalicious-com-search-api
- baseURL: https://api.ismalicious.com
  baseurl_source: declared
  description: Public dataset statistics — no authentication, not metered
  name: isMalicious Stats API
  slug: ismalicious-com-stats-api
- baseURL: https://api.ismalicious.com
  baseurl_source: declared
  description: Submit new threat intelligence sources
  name: isMalicious Submit API
  slug: ismalicious-com-submit-api
- baseURL: https://api.ismalicious.com
  baseurl_source: declared
  description: 'Vulnerability monitoring of the organisation''s stack: watched sources (a domain, a lockfile/SBOM project, a manual stack), findings with the affected range and the fix, the alert policy. API key or se'
  name: isMalicious Surveillance API
  slug: ismalicious-com-surveillance-api
- baseURL: https://api.ismalicious.com
  baseurl_source: declared
  description: TAXII 2.1 / STIX 2.1 threat-intelligence feed (Pro and Enterprise). Never decrements the monthly request quota
  name: isMalicious Taxii API
  slug: ismalicious-com-taxii-api
- baseURL: https://api.ismalicious.com
  baseurl_source: declared
  description: Trust assessment contract
  name: isMalicious Trust API
  slug: ismalicious-com-trust-api
- baseURL: https://api.ismalicious.com
  baseurl_source: declared
  description: Webhook event catalog
  name: isMalicious Webhooks API
  slug: ismalicious-com-webhooks-api
artifact_total: 36
asyncapis:
- description: ''
  name: Ismalicious Com Webhooks
  slug: ismalicious-com-webhooks
common:
- group: other
  href: https://artifacts.apis.io/ismalicious-com/capabilities/ismalicious-com-capability-edges.yml
  title: isMalicious Business Capability Map
  type: CapabilityMap
  url: capabilities/ismalicious-com-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/ismalicious-com/agentic-access/ismalicious-com-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/ismalicious-com-agentic-access.yml
- group: operate
  href: https://artifacts.apis.io/ismalicious-com/rate-limits/ismalicious-com-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/ismalicious-com-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/ismalicious-com/plans/ismalicious-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/ismalicious-com-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/ismalicious-com/rules/ismalicious-com-rules.yml
  title: ''
  type: Spectral
  url: rules/ismalicious-com-rules.yml
- group: design
  href: https://artifacts.apis.io/ismalicious-com/json-ld/ismalicious-com-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/ismalicious-com-context.jsonld
- group: design
  href: https://artifacts.apis.io/ismalicious-com/vocabulary/ismalicious-com-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/ismalicious-com-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/ismalicious-com/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/ismalicious-com/asyncapi/ismalicious-com-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/ismalicious-com-webhooks.yml
- group: design
  href: https://artifacts.apis.io/ismalicious-com/data-model/ismalicious-com-data-model.yml
  title: ''
  type: DataModel
  url: data-model/ismalicious-com-data-model.yml
- group: design
  href: https://artifacts.apis.io/ismalicious-com/conventions/ismalicious-com-conventions.yml
  title: ''
  type: Conventions
  url: conventions/ismalicious-com-conventions.yml
- group: auth
  href: https://artifacts.apis.io/ismalicious-com/authentication/ismalicious-com-authentication.yml
  title: ''
  type: Authentication
  url: authentication/ismalicious-com-authentication.yml
- group: design
  href: https://artifacts.apis.io/ismalicious-com/errors/ismalicious-com-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/ismalicious-com-problem-types.yml
- group: design
  href: https://artifacts.apis.io/ismalicious-com/conformance/ismalicious-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/ismalicious-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/ismalicious-com/llms/ismalicious-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/ismalicious-com-llms.txt
- group: auth
  href: https://artifacts.apis.io/ismalicious-com/well-known/ismalicious-com-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/ismalicious-com-security.txt
- group: agent
  href: https://artifacts.apis.io/ismalicious-com/well-known/ismalicious-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/ismalicious-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/ismalicious-com/hosts/ismalicious-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/ismalicious-com-hosts.yml
- group: design
  title: ''
  type: Webhooks
  url: https://ismalicious.com/api-docs/webhooks
- group: auth
  title: ''
  type: TrustCenter
  url: https://ismalicious.com/trust
- group: commercial
  title: ''
  type: TermsOfService
  url: https://ismalicious.com/terms
- group: operate
  title: ''
  type: Support
  url: https://ismalicious.com/support
- group: auth
  title: ''
  type: Security
  url: https://ismalicious.com/security
- group: start
  title: ''
  type: Sandbox
  url: https://ismalicious.com/api-docs/playground
- group: build
  title: ''
  type: SDKs
  url: https://ismalicious.com/api-docs/sdks
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://ismalicious.com/privacy
- group: commercial
  title: ''
  type: Pricing
  url: https://ismalicious.com/pricing
- group: start
  title: ''
  type: Login
  url: https://ismalicious.com/auth/login
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/hexablob
- group: operate
  title: ''
  type: ChangeLog
  url: https://ismalicious.com/changelog
- group: company
  title: ''
  type: Blog
  url: https://ismalicious.com/blog
- group: docs
  title: ''
  type: Documentation
  url: https://docs.ismalicious.com/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://api.ismalicious.com\\\
- group: docs
  title: ''
  type: APIReference
  url: https://ismalicious.com/api
- group: auth
  href: https://artifacts.apis.io/ismalicious-com/security/ismalicious-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/ismalicious-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://ismalicious.com/
created: '2026-11-12'
description: isMalicious provides threat intelligence APIs that allow users to lookup IPs, domains, URLs, email addresses, phone numbers, crypto wallets, file hashes, CVEs, and ASN data. The platform emphasizes evidence-first investigations, offering free tier access with 250 requests per month and paid plans for higher volume and STIX/TAXII feeds. It integrates with SIEMs and threat intel platforms, delivering real-time data to enhance security operations.
image: https://ismalicious.com/opengraph-image.jpg
json_schemas:
- name: BlocklistSchedule
  property_count: 7
  slug: ismalicious-com-blocklist-schedule
- name: CheckResponse
  property_count: 52
  slug: ismalicious-com-check-response
- name: CreateSourceRequest
  property_count: 0
  slug: ismalicious-com-create-source-request
- name: ExposureResponse
  property_count: 11
  slug: ismalicious-com-exposure-response
- name: MailScanResponse
  property_count: 14
  slug: ismalicious-com-mail-scan-response
- name: PasswordCheckResponse
  property_count: 11
  slug: ismalicious-com-password-check-response
jsonld:
- class_count: 120
  name: Ismalicious Com Context
  property_count: 412
  slug: ismalicious-com-context
layout: provider
modified: '2026-11-12'
name: isMalicious
nav: Providers
network: true
overview: 'isMalicious publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 19 APIs, including Action Center API, Alerts API, Blocklist API, and 16 more. Tagged areas include Company, Threat Intelligence, Cybersecurity, STIX, and Threat Data.


  The isMalicious catalog on APIs.io includes 1 event-driven AsyncAPI specification, 1 JSON-LD context, and 1 Spectral governance ruleset.


  isMalicious'' developer surface includes authentication, support, sandbox, pricing, changelog, engineering blog, documentation, and 29 more developer resources.'
plans:
- name: isMalicious Plans Pricing
  plan_count: 4
  slug: ismalicious-com-plans-pricing
random_paper: 30
rate_limits:
- limit_count: 7
  name: isMalicious Rate Limits
  slug: ismalicious-com-rate-limits
rules:
- authorship: generated
  effective_rule_count: 110
  extends:
  - spectral:oas
  name: isMalicious API Rules
  rule_count: 69
  severity_counts:
    error: 49
    hint: 0
    info: 7
    warn: 13
  slug: ismalicious-com-rules
score:
  band: strong
  composite: 62.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.07
      facet: regulatory
      mean: 15.1
      score: 28.9
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 61.58
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 62.94
  coverage:
    artifact_dirs: 29
    catalog_earned: 86.8
    catalog_earned_first_party: 24.0
    catalog_gap: 28.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 68.1
    contract_governance: 35.6
    contract_quality: 75.3
    developer_ergonomics: 45.9
    discoverability: 73.2
    operational_transparency: 64.3
  previous_composite: 62.9
  provenance:
    agentic_access: derived
    conformance: first-party
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 19
    mcp: unknown
    skills: derived
  regulatory:
    applies: true
    jurisdictions:
    - jurisdiction: US
      standard: hipaa
    jurisdictions_satisfied: 1
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 28.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/ismalicious-com/ismalicious-com-2026-12-08T221350.png
security:
- kind: authentication
  name: isMalicious Authentication
  slug: ismalicious-com-authentication
  summary_line: 4 schemes
- kind: domain-security
  name: isMalicious Domain Security
  slug: ismalicious-com-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 3
skills:
- name: ismalicious-com-check-indicator
  slug: ismalicious-com-check-indicator
  url: https://artifacts.apis.io/ismalicious-com/skills/ismalicious-com-check-indicator.md
- name: ismalicious-com-gate-scan-workflow
  slug: ismalicious-com-gate-scan-workflow
  url: https://artifacts.apis.io/ismalicious-com/skills/ismalicious-com-gate-scan-workflow.md
- name: ismalicious-com-manage-case-evidence
  slug: ismalicious-com-manage-case-evidence
  url: https://artifacts.apis.io/ismalicious-com/skills/ismalicious-com-manage-case-evidence.md
slug: ismalicious-com
tags:
- Company
- Threat Intelligence
- Cybersecurity
- STIX
- Threat Data
website: https://ismalicious.com/
---
