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
  band: agent-native
  dimensions:
    agent_card: conformant
    agent_skills: verified
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: deployed
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: verified
    event_surface_described: verified
    idempotency: verified
    markdown_negotiation: true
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
    protected_resource_metadata: verified
    rate_limit_signal: verified
    ratelimit_headers_declared: partial
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 64.5
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 19
  human_in_the_loop: 3
  name: InboxGuard Agentic Access
  operation_count: 40
  slug: inboxguard-io-agentic-access
  summary_line: 40 operations · 19 acting · 3 human-in-the-loop
api_count: 1
apis:
- baseURL: https://api.inboxguard.io
  baseurl_source: declared
  description: API keys and account metadata.
  name: InboxGuard Account API
  slug: inboxguard-io-account-api
- baseURL: https://api.inboxguard.io
  baseurl_source: declared
  description: Posture-change alerts.
  name: InboxGuard Alerts API
  slug: inboxguard-io-alerts-api
- baseURL: https://api.inboxguard.io
  baseurl_source: declared
  description: Manage monitored domains.
  name: InboxGuard Domains API
  slug: inboxguard-io-domains-api
- baseURL: https://api.inboxguard.io
  baseurl_source: declared
  description: Third-party reputation and inbox-placement integrations (Microsoft SNDS, seed-list testing).
  name: InboxGuard Integrations API
  slug: inboxguard-io-integrations-api
- baseURL: https://api.inboxguard.io
  baseurl_source: declared
  description: 'Agency portfolio: org-wide multi-domain rollup and client grouping.'
  name: InboxGuard Portfolio API
  slug: inboxguard-io-portfolio-api
- baseURL: https://api.inboxguard.io
  baseurl_source: declared
  description: DMARC aggregate reports and scan history.
  name: InboxGuard Reports API
  slug: inboxguard-io-reports-api
- baseURL: https://api.inboxguard.io
  baseurl_source: declared
  description: Run deliverability and authentication scans.
  name: InboxGuard Scanning API
  slug: inboxguard-io-scanning-api
- baseURL: https://api.inboxguard.io
  baseurl_source: declared
  description: Health and status.
  name: InboxGuard System API
  slug: inboxguard-io-system-api
- baseURL: https://api.inboxguard.io
  baseurl_source: declared
  description: The webhooks API from InboxGuard — 0 operation(s) for webhooks.
  name: InboxGuard Webhooks API
  slug: inboxguard-io-webhooks-api
artifact_total: 23
asyncapis:
- description: ''
  name: Inboxguard Io Webhooks
  slug: inboxguard-io-webhooks
common:
- group: other
  href: https://artifacts.apis.io/inboxguard-io/capabilities/inboxguard-io-capability-edges.yml
  title: InboxGuard Business Capability Map
  type: CapabilityMap
  url: capabilities/inboxguard-io-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/inboxguard-io/agentic-access/inboxguard-io-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/inboxguard-io-agentic-access.yml
- group: design
  href: https://artifacts.apis.io/inboxguard-io/rules/inboxguard-io-rules.yml
  title: ''
  type: Spectral
  url: rules/inboxguard-io-rules.yml
- group: design
  href: https://artifacts.apis.io/inboxguard-io/json-ld/inboxguard-io-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/inboxguard-io-context.jsonld
- group: design
  href: https://artifacts.apis.io/inboxguard-io/vocabulary/inboxguard-io-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/inboxguard-io-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/inboxguard-io/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/inboxguard-io/asyncapi/inboxguard-io-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/inboxguard-io-webhooks.yml
- group: design
  href: https://artifacts.apis.io/inboxguard-io/data-model/inboxguard-io-data-model.yml
  title: ''
  type: DataModel
  url: data-model/inboxguard-io-data-model.yml
- group: design
  href: https://artifacts.apis.io/inboxguard-io/conventions/inboxguard-io-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/inboxguard-io-conventions.yml
- group: design
  href: https://artifacts.apis.io/inboxguard-io/conventions/inboxguard-io-conventions.yml
  title: ''
  type: Conventions
  url: conventions/inboxguard-io-conventions.yml
- group: design
  href: https://artifacts.apis.io/inboxguard-io/errors/inboxguard-io-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/inboxguard-io-problem-types.yml
- group: design
  href: https://artifacts.apis.io/inboxguard-io/conformance/inboxguard-io-conformance.yml
  title: ''
  type: Conformance
  url: conformance/inboxguard-io-conformance.yml
- group: agent
  href: https://artifacts.apis.io/inboxguard-io/llms/inboxguard-io-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/inboxguard-io-llms.txt
- group: other
  href: https://artifacts.apis.io/inboxguard-io/a2a/inboxguard-io-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/inboxguard-io-a2a.yml
- group: agent
  href: https://artifacts.apis.io/inboxguard-io/well-known/inboxguard-io-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/inboxguard-io-well-known.yml
- group: other
  href: https://artifacts.apis.io/inboxguard-io/hosts/inboxguard-io-hosts.yml
  title: ''
  type: Hosts
  url: hosts/inboxguard-io-hosts.yml
- group: other
  href: https://artifacts.apis.io/inboxguard-io/vendors/inboxguard-io-vendors.yml
  title: ''
  type: Vendors
  url: vendors/inboxguard-io-vendors.yml
- group: auth
  href: https://artifacts.apis.io/inboxguard-io/scopes/inboxguard-io-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/inboxguard-io-scopes.yml
- group: auth
  href: https://artifacts.apis.io/inboxguard-io/authentication/inboxguard-io-authentication.yml
  title: ''
  type: Authentication
  url: authentication/inboxguard-io-authentication.yml
- group: auth
  href: https://artifacts.apis.io/inboxguard-io/security/inboxguard-io-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/inboxguard-io-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://inboxguard.io/
- group: agent
  title: Agent Skills Index
  type: AgentSkills
  url: https://inboxguard.io/.well-known/agent-skills/index.json
created: '2026-11-12'
description: InboxGuard provides continuous monitoring of email authentication and deliverability mechanisms, including SPF, DKIM, DMARC, MTA‑STS, TLS‑RPT, BIMI, and DNS blocklists, for engineering teams that send transactional and lifecycle email. It offers daily scans, instant alerts, hosted DMARC aggregate‑report ingestion, and one‑click DNS remediation, with a free trial and tiered pricing for multiple domains. The service is operated by movaMedia, Inc. and includes API access for developers and AI agents.
image: https://inboxguard.io/og-image.png
json_schemas:
- name: AnalyzeHeadersResult
  property_count: 5
  slug: inboxguard-io-analyze-headers-result
- name: DeliverabilityReport
  property_count: 11
  slug: inboxguard-io-deliverability-report
- name: DmarcReportsResponse
  property_count: 7
  slug: inboxguard-io-dmarc-reports-response
- name: DnsDiffResult
  property_count: 9
  slug: inboxguard-io-dns-diff-result
- name: DomainDetail
  property_count: 5
  slug: inboxguard-io-domain-detail
- name: ScanResult
  property_count: 16
  slug: inboxguard-io-scan-result
jsonld:
- class_count: 57
  name: Inboxguard Io Context
  property_count: 199
  slug: inboxguard-io-context
layout: provider
modified: '2026-11-12'
name: InboxGuard
nav: Providers
network: true
overview: 'InboxGuard publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 9 APIs, including Account API, Alerts API, Domains API, and 6 more. Tagged areas include Email Deliverability, DMARC, DNS Monitoring, Authentication, and Security.


  The InboxGuard catalog on APIs.io includes 1 event-driven AsyncAPI specification, 1 JSON-LD context, and 1 Spectral governance ruleset.


  InboxGuard''s developer surface includes authentication and 21 more developer resources.'
random_paper: 16
rules:
- authorship: generated
  effective_rule_count: 117
  extends:
  - spectral:oas
  name: InboxGuard API Rules
  rule_count: 76
  severity_counts:
    error: 59
    hint: 0
    info: 1
    warn: 16
  slug: inboxguard-io-rules
scopes:
- name: InboxGuard Scopes
  scope_count: 2
  slug: inboxguard-io-scopes
  summary_line: 2 scopes · clientCredentials
score:
  band: thin
  composite: 32.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.83
      facet: regulatory
      mean: 15.1
      score: 20.6
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 32.66
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 32.78
  coverage:
    artifact_dirs: 25
    catalog_earned: 62.8
    catalog_earned_first_party: 0.0
    catalog_gap: 52.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 0.0
    contract_governance: 22.0
    contract_quality: 76.4
    developer_ergonomics: 13.4
    discoverability: 73.2
    operational_transparency: 7.1
  previous_composite: 32.8
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 9
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 20.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/inboxguard-io/inboxguard-io-2026-12-08T220248.png
security:
- kind: authentication
  name: InboxGuard Authentication
  slug: inboxguard-io-authentication
  summary_line: http/oauth2 · 2 schemes
- kind: domain-security
  name: InboxGuard Domain Security
  slug: inboxguard-io-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 1
skills:
- name: get-health
  slug: inboxguard-io-getHealth
  url: https://artifacts.apis.io/inboxguard-io/skills/inboxguard-io-getHealth.md
slug: inboxguard-io
tags:
- Email Deliverability
- DMARC
- DNS Monitoring
- Authentication
- Security
website: https://inboxguard.io/
---
