---
access_model:
  confidence: high
  label: Paid product; API access on request
  onboarding: unknown
  pricing: paid
  public: false
  source:
  - authentication
  - plans
  trial: true
  try_now: false
agent_readiness:
  band: agent-ready
  band_gated_from: agent-native
  dimensions:
    agent_card: false
    agent_skills: derived
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: served
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: verified
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_server: false
    mcp_tool_quality: na
    onboarding_descriptor: false
    openapi_examples: partial
    operation_distinctiveness: distinct
    pagination_ratio: paginated
    protected_resource_metadata: verified
    rate_limit_signal: documented
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: served
    well_known_catalog: false
  schema_version: '0.2'
  score: 43.9
  scored_at: '2026-11-28'
agentic_access:
- acting_count: 38
  human_in_the_loop: 7
  name: Rockbot Agentic Access
  operation_count: 55
  slug: rockbot-agentic-access
  summary_line: 55 operations · 38 acting · 7 human-in-the-loop
api_count: 1
apis:
- baseURL: https://api.rockbot.com/v5
  baseurl_source: declared
  description: Audio-messaging campaigns and assets by group or zone.
  name: Rockbot Audio Messaging API
  slug: rockbot-audio-messaging-api
- baseURL: https://api.rockbot.com/v5
  baseurl_source: declared
  description: OAuth 2.0 client-credentials token exchange.
  name: Rockbot Auth API
  slug: rockbot-auth-api
- baseURL: https://api.rockbot.com/v5
  baseurl_source: declared
  description: Playback history and asynchronous history exports.
  name: Rockbot Data API
  slug: rockbot-data-api
- baseURL: https://api.rockbot.com/v5
  baseurl_source: declared
  description: Device status, screenshots, and remote reboot.
  name: Rockbot Devices API
  slug: rockbot-devices-api
- baseURL: https://api.rockbot.com/v5
  baseurl_source: declared
  description: Playback control and playlist overrides per zone.
  name: Rockbot Music API
  slug: rockbot-music-api
- baseURL: https://api.rockbot.com/v5
  baseurl_source: declared
  description: Digital-signage campaigns and assets by group or zone.
  name: Rockbot Signage API
  slug: rockbot-signage-api
artifact_total: 26
collections:
- collection_type: open
  name: Rockbot Audio Messaging API
  slug: open-rockbot-audio-messaging-api
- collection_type: open
  name: Rockbot Audio Messaging Auth API
  slug: open-rockbot-auth-api
- collection_type: open
  name: Rockbot Audio Messaging Data API
  slug: open-rockbot-data-api
- collection_type: open
  name: Rockbot Audio Messaging Devices API
  slug: open-rockbot-devices-api
- collection_type: open
  name: Rockbot Audio Messaging Music API
  slug: open-rockbot-music-api
- collection_type: open
  name: Rockbot Audio Messaging Signage API
  slug: open-rockbot-signage-api
common:
- group: other
  href: https://artifacts.apis.io/rockbot/capabilities/rockbot-capability-edges.yml
  title: ''
  type: CapabilityMap
  url: capabilities/rockbot-capability-edges.yml
- group: company
  title: ''
  type: BlogRSS
  url: https://blog.rockbot.com/rss.xml
- group: agent
  href: https://artifacts.apis.io/rockbot/agentic-access/rockbot-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/rockbot-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/rockbot/security/rockbot-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/rockbot-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/rockbot/scopes/rockbot-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/rockbot-scopes.yml
- group: auth
  href: https://artifacts.apis.io/rockbot/authentication/rockbot-authentication.yml
  title: ''
  type: Authentication
  url: authentication/rockbot-authentication.yml
- group: company
  title: ''
  type: Website
  url: https://rockbot.com
- group: start
  title: ''
  type: DeveloperPortal
  url: https://developer.rockbot.com
- group: docs
  title: ''
  type: Documentation
  url: https://developer.rockbot.com/api.html
- group: docs
  title: ''
  type: APIReference
  url: https://developer.rockbot.com/api.html
- group: start
  title: ''
  type: GettingStarted
  url: https://developer.rockbot.com/start.html
- group: operate
  title: ''
  type: Support
  url: https://support.rockbot.com/hc/en-us
- group: company
  title: ''
  type: Blog
  url: https://blog.rockbot.com
- group: commercial
  title: ''
  type: Pricing
  url: https://rockbot.com/pricing
- group: start
  title: ''
  type: SignUp
  url: https://buy.rockbot.com/trial
- group: start
  title: ''
  type: Login
  url: https://rockbot.com/login
- group: commercial
  title: ''
  type: TermsOfService
  url: https://rockbot.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://rockbot.com/privacy
- group: operate
  title: ''
  type: StatusPage
  url: https://status.rockbot.com
- group: design
  href: https://artifacts.apis.io/rockbot/lifecycle/rockbot-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/rockbot-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/rockbot/conventions/rockbot-conventions.yml
  title: ''
  type: Conventions
  url: conventions/rockbot-conventions.yml
- group: design
  href: https://artifacts.apis.io/rockbot/errors/rockbot-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/rockbot-problem-types.yml
- group: design
  href: https://artifacts.apis.io/rockbot/data-model/rockbot-data-model.yml
  title: ''
  type: DataModel
  url: data-model/rockbot-data-model.yml
- group: design
  href: https://artifacts.apis.io/rockbot/conformance/rockbot-conformance.yml
  title: ''
  type: Conformance
  url: conformance/rockbot-conformance.yml
- group: other
  href: https://artifacts.apis.io/rockbot/overlays/rockbot-openapi-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/rockbot-openapi-overlay.yaml
- group: agent
  href: https://artifacts.apis.io/rockbot/mcp/rockbot-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/rockbot-mcp.yml
- group: build
  href: https://artifacts.apis.io/rockbot/mcp/rockbot-tool-crosswalk.yml
  title: ''
  type: ToolCrosswalk
  url: mcp/rockbot-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/rockbot/llms/rockbot-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/rockbot-llms.txt
- group: agent
  href: https://artifacts.apis.io/rockbot/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: agent
  href: https://artifacts.apis.io/rockbot/well-known/rockbot-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/rockbot-well-known.yml
- group: build
  href: https://artifacts.apis.io/rockbot/packages/rockbot-packages.yml
  title: ''
  type: Packages
  url: packages/rockbot-packages.yml
- group: commercial
  href: https://artifacts.apis.io/rockbot/plans/rockbot-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/rockbot-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/rockbot/rate-limits/rockbot-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/rockbot-rate-limits.yml
- group: auth
  href: https://artifacts.apis.io/rockbot/security/rockbot-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/rockbot-trust-center.yml
- group: auth
  title: ''
  type: Compliance
  url: https://trust.rockbot.com
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/rockbot-inc
- group: commercial
  href: https://artifacts.apis.io/rockbot/terms/rockbot-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/rockbot-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/rockbot/privacy/rockbot-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/rockbot-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/rockbot/eligibility/rockbot-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/rockbot-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/rockbot/ai-preferences/rockbot-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/rockbot-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/rockbot/data-license/rockbot-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/rockbot-data-license.yml
created: '2026-07-17'
description: 'Rockbot is a unified in-location media platform for businesses, giving multi-location operators one system to control background music, audio messaging, digital signage, Rockbot TV, music videos, and retail-media advertising across their venues. Its v5 REST API lets customers programmatically manage that estate: control music playback and playlist overrides per zone, run audio-messaging and signage campaigns by group or zone, upload and attach assets, check device status / screenshots and reboot players remotely, and pull or export music, messaging, and signage playback history. Authentication is OAuth 2.0 client-credentials issuing 24-hour bearer tokens, with a documented default rate limit of one request per second. Rockbot is a GV (Google Ventures) portfolio company in the consumer sector.'
finops:
- has_sources: true
  method: derived
  name: Rockbot Finops
  primary_unit: zone
  service_category: ''
  slug: rockbot-finops
  template: false
image: https://cdn.sanity.io/images/6h2uzio7/production/f258140dd891894dc1e27722af21f29a7c8c33e5-1581x1581.png
layout: provider
mcp_servers:
- description: Remote MCP server at api.rockbot.com over HTTP; 19 tools listed.
  name: Rockbot MCP
  slug: rockbot-mcp
modified: '2026-10-06'
name: Rockbot
nav: Providers
network: true
overview: 'Rockbot publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 6 APIs, including Audio Messaging API, Auth API, Data API, and 3 more. Tagged areas include Company, Consumer, Music, Digital Signage, and Audio Messaging.


  The Rockbot catalog on APIs.io includes 1 Spectral governance ruleset.


  Rockbot''s developer surface includes authentication, documentation, API reference, getting-started guide, support, engineering blog, pricing, and 34 more developer resources.'
plans:
- name: Rockbot Plans Pricing
  plan_count: 8
  slug: rockbot-plans-pricing
- name: Rockbot Price Estimates
  plan_count: 0
  slug: rockbot-price-estimates
random_paper: 2
rate_limits:
- limit_count: 2
  name: Rockbot Rate Limits
  slug: rockbot-rate-limits
rules:
- authorship: generated
  effective_rule_count: 104
  extends:
  - spectral:oas
  name: Rockbot API Rules
  rule_count: 63
  severity_counts:
    error: 58
    hint: 0
    info: 2
    warn: 3
  slug: rockbot-rules
scopes:
- name: Rockbot Scopes
  scope_count: 0
  slug: rockbot-scopes
  summary_line: OAuth 2.0 · no documented scopes
score:
  band: strong
  composite: 59.2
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
    base: 57.16
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 59.19
  coverage:
    artifact_dirs: 38
    catalog_earned: 64.5
    catalog_earned_first_party: 20.0
    catalog_gap: 50.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 85.1
    contract_governance: 31.8
    contract_quality: 49.1
    developer_ergonomics: 58.9
    discoverability: 73.2
    operational_transparency: 38.1
  previous_composite: 59.2
  provenance:
    agentic_access: derived
    conformance: first-party
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 6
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
screenshot: https://apis.io/screenshots/rockbot/rockbot-2026-08-17T081620.png
security:
- kind: authentication
  name: Rockbot Authentication
  slug: rockbot-authentication
  summary_line: oauth2/openIdConnect · 2 schemes
- kind: domain-security
  name: Rockbot Domain Security
  slug: rockbot-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Rockbot Vulnerability Disclosure
  slug: rockbot-vulnerability-disclosure
  summary_line: Hackerone
- kind: trust-center
  name: Rockbot Trust Center
  slug: rockbot-trust-center
  summary_line: SOC 2
skill_count: 2
skills:
- name: Control zone music playback
  slug: rockbot-control-zone-music
- name: Run an audio-messaging campaign
  slug: rockbot-run-messaging-campaign
slug: rockbot
tags:
- Company
- Consumer
- Music
- Digital Signage
- Audio Messaging
- Retail Media
- In-Location Media
- Media
- Entertainment
website: https://rockbot.com
---
