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
    dry_run_mode: na
    dynamic_client_registration: false
    error_semantics: verified
    event_surface_described: false
    idempotency: na
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: partial
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: na
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 34.0
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 0
  human_in_the_loop: 0
  name: Bitfinder Agentic Access
  operation_count: 6
  slug: bitfinder-agentic-access
  summary_line: 6 operations
api_count: 1
apis:
- baseURL: https://developer-apis.awair.is/v1
  baseurl_source: declared
  description: Time-series indoor air quality readings
  name: Bitfinder Air Data API
  slug: bitfinder-air-data-api
- baseURL: https://developer-apis.awair.is/v1
  baseurl_source: declared
  description: Devices registered to the authenticated user
  name: Bitfinder Devices API
  slug: bitfinder-devices-api
- baseURL: https://developer-apis.awair.is/v1
  baseurl_source: declared
  description: Authenticated Awair user profile
  name: Bitfinder User API
  slug: bitfinder-user-api
artifact_total: 14
collections:
- collection_type: open
  name: Awair Home & OAuth Developer Air Data API
  slug: open-bitfinder-air-data-api
- collection_type: open
  name: Awair Home & OAuth Developer Air Data Devices API
  slug: open-bitfinder-devices-api
- collection_type: open
  name: Awair Home & OAuth Developer Air Data User API
  slug: open-bitfinder-user-api
common:
- group: company
  title: ''
  type: Website
  url: https://getawair.com/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://developer.getawair.com/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.developer.getawair.com/
- group: docs
  title: ''
  type: APIReference
  url: https://docs.developer.getawair.com/
- group: start
  title: ''
  type: GettingStarted
  url: https://support.getawair.com/hc/en-us/articles/360049982333-Using-Awair-Developer-APIs
- group: operate
  title: ''
  type: Support
  url: https://support.getawair.com/hc/en-us
- group: company
  title: ''
  type: Blog
  url: https://www.getawair.com/authors/awair
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/getawair
- group: operate
  title: ''
  type: StatusPage
  url: https://status.getawair.com/
- group: start
  title: ''
  type: SignUp
  url: https://developer.getawair.com/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://getawair.com/pages/legal
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://getawair.com/pages/legal
- group: auth
  href: https://artifacts.apis.io/bitfinder/authentication/bitfinder-authentication.yml
  title: ''
  type: Authentication
  url: authentication/bitfinder-authentication.yml
- group: auth
  href: https://artifacts.apis.io/bitfinder/scopes/bitfinder-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/bitfinder-scopes.yml
- group: agent
  href: https://artifacts.apis.io/bitfinder/agentic-access/bitfinder-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/bitfinder-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/bitfinder/security/bitfinder-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/bitfinder-domain-security.yml
- group: design
  href: https://artifacts.apis.io/bitfinder/conventions/bitfinder-conventions.yml
  title: ''
  type: Conventions
  url: conventions/bitfinder-conventions.yml
- group: operate
  href: https://artifacts.apis.io/bitfinder/rate-limits/bitfinder-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/bitfinder-rate-limits.yml
- group: design
  href: https://artifacts.apis.io/bitfinder/errors/bitfinder-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/bitfinder-problem-types.yml
- group: design
  href: https://artifacts.apis.io/bitfinder/lifecycle/bitfinder-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/bitfinder-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/bitfinder/conformance/bitfinder-conformance.yml
  title: ''
  type: Conformance
  url: conformance/bitfinder-conformance.yml
- group: design
  href: https://artifacts.apis.io/bitfinder/data-model/bitfinder-data-model.yml
  title: ''
  type: DataModel
  url: data-model/bitfinder-data-model.yml
- group: build
  href: https://artifacts.apis.io/bitfinder/packages/bitfinder-packages.yml
  title: ''
  type: Packages
  url: packages/bitfinder-packages.yml
- group: agent
  href: https://artifacts.apis.io/bitfinder/well-known/bitfinder-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/bitfinder-well-known.yml
- group: agent
  href: https://artifacts.apis.io/bitfinder/mcp/bitfinder-mcp.yml
  title: ''
  type: X-MCPServerCandidate
  url: mcp/bitfinder-mcp.yml
- group: agent
  href: https://artifacts.apis.io/bitfinder/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: agent
  href: https://artifacts.apis.io/bitfinder/llms/bitfinder-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/bitfinder-llms.txt
- group: other
  href: https://artifacts.apis.io/bitfinder/overlays/bitfinder-awair-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/bitfinder-awair-overlay.yaml
- group: commercial
  href: https://artifacts.apis.io/bitfinder/terms/bitfinder-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/bitfinder-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/bitfinder/privacy/bitfinder-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/bitfinder-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/bitfinder/eligibility/bitfinder-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/bitfinder-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/bitfinder/ai-preferences/bitfinder-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/bitfinder-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/bitfinder/data-license/bitfinder-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/bitfinder-data-license.yml
created: '2026-07-17'
description: Bitfinder, Inc., doing business as Awair, builds indoor air quality (IAQ) monitors and a cloud platform used across homes, offices, schools, and commercial spaces. Its devices (Awair Element, Awair Omni, and 2nd Edition) measure the Awair Score along with temperature, humidity, CO2, chemicals (VOC), and fine dust (PM2.5). The Awair Home & OAuth Developer API lets developers, partners, and hobbyists read a user's registered devices and their air-data time series (latest, raw per-second, 5-minute-average, and 15-minute-average) on behalf of Awair users, authorized with an OAuth 2.0 or Developer Console Bearer token. Bitfinder was a Techstars portfolio company.
image: https://cdn.prod.website-files.com/606ca67e54e3f68fa1be1f6b/652df95bec0aa957aba241bd_Frame%201060.png
layout: provider
modified: '2026-07-18'
name: Bitfinder
nav: Providers
network: true
overview: 'Bitfinder publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 3 APIs: Air Data API, Devices API, and User API. Tagged areas include Company, Air Quality, IoT, Environmental Monitoring, and Smart Home.


  The Bitfinder catalog on APIs.io includes 1 Spectral governance ruleset.


  Bitfinder''s developer surface includes documentation, API reference, getting-started guide, support, engineering blog, signup flow, authentication, and 26 more developer resources.'
random_paper: 31
rate_limits:
- limit_count: 2
  name: Bitfinder Rate Limits
  slug: bitfinder-rate-limits
rules:
- authorship: generated
  effective_rule_count: 98
  extends:
  - spectral:oas
  name: Bitfinder API Rules
  rule_count: 57
  severity_counts:
    error: 55
    hint: 0
    info: 1
    warn: 1
  slug: bitfinder-rules
scopes:
- name: Bitfinder Scopes
  scope_count: 0
  slug: bitfinder-scopes
  summary_line: OAuth 2.0 · no documented scopes
score:
  band: developing
  composite: 40.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.69
      facet: regulatory
      mean: 12.1
      score: 23.4
      weight: 0.15
    base: 38.35
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 40.04
  coverage:
    artifact_dirs: 32
    catalog_earned: 49.5
    catalog_earned_first_party: 8.0
    catalog_gap: 65.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 42.6
    contract_governance: 18.2
    contract_quality: 15.4
    developer_ergonomics: 57.6
    discoverability: 73.2
    operational_transparency: 38.1
  previous_composite: 40.0
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 3
      marker_coverage: 100.0
      total: 3
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 23.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: this provider''s published contracts declare no write operations, and a read-only API cannot create-or-update. Excluded from the denominator, not zeroed.'
    reason: read_only
screenshot: https://apis.io/screenshots/bitfinder/bitfinder-2026-07-25T203146.png
security:
- kind: authentication
  name: Bitfinder Authentication
  slug: bitfinder-authentication
  summary_line: http/oauth2 · 2 schemes
- kind: domain-security
  name: Bitfinder Domain Security
  slug: bitfinder-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 2
skills:
- name: Fetch Awair air-data history
  slug: bitfinder-fetch-air-data-history
  url: https://artifacts.apis.io/bitfinder/skills/bitfinder-fetch-air-data-history.md
- name: Read latest Awair air quality
  slug: bitfinder-read-latest-air-quality
  url: https://artifacts.apis.io/bitfinder/skills/bitfinder-read-latest-air-quality.md
slug: bitfinder
tags:
- Company
- Air Quality
- IoT
- Environmental Monitoring
- Smart Home
- Sensors
- Health
- Developer API
website: https://getawair.com/
---
