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
    agentic_access: false
    agentic_commerce: false
    auth_clarity: bearer
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: documented
    event_surface_described: verified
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
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 22.5
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Celona Orchestrator REST API for network monitoring, event querying, device experience, system status, and audit logs. Authenticated with an X-API-Key generated in the Orchestrator.
  name: Celona API
  slug: celona-api
artifact_total: 9
asyncapis:
- description: ''
  name: Celona Events Webhooks
  slug: celona-events-webhooks
common:
- group: company
  title: ''
  type: Website
  url: https://celona.io
- group: start
  title: ''
  type: DeveloperPortal
  url: http://docs.celona.io/en/collections/3911889-developer-documentation
- group: docs
  title: ''
  type: Documentation
  url: http://docs.celona.io/en/
- group: docs
  title: ''
  type: APIReference
  url: http://docs.celona.io/en/articles/13613033-events-api-documentation
- group: start
  title: ''
  type: GettingStarted
  url: http://docs.celona.io/en/articles/5471140-introduction-to-celona-apis
- group: operate
  title: ''
  type: Support
  url: https://support.celona.io/
- group: company
  title: ''
  type: Blog
  url: https://www.celona.io/private-mobile-network-blog
- group: start
  title: ''
  type: Login
  url: https://cso.celona.io/auth/login
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.celona.io/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.celona.io/privacy
- group: operate
  title: ''
  type: StatusPage
  url: https://status.celona.io
- group: operate
  title: ''
  type: Deprecation
  url: http://docs.celona.io/en/articles/7828531-api-endpoints-for-events
- group: auth
  href: https://artifacts.apis.io/celona/authentication/celona-authentication.yml
  title: ''
  type: Authentication
  url: authentication/celona-authentication.yml
- group: design
  href: https://artifacts.apis.io/celona/conventions/celona-conventions.yml
  title: ''
  type: Conventions
  url: conventions/celona-conventions.yml
- group: design
  href: https://artifacts.apis.io/celona/errors/celona-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/celona-problem-types.yml
- group: design
  href: https://artifacts.apis.io/celona/lifecycle/celona-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/celona-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/celona/conformance/celona-conformance.yml
  title: ''
  type: Conformance
  url: conformance/celona-conformance.yml
- group: auth
  title: ''
  type: Compliance
  url: https://www.celona.io/security
- group: auth
  href: https://artifacts.apis.io/celona/security/celona-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/celona-trust-center.yml
- group: auth
  title: ''
  type: Security
  url: https://www.celona.io/security
- group: auth
  href: https://artifacts.apis.io/celona/security/celona-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/celona-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/celona/security/celona-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/celona-domain-security.yml
- group: design
  href: https://artifacts.apis.io/celona/asyncapi/celona-events-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/celona-events-webhooks.yml
- group: agent
  href: https://artifacts.apis.io/celona/mcp/celona-mcp.yml
  title: ''
  type: X-MCPServerCandidate
  url: mcp/celona-mcp.yml
- group: agent
  href: https://artifacts.apis.io/celona/llms/celona-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/celona-llms.txt
- group: agent
  href: https://artifacts.apis.io/celona/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: commercial
  href: https://artifacts.apis.io/celona/terms/celona-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/celona-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/celona/privacy/celona-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/celona-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/celona/eligibility/celona-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/celona-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/celona/ai-preferences/celona-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/celona-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/celona/data-license/celona-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/celona-data-license.yml
created: '2026-07-17'
description: Celona provides enterprise private 5G and LTE cellular networking that connects where Wi-Fi cannot reach. The platform combines Celona Edge appliances, indoor and outdoor 5G Access Points, and the cloud-delivered Celona Orchestrator (CSO) for zero-touch provisioning, policy, and lifecycle management over CBRS and shared spectrum. Celona exposes a REST API surface through the Orchestrator for network monitoring, event querying, device experience, system status (Edge and Access Point CPU, memory, and uptime), and account audit logs, authenticated with an X-API-Key generated in the Orchestrator. It serves manufacturing, logistics, healthcare, higher education, oil and gas, and other industries needing mission-critical wireless.
image: https://cdn.prod.website-files.com/5e3277d251fd9e4b90615367/6450b4ba92a91d1652d39d1a_Home.png
layout: provider
modified: '2026-07-18'
name: Celona
nav: Providers
network: true
overview: 'Celona is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Networking, Private Cellular, 5G, and LTE.


  The Celona catalog on APIs.io includes 1 event-driven AsyncAPI specification.


  Celona''s developer surface includes documentation, API reference, getting-started guide, support, engineering blog, authentication, and 25 more developer resources.'
random_paper: 26
score:
  band: developing
  composite: 45.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.07
      facet: regulatory
      mean: 20.4
      score: 27.5
      weight: 0.15
    base: 44.27
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 45.34
  coverage:
    artifact_dirs: 22
    catalog_earned: 37.0
    catalog_earned_first_party: 0.0
    catalog_gap: 78.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 48.9
    contract_governance: 18.2
    contract_quality: 39.0
    developer_ergonomics: 57.6
    discoverability: 73.2
    operational_transparency: 28.6
  previous_composite: 45.3
  provenance:
    conformance: first-party
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    jurisdictions:
    - jurisdiction: EU
      standard: gdpr
    jurisdictions_satisfied: 1
    matched_via: tags
    regime: Telecommunications
    regime_id: telecommunications
    score: 27.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/celona/celona-2026-07-25T204906.png
security:
- kind: authentication
  name: Celona Authentication
  slug: celona-authentication
  summary_line: apiKey · 1 scheme
- kind: domain-security
  name: Celona Domain Security
  slug: celona-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Celona Vulnerability Disclosure
  slug: celona-vulnerability-disclosure
  summary_line: no policy recorded
- kind: trust-center
  name: Celona Trust Center
  slug: celona-trust-center
  summary_line: SOC 2, GDPR
skill_count: 3
skills:
- name: Fetch Celona account audit logs
  slug: celona-fetch-audit-logs
  url: https://artifacts.apis.io/celona/skills/celona-fetch-audit-logs.md
- name: Query Celona network events
  slug: celona-query-network-events
  url: https://artifacts.apis.io/celona/skills/celona-query-network-events.md
- name: Subscribe to Celona network alerts
  slug: celona-subscribe-to-alerts
  url: https://artifacts.apis.io/celona/skills/celona-subscribe-to-alerts.md
slug: celona
tags:
- Company
- Networking
- Private Cellular
- 5G
- LTE
- CBRS
- Wireless
- Network Monitoring
- Telecommunications
- IoT
website: https://celona.io
---
