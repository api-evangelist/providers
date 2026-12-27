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
  - sandbox
  trial: false
  try_now: false
agent_readiness:
  band: agent-ready
  band_gated_from: agent-native
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: verified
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
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: served
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 42.2
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 8
  human_in_the_loop: 1
  name: Door Agentic Access
  operation_count: 15
  slug: door-agentic-access
  summary_line: 15 operations · 8 acting · 1 human-in-the-loop
api_count: 2
apis:
- baseURL: https://rest.latchaccess.com/access/sdk
  baseurl_source: declared
  description: User access management operations
  name: Door Access Management API
  slug: door-access-management-api
- baseURL: https://rest.latchaccess.com/access/sdk
  baseurl_source: declared
  description: Building operations
  name: Door Buildings API
  slug: door-buildings-api
- baseURL: https://rest.latchaccess.com/access/sdk
  baseurl_source: declared
  description: Door/Key and key operations
  name: Door Doors and Keys API
  slug: door-doors-and-keys-api
- baseURL: https://auth.prod.latch.com
  baseurl_source: contract
  description: Partner authentication operations
  name: Door Partner Authentication API
  slug: door-partner-authentication-api
- baseURL: https://auth.prod.latch.com
  baseurl_source: contract
  description: User authentication operations
  name: Door User Authentication API
  slug: door-user-authentication-api
- baseURL: https://rest.latchaccess.com/access/sdk
  baseurl_source: declared
  description: User operations
  name: Door Users API
  slug: door-users-api
artifact_total: 18
collections:
- collection_type: open
  name: Authentication Access Management API
  slug: open-door-access-management-api
- collection_type: open
  name: Authentication Access Management Buildings API
  slug: open-door-buildings-api
- collection_type: open
  name: Authentication Access Management Doors and Keys API
  slug: open-door-doors-and-keys-api
- collection_type: open
  name: Authentication Access Management Partner Authentication API
  slug: open-door-partner-authentication-api
- collection_type: open
  name: Authentication Access Management User Authentication API
  slug: open-door-user-authentication-api
- collection_type: open
  name: Authentication Access Management Users API
  slug: open-door-users-api
common:
- group: other
  href: https://artifacts.apis.io/door/capabilities/door-capability-edges.yml
  title: Door Business Capability Map
  type: CapabilityMap
  url: capabilities/door-capability-edges.yml
- group: company
  title: ''
  type: Website
  url: https://door.com/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://developers.door.com/
- group: docs
  title: ''
  type: Documentation
  url: https://developers.door.com/docs
- group: docs
  title: ''
  type: APIReference
  url: https://developers.door.com/reference
- group: start
  title: ''
  type: GettingStarted
  url: https://developers.door.com/docs
- group: operate
  title: ''
  type: Support
  url: https://support.door.com/hc/en-us
- group: company
  title: ''
  type: Blog
  url: https://door.com/articles
- group: start
  title: ''
  type: SignUp
  url: https://app.door.com
- group: start
  title: ''
  type: Login
  url: https://app.door.com
- group: commercial
  title: ''
  type: TermsOfService
  url: https://door.com/policy/terms-of-service
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://door.com/policy/privacy
- group: operate
  title: ''
  type: StatusPage
  url: https://status.latch.com
- group: operate
  title: ''
  type: Deprecation
  url: https://developers.door.com/docs/migrating-from-latch-sdk-v1-to-opendoor-sdk-v2.md
- group: auth
  href: https://artifacts.apis.io/door/authentication/door-authentication.yml
  title: ''
  type: Authentication
  url: authentication/door-authentication.yml
- group: design
  href: https://artifacts.apis.io/door/conventions/door-conventions.yml
  title: ''
  type: Conventions
  url: conventions/door-conventions.yml
- group: design
  href: https://artifacts.apis.io/door/errors/door-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/door-problem-types.yml
- group: design
  href: https://artifacts.apis.io/door/errors/door-error-codes.yml
  title: Error code registry
  type: ErrorCatalog
  url: errors/door-error-codes.yml
- group: design
  href: https://artifacts.apis.io/door/lifecycle/door-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/door-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/door/conformance/door-conformance.yml
  title: ''
  type: Conformance
  url: conformance/door-conformance.yml
- group: design
  href: https://artifacts.apis.io/door/data-model/door-data-model.yml
  title: ''
  type: DataModel
  url: data-model/door-data-model.yml
- group: build
  href: https://artifacts.apis.io/door/packages/door-packages.yml
  title: ''
  type: Packages
  url: packages/door-packages.yml
- group: build
  href: https://artifacts.apis.io/door/packages/door-packages.yml
  title: ''
  type: SDKs
  url: packages/door-packages.yml
- group: agent
  href: https://artifacts.apis.io/door/mcp/door-mcp.yml
  title: ''
  type: X-MCPServerCandidate
  url: mcp/door-mcp.yml
- group: agent
  href: https://artifacts.apis.io/door/llms/door-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/door-llms.txt
- group: agent
  href: https://artifacts.apis.io/door/well-known/door-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/door-well-known.yml
- group: other
  href: https://artifacts.apis.io/door/overlays/door-partner-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/door-partner-overlay.yaml
- group: auth
  href: https://artifacts.apis.io/door/security/door-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/door-domain-security.yml
- group: agent
  href: https://artifacts.apis.io/door/agentic-access/door-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/door-agentic-access.yml
- group: agent
  href: https://artifacts.apis.io/door/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: start
  href: https://artifacts.apis.io/door/sandbox/door-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/door-sandbox.yml
- group: operate
  href: https://artifacts.apis.io/door/changelog/door-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/door-changelog.yml
- group: commercial
  href: https://artifacts.apis.io/door/terms/door-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/door-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/door/privacy/door-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/door-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/door/eligibility/door-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/door-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/door/ai-preferences/door-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/door-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/door/data-license/door-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/door-data-license.yml
created: '2026-07-17'
description: DOOR (formerly Latch) is a multifamily proptech company providing a smart-building access and building-intelligence platform. It unifies smart locks, readers, intercoms, cameras, thermostats and sensors with software (DOOR OS) for property managers, and integrates with property-management systems such as Yardi, RealPage, Entrata, and AppFolio. DOOR exposes its capabilities to authorized partners through OpenDOOR - a set of REST APIs plus native iOS, Android, and Web SDKs - letting partner apps enumerate buildings, doors, keys, and users and grant, update, or revoke resident access. The API is secured with Auth0-issued JWTs (partner-scoped machine-to-machine and user-scoped passwordless tokens). This profile was enriched by the API Evangelist pipeline from DOOR's public developer hub at developers.door.com.
image: https://cdn.prod.website-files.com/6838ad705264e74df1653563/683f3efb468620cdf85dd643_door-logo-webclip.png
layout: provider
modified: '2026-07-18'
name: Door
nav: Providers
network: true
overview: 'Door publishes 2 API contracts, indexed on the [APIs.io](https://apis.io/) network as 6 APIs, including Access Management API, Buildings API, Doors and Keys API, and 3 more. Tagged areas include Company, Access Control, Smart Buildings, PropTech, and Physical Security.


  The Door catalog on APIs.io includes 1 Spectral governance ruleset.


  Door''s developer surface includes documentation, API reference, getting-started guide, support, engineering blog, signup flow, authentication, and 30 more developer resources.'
random_paper: 36
rules:
- authorship: generated
  effective_rule_count: 110
  extends:
  - spectral:oas
  name: Door API Rules
  rule_count: 69
  severity_counts:
    error: 67
    hint: 0
    info: 1
    warn: 1
  slug: door-rules
score:
  band: developing
  composite: 47.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.71
      facet: regulatory
      mean: 15.1
      score: 19.8
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 47.65
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 47.65
  coverage:
    artifact_dirs: 34
    catalog_earned: 41.5
    catalog_earned_first_party: 0.0
    catalog_gap: 73.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 31.9
    contract_governance: 18.2
    contract_quality: 54.1
    developer_ergonomics: 68.0
    discoverability: 73.2
    operational_transparency: 35.7
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 47.6
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 6
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 19.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/door/door-2026-07-25T212301.png
security:
- kind: authentication
  name: Door Authentication
  slug: door-authentication
  summary_line: http/oauth2 · 3 schemes
- kind: domain-security
  name: Door Domain Security
  slug: door-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 2
skills:
- name: Audit and revoke resident access
  slug: door-audit-and-revoke-access
  url: https://artifacts.apis.io/door/skills/door-audit-and-revoke-access.md
- name: Grant a resident access to doors
  slug: door-grant-resident-access
  url: https://artifacts.apis.io/door/skills/door-grant-resident-access.md
slug: door
tags:
- Company
- Access Control
- Smart Buildings
- PropTech
- Physical Security
- IoT
- Multifamily
- Real Estate
- Smart Lock
- Building Automation
website: https://door.com/
---
