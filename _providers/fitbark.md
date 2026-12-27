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
    delegated_identity: documented
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: derived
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
  score: 24.1
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 3
  human_in_the_loop: 0
  name: FitBark Agentic Access
  operation_count: 18
  slug: fitbark-agentic-access
  summary_line: 18 operations · 3 acting
api_count: 1
apis:
- baseURL: https://app.fitbark.com/api/v2
  baseurl_source: declared
  description: Historical activity series, totals and time breakdowns
  name: FitBark Activity API
  slug: fitbark-activity-api
- baseURL: https://app.fitbark.com/api/v2
  baseurl_source: declared
  description: Dog profile, relationships and pictures
  name: FitBark Dog API
  slug: fitbark-dog-api
- baseURL: https://app.fitbark.com/api/v2
  baseurl_source: declared
  description: Daily goal management
  name: FitBark Goals API
  slug: fitbark-goals-api
- baseURL: https://app.fitbark.com/api/v2
  baseurl_source: declared
  description: Authenticated user profile and relationships
  name: FitBark User API
  slug: fitbark-user-api
- baseURL: https://app.fitbark.com/api/v2
  baseurl_source: declared
  description: OAuth 2.0 authorization and token endpoints
  name: FitBark O Auth API
  slug: fitbark-oauth-api
artifact_total: 17
collections:
- collection_type: open
  name: FitBark Activity API
  slug: open-fitbark-activity-api
- collection_type: open
  name: FitBark Activity Dog API
  slug: open-fitbark-dog-api
- collection_type: open
  name: FitBark Activity Goals API
  slug: open-fitbark-goals-api
- collection_type: open
  name: FitBark Activity OAuth API
  slug: open-fitbark-oauth-api
- collection_type: open
  name: FitBark Activity User API
  slug: open-fitbark-user-api
common:
- group: company
  title: ''
  type: Blog
  url: https://www.fitbark.com/blog/
- group: agent
  href: https://artifacts.apis.io/fitbark/mcp/fitbark-mcp.yml
  title: ''
  type: X-MCPServerCandidate
  url: mcp/fitbark-mcp.yml
- group: other
  href: https://artifacts.apis.io/fitbark/overlays/fitbark-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/fitbark-overlay.yaml
- group: agent
  href: https://artifacts.apis.io/fitbark/agentic-access/fitbark-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/fitbark-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/fitbark/scopes/fitbark-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/fitbark-scopes.yml
- group: auth
  href: https://artifacts.apis.io/fitbark/authentication/fitbark-authentication.yml
  title: ''
  type: Authentication
  url: authentication/fitbark-authentication.yml
- group: auth
  href: https://artifacts.apis.io/fitbark/security/fitbark-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/fitbark-domain-security.yml
- group: build
  href: https://artifacts.apis.io/fitbark/packages/fitbark-packages.yml
  title: ''
  type: Packages
  url: packages/fitbark-packages.yml
- group: agent
  href: https://artifacts.apis.io/fitbark/well-known/fitbark-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/fitbark-well-known.yml
- group: agent
  href: https://artifacts.apis.io/fitbark/llms/fitbark-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/fitbark-llms.txt
- group: agent
  href: https://artifacts.apis.io/fitbark/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: start
  title: ''
  type: DeveloperPortal
  url: https://www.fitbark.com/dev/
- group: docs
  title: ''
  type: Documentation
  url: https://documenter.getpostman.com/view/238826/2s8ZDbW1Gf
- group: docs
  title: ''
  type: APIReference
  url: https://documenter.getpostman.com/view/238826/2s8ZDbW1Gf
- group: build
  title: ''
  type: Postman
  url: https://documenter.getpostman.com/view/238826/2s8ZDbW1Gf
- group: operate
  title: ''
  type: Support
  url: https://help.fitbark.com/en/collections/3873135
- group: commercial
  title: ''
  type: TermsOfService
  url: https://help.fitbark.com/en/articles/6490193
- group: start
  title: ''
  type: SignUp
  url: https://forms.gle/tPAsmmEv9718a2ss7
- group: company
  title: ''
  type: Website
  url: https://fitbark.com/
- group: commercial
  href: https://artifacts.apis.io/fitbark/terms/fitbark-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/fitbark-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/fitbark/eligibility/fitbark-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/fitbark-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/fitbark/ai-preferences/fitbark-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/fitbark-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/fitbark/data-license/fitbark-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/fitbark-data-license.yml
created: '2026-07-17'
description: FitBark makes GPS and health-monitoring wearables for dogs and offers the FitBark Public API (v2), an OAuth 2.0 REST API that lets developers integrate FitBark activity and health data into third-party mobile and web applications. The API exposes a dog's activity series and totals, time-at-activity-level breakdowns, daily activity-point goals, similar-dog statistics, related users and dogs, and Base64/JPEG profile pictures. Approved developers receive a client_id and client_secret and authenticate with the OAuth 2.0 authorization_code and client_credentials grants (base host https://app.fitbark.com). FitBark was a Techstars portfolio company; this profile was enriched by API Evangelist from FitBark's official published developer documentation and Postman collection.
image: https://www.fitbark.com/favicon.ico
layout: provider
modified: '2026-10-06'
name: FitBark
nav: Providers
network: true
overview: 'FitBark publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 5 APIs, including Activity API, Dog API, Goals API, and 2 more. Tagged areas include Company, Dogs, Pets, Wearables, and Activity Tracking.


  The FitBark catalog on APIs.io includes 1 Spectral governance ruleset.


  FitBark''s developer surface includes engineering blog, authentication, documentation, API reference, support, signup flow, and 17 more developer resources.'
random_paper: 19
rules:
- authorship: generated
  effective_rule_count: 103
  extends:
  - spectral:oas
  name: FitBark API Rules
  rule_count: 62
  severity_counts:
    error: 59
    hint: 0
    info: 1
    warn: 2
  slug: fitbark-rules
scopes:
- name: FitBark Scopes
  scope_count: 1
  slug: fitbark-scopes
  summary_line: 1 scope · authorizationCode/clientCredentials
score:
  band: thin
  composite: 39.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.13
      facet: regulatory
      mean: 12.1
      score: 19.6
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 38.86
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 39.28
  coverage:
    artifact_dirs: 28
    catalog_earned: 41.5
    catalog_earned_first_party: 0.0
    catalog_gap: 73.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 29.8
    contract_governance: 18.2
    contract_quality: 53.1
    developer_ergonomics: 50.6
    discoverability: 73.2
    operational_transparency: 0.0
  previous_composite: 39.3
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 5
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 19.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/fitbark/fitbark-2026-07-25T214628.png
security:
- kind: authentication
  name: FitBark Authentication
  slug: fitbark-authentication
  summary_line: http/oauth2 · 2 schemes
- kind: domain-security
  name: FitBark Domain Security
  slug: fitbark-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 2
skills:
- name: Manage a dog's FitBark daily goal
  slug: fitbark-manage-daily-goal
  url: https://artifacts.apis.io/fitbark/skills/fitbark-manage-daily-goal.md
- name: Read a dog's FitBark activity
  slug: fitbark-read-dog-activity
  url: https://artifacts.apis.io/fitbark/skills/fitbark-read-dog-activity.md
slug: fitbark
tags:
- Company
- Dogs
- Pets
- Wearables
- Activity Tracking
- Health
- IoT
- Fitness
website: https://fitbark.com/
---
