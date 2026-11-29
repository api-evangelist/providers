---
access_model:
  confidence: medium
  gated: none
  gated_source:
  - onboarding
  label: Enterprise · Self-serve signup
  onboarding: self-serve
  pricing: enterprise
  public: false
  source:
  - authentication
  - scopes
  - rate-limits
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-ready
  band_gated_from: agent-native
  dimensions:
    agent_card: false
    agent_skills: derived
    agentic_access: false
    agentic_commerce: false
    auth_clarity: served
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: verified
    event_surface_described: verified
    idempotency: false
    markdown_negotiation: na
    mcp_server: verified
    mcp_tool_quality: na
    onboarding_descriptor: false
    openapi_examples: partial
    operation_distinctiveness: mostly
    pagination_ratio: partial
    protected_resource_metadata: verified
    rate_limit_signal: documented
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 54.8
  scored_at: '2026-11-28'
api_count: 2
apis:
- description: Remote, OAuth-protected Model Context Protocol server that lets Claude, ChatGPT, Microsoft Copilot and other agents query 7SIGNAL Wi-Fi telemetry and Eyeris AI analysis in natural language. The endpoi
  name: 7SIGNAL MCP Server
  slug: 7signal-mcp-server
- baseURL: https://api-v2.7signal.com
  baseurl_source: declared
  description: The Access API from 7SIGNAL — 1 operation(s) for access.
  name: 7SIGNAL Access API
  slug: 7signalsolutions-access-api
- baseURL: https://api-v2.7signal.com
  baseurl_source: declared
  description: The Adapter Driver Report API from 7SIGNAL — 4 operation(s) for adapter driver report.
  name: 7SIGNAL Adapter Driver Report API
  slug: 7signalsolutions-adapter-driver-report-api
- baseURL: https://api-v2.7signal.com
  baseurl_source: declared
  description: The Alert Rules API from 7SIGNAL — 4 operation(s) for alert rules.
  name: 7SIGNAL Alert Rules API
  slug: 7signalsolutions-alert-rules-api
- baseURL: https://api-v2.7signal.com
  baseurl_source: declared
  description: The API Keys API from 7SIGNAL — 2 operation(s) for api keys.
  name: 7SIGNAL API Keys API
  slug: 7signalsolutions-api-keys-api
- baseURL: https://api-v2.7signal.com
  baseurl_source: declared
  description: The Audit API from 7SIGNAL — 1 operation(s) for audit.
  name: 7SIGNAL Audit API
  slug: 7signalsolutions-audit-api
- baseURL: https://api-v2.7signal.com
  baseurl_source: declared
  description: The Authentication API from 7SIGNAL — 1 operation(s) for authentication.
  name: 7SIGNAL Authentication API
  slug: 7signalsolutions-authentication-api
- baseURL: https://api-v2.7signal.com
  baseurl_source: declared
  description: The Clients API from 7SIGNAL — 1 operation(s) for clients.
  name: 7SIGNAL Clients API
  slug: 7signalsolutions-clients-api
- baseURL: https://api-v2.7signal.com
  baseurl_source: declared
  description: The DefaultConfigurations API from 7SIGNAL — 2 operation(s) for defaultconfigurations.
  name: 7SIGNAL Default Configurations API
  slug: 7signalsolutions-defaultconfigurations-api
- baseURL: https://api-v2.7signal.com
  baseurl_source: declared
  description: The Eyeris API from 7SIGNAL — 3 operation(s) for eyeris.
  name: 7SIGNAL Eyeris API
  slug: 7signalsolutions-eyeris-api
- baseURL: https://api-v2.7signal.com
  baseurl_source: declared
  description: The Eyes API from 7SIGNAL — 11 operation(s) for eyes.
  name: 7SIGNAL Eyes API
  slug: 7signalsolutions-eyes-api
- baseURL: https://api-v2.7signal.com
  baseurl_source: declared
  description: The Groups API from 7SIGNAL — 2 operation(s) for groups.
  name: 7SIGNAL Groups API
  slug: 7signalsolutions-groups-api
- baseURL: https://api-v2.7signal.com
  baseurl_source: declared
  description: The Impact API from 7SIGNAL — 5 operation(s) for impact.
  name: 7SIGNAL Impact API
  slug: 7signalsolutions-impact-api
- baseURL: https://api-v2.7signal.com
  baseurl_source: declared
  description: The Incidents (Alerting) API from 7SIGNAL — 5 operation(s) for incidents (alerting).
  name: 7SIGNAL Incidents (Alerting) API
  slug: 7signalsolutions-incidents-alerting-api
- baseURL: https://api-v2.7signal.com
  baseurl_source: declared
  description: The Incidents API from 7SIGNAL — 2 operation(s) for incidents.
  name: 7SIGNAL Incidents API
  slug: 7signalsolutions-incidents-api
- baseURL: https://api-v2.7signal.com
  baseurl_source: declared
  description: The Integration Configs API from 7SIGNAL — 4 operation(s) for integration configs.
  name: 7SIGNAL Integration Configs API
  slug: 7signalsolutions-integration-configs-api
- baseURL: https://api-v2.7signal.com
  baseurl_source: declared
  description: The KPIs API from 7SIGNAL — 11 operation(s) for kpis.
  name: 7SIGNAL KP Is API
  slug: 7signalsolutions-kpis-api
- baseURL: https://api-v2.7signal.com
  baseurl_source: declared
  description: The Locations API from 7SIGNAL — 4 operation(s) for locations.
  name: 7SIGNAL Locations API
  slug: 7signalsolutions-locations-api
- baseURL: https://api-v2.7signal.com
  baseurl_source: declared
  description: The Network Keys API from 7SIGNAL — 3 operation(s) for network keys.
  name: 7SIGNAL Network Keys API
  slug: 7signalsolutions-network-keys-api
- baseURL: https://api-v2.7signal.com
  baseurl_source: declared
  description: The Networks API from 7SIGNAL — 4 operation(s) for networks.
  name: 7SIGNAL Networks API
  slug: 7signalsolutions-networks-api
- baseURL: https://api-v2.7signal.com
  baseurl_source: declared
  description: The OnDemandTests API from 7SIGNAL — 31 operation(s) for ondemandtests.
  name: 7SIGNAL On Demand Tests API
  slug: 7signalsolutions-ondemandtests-api
- baseURL: https://api-v2.7signal.com
  baseurl_source: declared
  description: The Organizations API from 7SIGNAL — 3 operation(s) for organizations.
  name: 7SIGNAL Organizations API
  slug: 7signalsolutions-organizations-api
- baseURL: https://api-v2.7signal.com
  baseurl_source: declared
  description: The Permissions API from 7SIGNAL — 2 operation(s) for permissions.
  name: 7SIGNAL Permissions API
  slug: 7signalsolutions-permissions-api
- baseURL: https://api-v2.7signal.com
  baseurl_source: declared
  description: The Roles API from 7SIGNAL — 2 operation(s) for roles.
  name: 7SIGNAL Roles API
  slug: 7signalsolutions-roles-api
- baseURL: https://api-v2.7signal.com
  baseurl_source: declared
  description: The Scans API from 7SIGNAL — 2 operation(s) for scans.
  name: 7SIGNAL Scans API
  slug: 7signalsolutions-scans-api
- baseURL: https://api-v2.7signal.com
  baseurl_source: declared
  description: The Summaries API from 7SIGNAL — 1 operation(s) for summaries.
  name: 7SIGNAL Summaries API
  slug: 7signalsolutions-summaries-api
- baseURL: https://api-v2.7signal.com
  baseurl_source: declared
  description: The Targets API from 7SIGNAL — 2 operation(s) for targets.
  name: 7SIGNAL Targets API
  slug: 7signalsolutions-targets-api
- baseURL: https://api-v2.7signal.com
  baseurl_source: declared
  description: The Topologies API from 7SIGNAL — 8 operation(s) for topologies.
  name: 7SIGNAL Topologies API
  slug: 7signalsolutions-topologies-api
- baseURL: https://api-v2.7signal.com
  baseurl_source: declared
  description: The Users API from 7SIGNAL — 9 operation(s) for users.
  name: 7SIGNAL Users API
  slug: 7signalsolutions-users-api
- baseURL: https://mcp-v2.7signal.com/mcp
  baseurl_source: declared
  description: The Access Points API from 7SIGNAL — 4 operation(s) for access points.
  name: 7SIGNAL Access Points API
  slug: 7signalsolutions-access-points-api
- baseURL: https://mcp-v2.7signal.com/mcp
  baseurl_source: declared
  description: The Change Events API from 7SIGNAL — 1 operation(s) for change events.
  name: 7SIGNAL Change Events API
  slug: 7signalsolutions-change-events-api
- baseURL: https://mcp-v2.7signal.com/mcp
  baseurl_source: declared
  description: The Service Areas API from 7SIGNAL — 6 operation(s) for service areas.
  name: 7SIGNAL Service Areas API
  slug: 7signalsolutions-service-areas-api
- baseURL: https://mcp-v2.7signal.com/mcp
  baseurl_source: declared
  description: The Time Series API from 7SIGNAL — 13 operation(s) for time series.
  name: 7SIGNAL Time Series API
  slug: 7signalsolutions-time-series-api
artifact_total: 47
asyncapis:
- description: ''
  name: 7Signalsolutions Webhooks
  slug: 7signalsolutions-webhooks
common:
- group: company
  title: ''
  type: BlogRSS
  url: https://7signal.com/feed.xml
- group: other
  href: https://artifacts.apis.io/7signalsolutions/capabilities/7signalsolutions-capability-edges.yml
  title: ''
  type: CapabilityMap
  url: capabilities/7signalsolutions-capability-edges.yml
- group: other
  href: https://artifacts.apis.io/7signalsolutions/overlays/7signalsolutions-gateway-v2-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/7signalsolutions-gateway-v2-overlay.yaml
- group: auth
  href: https://artifacts.apis.io/7signalsolutions/security/7signalsolutions-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/7signalsolutions-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://7signal.com/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://api-v2.7signal.com/swagger-ui/index.html
- group: docs
  title: ''
  type: Documentation
  url: https://github.com/7Signal/API-Examples/blob/develop/docs/README.md
- group: docs
  title: ''
  type: APIReference
  url: https://api-v2.7signal.com/swagger-ui/index.html
- group: start
  title: ''
  type: GettingStarted
  url: https://github.com/7Signal/API-Examples/blob/develop/docs/01-authentication.md
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/7Signal
- group: operate
  title: ''
  type: Support
  url: https://7signal.com/contact/
- group: company
  title: ''
  type: Blog
  url: https://7signal.com/blog/
- group: commercial
  title: ''
  type: Pricing
  url: https://7signal.com/mobile-eye/pricing/
- group: start
  title: ''
  type: SignUp
  url: https://7signal.com/schedule-a-demo/
- group: start
  title: ''
  type: Login
  url: https://start.7signal.com/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://7signal.com/terms-of-service/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://7signal.com/privacy-policy/
- group: operate
  title: ''
  type: StatusPage
  url: https://7signal.com/status/
- group: operate
  href: https://artifacts.apis.io/7signalsolutions/lifecycle/7signalsolutions-lifecycle.yml
  title: ''
  type: Deprecation
  url: lifecycle/7signalsolutions-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/7signalsolutions/lifecycle/7signalsolutions-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/7signalsolutions-lifecycle.yml
- group: operate
  href: https://artifacts.apis.io/7signalsolutions/changelog/7signalsolutions-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/7signalsolutions-changelog.yml
- group: commercial
  href: https://artifacts.apis.io/7signalsolutions/plans/7signalsolutions-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/7signalsolutions-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/7signalsolutions/rate-limits/7signalsolutions-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/7signalsolutions-rate-limits.yml
- group: build
  href: https://artifacts.apis.io/7signalsolutions/packages/7signalsolutions-packages.yml
  title: ''
  type: Packages
  url: packages/7signalsolutions-packages.yml
- group: design
  href: https://artifacts.apis.io/7signalsolutions/conformance/7signalsolutions-conformance.yml
  title: ''
  type: Conformance
  url: conformance/7signalsolutions-conformance.yml
- group: auth
  href: https://artifacts.apis.io/7signalsolutions/conformance/7signalsolutions-conformance.yml
  title: ''
  type: Compliance
  url: conformance/7signalsolutions-conformance.yml
- group: agent
  href: https://artifacts.apis.io/7signalsolutions/well-known/7signalsolutions-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/7signalsolutions-well-known.yml
- group: agent
  href: https://artifacts.apis.io/7signalsolutions/llms/7signalsolutions-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/7signalsolutions-llms.txt
- group: agent
  href: https://artifacts.apis.io/7signalsolutions/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: commercial
  href: https://artifacts.apis.io/7signalsolutions/terms/7signalsolutions-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/7signalsolutions-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/7signalsolutions/privacy/7signalsolutions-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/7signalsolutions-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/7signalsolutions/eligibility/7signalsolutions-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/7signalsolutions-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/7signalsolutions/data-license/7signalsolutions-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/7signalsolutions-data-license.yml
created: '2026-09-05'
description: 7SIGNAL is an enterprise wireless and wired network experience monitoring platform, headquartered in Independence, Ohio, that measures Wi-Fi and network performance from the client's point of view using vendor-agnostic Sapphire Eye hardware sensors and Mobile Eye software agents installed on endpoints. The 7SIGNAL Platform exposes a public REST API gateway at api-v2.7signal.com covering agents and sensors, locations, service areas, networks and access points, time-series KPIs, on-demand tests (ping, traceroute, iPerf3, speedtest, MOS, packet capture), RF scans, impact and experience scores, alert rules and incidents with email/webhook/ServiceNow delivery, and Eyeris AI analysis over Server-Sent Events. It also publishes a remote, OAuth-protected MCP server so Claude, ChatGPT and Copilot agents can query live Wi-Fi telemetry in natural language.
finops:
- has_sources: true
  method: derived
  name: 7SIGNAL Finops
  primary_unit: ''
  service_category: ''
  slug: 7signalsolutions-finops
  template: true
image: https://7signal.com/images/brand-assets/7signal-share.png
layout: provider
mcp_servers:
- description: Remote MCP server at mcp-v2.7signal.com requiring OAuth.
  name: 7SIGNAL MCP Server
  slug: 7signal-mcp-server
modified: '2026-10-06'
name: 7SIGNAL
nav: Providers
network: true
overview: '7SIGNAL publishes 2 API contracts, indexed on the [APIs.io](https://apis.io/) network as 33 APIs, including Access API, Adapter Driver Report API, Alert Rules API, and 30 more. Tagged areas include Wireless Network Monitoring, Wi-Fi Experience Monitoring, Digital Experience Monitoring, Network Performance Monitoring, and Network Observability.


  The 7SIGNAL catalog on APIs.io includes 1 event-driven AsyncAPI specification and 1 Spectral governance ruleset.


  7SIGNAL''s developer surface includes documentation, API reference, getting-started guide, support, engineering blog, pricing, signup flow, and 26 more developer resources.'
plans:
- name: 7SIGNAL Plans Pricing
  plan_count: 0
  slug: 7signalsolutions-plans-pricing
random_paper: 11
rate_limits:
- limit_count: 0
  name: 7SIGNAL Rate Limits
  slug: 7signalsolutions-rate-limits
rules:
- authorship: generated
  effective_rule_count: 106
  extends:
  - spectral:oas
  name: 7SIGNAL API Rules
  rule_count: 65
  severity_counts:
    error: 46
    hint: 0
    info: 3
    warn: 16
  slug: 7signalsolutions-rules
scopes:
- name: 7SIGNAL Scopes
  scope_count: 10
  slug: 7signalsolutions-scopes
  summary_line: 10 scopes · clientCredentials/authorization_code
score:
  band: strong
  composite: 57.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.73
      facet: regulatory
      mean: 15.1
      score: 33.3
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 54.94
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 56.97
  coverage:
    artifact_dirs: 37
    catalog_earned: 41.5
    catalog_earned_first_party: 0.0
    catalog_gap: 73.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 55.3
    contract_governance: 31.8
    contract_quality: 58.4
    developer_ergonomics: 58.9
    discoverability: 75.0
    operational_transparency: 47.6
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-states
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - north-america
  previous_composite: 57.0
  provenance:
    conformance: first-party
    contracts:
      callable: 0.0
      derived: 0
      marker_coverage: 0.0
      total: 32
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 33.3
  schema_version: 0.30.0
  scored_at: '2026-11-28'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/7signalsolutions/7signalsolutions-2026-10-11T092305.png
security:
- kind: authentication
  name: 7SIGNAL Authentication
  slug: 7signalsolutions-authentication
  summary_line: oauth2 · 2 schemes
- kind: domain-security
  name: 7SIGNAL Domain Security
  slug: 7signalsolutions-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 5
skills:
- name: 7signal-authenticate
  slug: 7signalsolutions-authenticate
- name: 7signal-manage-alert-rules
  slug: 7signalsolutions-manage-alert-rules
- name: 7signal-query-wifi-experience
  slug: 7signalsolutions-query-wifi-experience
- name: 7signal-run-on-demand-test
  slug: 7signalsolutions-run-on-demand-test
- name: 7signal-triage-agent-experience
  slug: 7signalsolutions-triage-agent-experience
slug: 7signalsolutions
tags:
- Wireless Network Monitoring
- Wi-Fi Experience Monitoring
- Digital Experience Monitoring
- Network Performance Monitoring
- Network Observability
- AIOps
- IT Operations
- Endpoint Monitoring
- Time Series
- MCP
- Agent-Native
- Company
website: https://7signal.com/
---
