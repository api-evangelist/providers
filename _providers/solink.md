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
  band: agent-ready
  band_gated_from: agent-native
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: derived
    event_surface_described: false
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
    pagination_ratio: paginated
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 46.7
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 1
  human_in_the_loop: 0
  name: Solink Agentic Access
  operation_count: 8
  slug: solink-agentic-access
  summary_line: 8 operations · 1 acting
api_count: 1
apis:
- description: Solink’s REST API enables developers to integrate with Solink for events, reports, sites, devices, and cameras.
  name: Solink REST API
  slug: solink-rest-api
- baseURL: https://api-prod-us-west-2.solinkcloud.com/v2
  baseurl_source: declared
  description: The Cameras API from Solink, for cameras.
  name: Solink Cameras API
  slug: solink-cameras-api
- baseURL: https://api-prod-us-west-2.solinkcloud.com/v2
  baseurl_source: declared
  description: The Devices API from Solink, for devices.
  name: Solink Devices API
  slug: solink-devices-api
- baseURL: https://api-prod-us-west-2.solinkcloud.com/v2
  baseurl_source: declared
  description: The Events API from Solink, for events.
  name: Solink Events API
  slug: solink-events-api
- baseURL: https://api-prod-us-west-2.solinkcloud.com/v2
  baseurl_source: declared
  description: The Oauth API from Solink, for oauth.
  name: Solink OAuth API
  slug: solink-oauth-api
- baseURL: https://api-prod-us-west-2.solinkcloud.com/v2
  baseurl_source: declared
  description: The Reports API from Solink, for reports.
  name: Solink Reports API
  slug: solink-reports-api
- baseURL: https://api-prod-us-west-2.solinkcloud.com/v2
  baseurl_source: declared
  description: The Sites API from Solink, for sites.
  name: Solink Sites API
  slug: solink-sites-api
- baseURL: https://api-prod-us-west-2.solinkcloud.com/v2
  baseurl_source: declared
  description: The Video API from Solink, for video.
  name: Solink Video API
  slug: solink-video-api
artifact_total: 13
common:
- group: agent
  href: https://artifacts.apis.io/solink/agentic-access/solink-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/solink-agentic-access.yml
- group: operate
  href: https://artifacts.apis.io/solink/rate-limits/solink-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/solink-rate-limits.yml
- group: design
  href: https://artifacts.apis.io/solink/rules/solink-rules.yml
  title: ''
  type: Spectral
  url: rules/solink-rules.yml
- group: operate
  href: https://artifacts.apis.io/solink/changelog/solink-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/solink-changelog.yml
- group: design
  href: https://artifacts.apis.io/solink/conventions/solink-conventions.yml
  title: ''
  type: Conventions
  url: conventions/solink-conventions.yml
- group: auth
  href: https://artifacts.apis.io/solink/authentication/solink-authentication.yml
  title: ''
  type: Authentication
  url: authentication/solink-authentication.yml
- group: design
  href: https://artifacts.apis.io/solink/errors/solink-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/solink-problem-types.yml
- group: design
  href: https://artifacts.apis.io/solink/conformance/solink-conformance.yml
  title: ''
  type: Conformance
  url: conformance/solink-conformance.yml
- group: agent
  href: https://artifacts.apis.io/solink/llms/solink-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/solink-llms.txt
- group: agent
  href: https://artifacts.apis.io/solink/well-known/solink-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/solink-well-known.yml
- group: other
  href: https://artifacts.apis.io/solink/hosts/solink-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/solink-hosts.yml
- group: other
  href: https://artifacts.apis.io/solink/vendors/solink-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/solink-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://solink.com/legal/terms-of-service/
- group: operate
  title: ''
  type: Support
  url: https://help.solink.com/
- group: auth
  title: ''
  type: Security
  url: https://solink.com/security/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://solink.com/legal/privacy-policy/
- group: commercial
  title: ''
  type: Pricing
  url: https://solink.com/pricing-review/
- group: company
  title: ''
  type: Newsroom
  url: https://solink.com/resources/news/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://help.solink.com/developers
- group: operate
  title: ''
  type: ChangeLog
  url: https://help.solink.com/docs/release-notes/web
- group: docs
  title: ''
  type: APIReference
  url: https://apidocs.solink.com/reference
- group: start
  title: ''
  type: GettingStarted
  url: https://apidocs.solink.com/reference/data-integrations-webhook-setup
- group: auth
  href: https://artifacts.apis.io/solink/security/solink-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/solink-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://solink.com
- group: docs
  title: ''
  type: Documentation
  url: https://solink.com/vision-intelligence-platform/
coverage:
  checked: '2026-12-22'
  detail: Documentation is available but no OpenAPI or other machine‑readable contract was found.
  evidence:
  - status: 200
    url: https://help.solink.com/developers
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-12-22'
description: Solink provides an AI‑powered video surveillance and analytics platform that helps physical‑operation teams across retail, hospitality, and other industries to detect incidents, improve safety, and gain actionable insights. Leveraging computer vision, edge processing, and cloud analytics, Solink enables real‑time monitoring, automated alerts, and detailed reporting to reduce loss, enhance security, and optimize operational efficiency.
image: https://solink.com/wp-content/uploads/2026/04/default_thumbnail_400x300.webp
layout: provider
modified: '2026-12-22'
name: Solink
nav: Providers
network: true
overview: 'Solink publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 8 APIs, including Cameras API, Devices API, Events API, and 5 more. Tagged areas include Company, Video Surveillance, Artificial Intelligence, Analytics, and Security.


  The Solink catalog on APIs.io includes 1 Spectral governance ruleset.


  Solink''s developer surface includes changelog, authentication, support, pricing, API reference, getting-started guide, documentation, and 18 more developer resources.'
random_paper: 16
rate_limits:
- limit_count: 6
  name: Solink Rate Limits
  slug: solink-rate-limits
rules:
- authorship: generated
  effective_rule_count: 75
  extends:
  - spectral:oas
  name: Solink API Rules
  rule_count: 34
  severity_counts:
    error: 29
    hint: 0
    info: 2
    warn: 3
  slug: solink-rules
score:
  band: developing
  composite: 46.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.28
      facet: regulatory
      mean: 15.1
      score: 23.6
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 45.98
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 46.55
  coverage:
    artifact_dirs: 18
    catalog_earned: 48.5
    catalog_earned_first_party: 12.0
    catalog_gap: 66.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 25.5
    contract_governance: 18.2
    contract_quality: 58.3
    developer_ergonomics: 53.5
    discoverability: 66.1
    operational_transparency: 52.4
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 100.0
      total: 7
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 23.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: true
    score: 0.0
security:
- kind: authentication
  name: Solink Authentication
  slug: solink-authentication
  summary_line: 2 schemes
- kind: domain-security
  name: Solink Domain Security
  slug: solink-domain-security
  summary_line: TLSv1.3 · DMARC
slug: solink
tags:
- Company
- Video Surveillance
- Artificial Intelligence
- Analytics
- Security
website: https://solink.com
---
