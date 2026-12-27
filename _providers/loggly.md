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
    error_semantics: documented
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
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 5.3
  scored_at: '2026-12-26'
api_count: 2
apis:
- description: 'REST API (apiv2) for searching and retrieving log events: initiate a search to get an RSID, then page results via the events/iterate endpoints, enumerate indexed fields with the fields/facet API, and '
  name: Loggly Event Retrieval API
  slug: loggly-event-retrieval-api
- description: Bulk/single event ingestion API. POST or GET log events to Loggly using a customer token; supports plain text and JSON payloads over HTTPS.
  name: Loggly HTTP/S Event Endpoint
  slug: loggly-https-event-endpoint
artifact_total: 6
common:
- group: company
  title: ''
  type: Website
  url: https://www.solarwinds.com/
- group: auth
  href: https://artifacts.apis.io/loggly/security/loggly-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/loggly-domain-security.yml
- group: start
  title: ''
  type: DeveloperPortal
  url: https://documentation.solarwinds.com/en/success_center/loggly/content/loggly-documentation.htm
- group: docs
  title: ''
  type: Documentation
  url: https://documentation.solarwinds.com/en/success_center/loggly/content/admin/api-overview.htm
- group: docs
  title: ''
  type: APIReference
  url: https://documentation.solarwinds.com/en/success_center/loggly/content/admin/api-retrieving-data.htm
- group: start
  title: ''
  type: GettingStarted
  url: https://documentation.solarwinds.com/en/success_center/loggly/content/admin/get-started.htm
- group: operate
  title: ''
  type: Support
  url: https://support.solarwinds.com/loggly
- group: company
  title: ''
  type: Blog
  url: https://www.loggly.com/blog/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/loggly
- group: commercial
  title: ''
  type: Pricing
  url: https://www.loggly.com/plans-and-pricing/
- group: start
  title: ''
  type: SignUp
  url: https://www.loggly.com/signup/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.solarwinds.com/legal/terms-of-use
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.solarwinds.com/legal/privacy
- group: operate
  title: ''
  type: StatusPage
  url: https://status.loggly.com/
- group: auth
  title: ''
  type: TrustCenter
  url: https://www.solarwinds.com/trust-center
- group: build
  href: https://artifacts.apis.io/loggly/packages/loggly-packages.yml
  title: ''
  type: Packages
  url: packages/loggly-packages.yml
- group: build
  href: https://artifacts.apis.io/loggly/packages/loggly-packages.yml
  title: ''
  type: SDKs
  url: packages/loggly-packages.yml
- group: auth
  href: https://artifacts.apis.io/loggly/authentication/loggly-authentication.yml
  title: ''
  type: Authentication
  url: authentication/loggly-authentication.yml
- group: design
  href: https://artifacts.apis.io/loggly/conventions/loggly-conventions.yml
  title: ''
  type: Conventions
  url: conventions/loggly-conventions.yml
- group: design
  href: https://artifacts.apis.io/loggly/errors/loggly-error-codes.yml
  title: ''
  type: ErrorCatalog
  url: errors/loggly-error-codes.yml
- group: design
  href: https://artifacts.apis.io/loggly/lifecycle/loggly-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/loggly-lifecycle.yml
- group: operate
  title: ''
  type: Deprecation
  url: https://www.solarwinds.com/eol
- group: operate
  href: https://artifacts.apis.io/loggly/changelog/loggly-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/loggly-changelog.yml
- group: design
  href: https://artifacts.apis.io/loggly/conformance/loggly-conformance.yml
  title: ''
  type: Conformance
  url: conformance/loggly-conformance.yml
- group: auth
  title: ''
  type: Compliance
  url: https://www.solarwinds.com/trust-center
- group: auth
  href: https://artifacts.apis.io/loggly/security/loggly-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/loggly-vulnerability-disclosure.yml
- group: auth
  title: ''
  type: Security
  url: https://www.solarwinds.com/information-security
- group: agent
  href: https://artifacts.apis.io/loggly/mcp/loggly-mcp.yml
  title: ''
  type: X-MCPServerCandidate
  url: mcp/loggly-mcp.yml
- group: agent
  href: https://artifacts.apis.io/loggly/llms/loggly-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/loggly-llms.txt
- group: other
  href: https://artifacts.apis.io/loggly/compliance/loggly-compliance.yml
  title: ''
  type: Attestations
  url: compliance/loggly-compliance.yml
created: '2026-07-17'
description: Loggly is a cloud-based log management and analytics service (part of SolarWinds) that aggregates, searches, and visualizes application, server, and infrastructure logs in real time. Developers ship logs over syslog or the HTTP/S event endpoint and query them through a REST API supporting full-text search, field faceting, statistics, and dashboards. Loggly offers token-based (bearer) API authentication, an event-retrieval API (search, events, iterate, fields, stats) and a customer-token ingestion API, with SOC 2 Type II, PCI, and HIPAA-aligned security. Originally surfaced as a trinity-ventures portfolio lead, this profile has been enriched with real, searched API artifacts.
image: https://avatars.githubusercontent.com/u/6423?v=4
layout: provider
modified: '2026-07-20'
name: Loggly
nav: Providers
network: true
overview: 'Loggly is listed with 2 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Developer Tools, Logging, Log Management, and Observability.


  Loggly''s developer surface includes documentation, API reference, getting-started guide, support, engineering blog, pricing, signup flow, and 23 more developer resources.'
random_paper: 14
score:
  band: thin
  composite: 35.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.68
      facet: regulatory
      mean: 15.1
      score: 33.0
      weight: 0.15
    base: 32.4
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 35.09
  coverage:
    artifact_dirs: 16
    catalog_earned: 37.0
    catalog_earned_first_party: 0.0
    catalog_gap: 78.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 44.7
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 41.9
    discoverability: 73.2
    operational_transparency: 42.9
  previous_composite: 35.1
  provenance:
    conformance: first-party
    mcp: derived
  regulatory:
    applies: true
    jurisdictions:
    - jurisdiction: US
      standard: hipaa
    jurisdictions_satisfied: 1
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 33.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/loggly/loggly-2026-07-25T225459.png
security:
- kind: authentication
  name: Loggly Authentication
  slug: loggly-authentication
  summary_line: http/apiKey · 3 schemes
- kind: domain-security
  name: Loggly Domain Security
  slug: loggly-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
- kind: vulnerability-disclosure
  name: Loggly Vulnerability Disclosure
  slug: loggly-vulnerability-disclosure
  summary_line: Hackerone · contact published
- kind: trust-center
  name: Loggly Trust Center
  slug: loggly-trust-center
  summary_line: SOC 2 Type II, ISO 27001, PCI DSS, HIPAA, GDPR
slug: loggly
tags:
- Company
- Developer Tools
- Logging
- Log Management
- Observability
- Monitoring
- DevOps
- Analytics
- Software-as-a-Service
website: https://www.solarwinds.com/
---
