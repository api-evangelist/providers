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
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: na
    dynamic_client_registration: false
    error_semantics: derived
    event_surface_described: false
    idempotency: na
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
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: na
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 27.1
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 0
  human_in_the_loop: 0
  name: LEEO Insurance Services Agentic Access
  operation_count: 7
  slug: leeo-insurance-services-agentic-access
  summary_line: 7 operations
api_count: 4
apis:
- baseURL: https://api.leeoinsurance.com/api/v1
  baseurl_source: declared
  description: Daily and weekly aggregated driver scorecards.
  name: LEEO Insurance Services Aggregates API
  slug: leeo-insurance-services-aggregates-api
- baseURL: https://api.leeoinsurance.com/api/v1
  baseurl_source: declared
  description: Fleet driver roster.
  name: LEEO Insurance Services Drivers API
  slug: leeo-insurance-services-drivers-api
- baseURL: https://api.leeoinsurance.com/api/v1
  baseurl_source: declared
  description: Generated fleet report links.
  name: LEEO Insurance Services Reports API
  slug: leeo-insurance-services-reports-api
- baseURL: https://api.leeoinsurance.com/api/v1
  baseurl_source: declared
  description: Trip lists, trip detail, paths, and driving events.
  name: LEEO Insurance Services Trips API
  slug: leeo-insurance-services-trips-api
artifact_total: 15
collections:
- collection_type: open
  name: LEEO Fleet Telematics Aggregates API
  slug: open-leeo-insurance-services-aggregates-api
- collection_type: open
  name: LEEO Fleet Telematics Aggregates Drivers API
  slug: open-leeo-insurance-services-drivers-api
- collection_type: open
  name: LEEO Fleet Telematics Aggregates Reports API
  slug: open-leeo-insurance-services-reports-api
- collection_type: open
  name: LEEO Fleet Telematics Aggregates Trips API
  slug: open-leeo-insurance-services-trips-api
common:
- group: other
  href: https://artifacts.apis.io/leeo-insurance-services/overlays/leeo-insurance-services-fleet-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/leeo-insurance-services-fleet-overlay.yaml
- group: start
  title: ''
  type: DeveloperPortal
  url: https://docs.leeoinsurance.com/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.leeoinsurance.com/
- group: docs
  title: ''
  type: APIReference
  url: https://docs.leeoinsurance.com/leeo-apis/
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.leeoinsurance.com/
- group: operate
  title: ''
  type: Support
  url: https://leeoinsurance.com/contact
- group: company
  title: ''
  type: Blog
  url: https://leeoinsurance.com/blog
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/fairmatic
- group: start
  title: ''
  type: Login
  url: https://app.fairmatic.com/login/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://leeoinsurance.com/terms-of-service
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://leeoinsurance.com/privacy-policy
- group: company
  title: ''
  type: Website
  url: https://leeoinsurance.com/
- group: build
  href: https://artifacts.apis.io/leeo-insurance-services/packages/leeo-insurance-services-packages.yml
  title: ''
  type: Packages
  url: packages/leeo-insurance-services-packages.yml
- group: build
  href: https://artifacts.apis.io/leeo-insurance-services/packages/leeo-insurance-services-packages.yml
  title: ''
  type: SDKs
  url: packages/leeo-insurance-services-packages.yml
- group: auth
  href: https://artifacts.apis.io/leeo-insurance-services/authentication/leeo-insurance-services-authentication.yml
  title: ''
  type: Authentication
  url: authentication/leeo-insurance-services-authentication.yml
- group: design
  href: https://artifacts.apis.io/leeo-insurance-services/conventions/leeo-insurance-services-conventions.yml
  title: ''
  type: Conventions
  url: conventions/leeo-insurance-services-conventions.yml
- group: design
  href: https://artifacts.apis.io/leeo-insurance-services/errors/leeo-insurance-services-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/leeo-insurance-services-problem-types.yml
- group: design
  href: https://artifacts.apis.io/leeo-insurance-services/lifecycle/leeo-insurance-services-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/leeo-insurance-services-lifecycle.yml
- group: operate
  href: https://artifacts.apis.io/leeo-insurance-services/changelog/leeo-insurance-services-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/leeo-insurance-services-changelog.yml
- group: design
  href: https://artifacts.apis.io/leeo-insurance-services/conformance/leeo-insurance-services-conformance.yml
  title: ''
  type: Conformance
  url: conformance/leeo-insurance-services-conformance.yml
- group: design
  href: https://artifacts.apis.io/leeo-insurance-services/data-model/leeo-insurance-services-data-model.yml
  title: ''
  type: DataModel
  url: data-model/leeo-insurance-services-data-model.yml
- group: agent
  href: https://artifacts.apis.io/leeo-insurance-services/mcp/leeo-insurance-services-mcp.yml
  title: ''
  type: X-MCPServerCandidate
  url: mcp/leeo-insurance-services-mcp.yml
- group: agent
  href: https://artifacts.apis.io/leeo-insurance-services/llms/leeo-insurance-services-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/leeo-insurance-services-llms.txt
- group: agent
  href: https://artifacts.apis.io/leeo-insurance-services/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: agent
  href: https://artifacts.apis.io/leeo-insurance-services/agentic-access/leeo-insurance-services-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/leeo-insurance-services-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/leeo-insurance-services/security/leeo-insurance-services-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/leeo-insurance-services-domain-security.yml
- group: commercial
  href: https://artifacts.apis.io/leeo-insurance-services/terms/leeo-insurance-services-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/leeo-insurance-services-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/leeo-insurance-services/privacy/leeo-insurance-services-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/leeo-insurance-services-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/leeo-insurance-services/eligibility/leeo-insurance-services-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/leeo-insurance-services-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/leeo-insurance-services/ai-preferences/leeo-insurance-services-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/leeo-insurance-services-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/leeo-insurance-services/data-license/leeo-insurance-services-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/leeo-insurance-services-data-license.yml
created: '2026-07-17'
description: LEEO Insurance Services is a San Francisco-based managing general agent (MGA) for commercial auto insurance, founded in 2017 and known as Fairmatic until its December 2025 rebrand. LEEO underwrites and prices fleet policies using telematics collected from drivers' phones through its mobile SDK, applying machine learning across underwriting, pricing, and claims, and rewarding safer driving with renewal credits and cashback. It writes fleet classes including non-emergency medical transport, light business auto, and last-mile delivery, selling through brokers. LEEO exposes a read-only REST Fleet Telematics API returning the driver roster, trip histories, trip paths and driving events, and daily and weekly driver safety scorecards, plus native SDKs for Android, iOS, React Native, and MAUI. The company has raised $91M and is backed by Battery Ventures, Foundation Capital, and Aquiline Technology Growth.
image: https://framerusercontent.com/images/YggCBRfzpd8IYRlJTG6UlpdiYQ.png
layout: provider
modified: '2026-07-19'
name: LEEO Insurance Services
nav: Providers
network: true
overview: 'LEEO Insurance Services is listed with 4 APIs on the [APIs.io](https://apis.io/) network, including Aggregates API, Drivers API, Reports API, and 1 more. Tagged areas include Company, Insurance, Insurtech, Commercial Auto Insurance, and Telematics.


  The LEEO Insurance Services catalog on APIs.io includes 1 Spectral governance ruleset.


  LEEO Insurance Services'' developer surface includes documentation, API reference, getting-started guide, support, engineering blog, authentication, changelog, and 24 more developer resources.'
random_paper: 27
rules:
- authorship: generated
  effective_rule_count: 108
  extends:
  - spectral:oas
  name: LEEO Insurance Services API Rules
  rule_count: 67
  severity_counts:
    error: 65
    hint: 0
    info: 1
    warn: 1
  slug: leeo-insurance-services-rules
score:
  band: thin
  composite: 38.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.03
      facet: regulatory
      mean: 16.6
      score: 16.8
      weight: 0.15
    base: 38.46
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 38.49
  coverage:
    artifact_dirs: 30
    catalog_earned: 44.5
    catalog_earned_first_party: 0.0
    catalog_gap: 70.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 42.6
    contract_governance: 18.2
    contract_quality: 18.1
    developer_ergonomics: 64.5
    discoverability: 78.6
    operational_transparency: 19.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-states
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - north-america
  previous_composite: 38.5
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 5
      marker_coverage: 100.0
      total: 5
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Insurance
    regime_id: insurance
    score: 16.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: this provider''s published contracts declare no write operations, and a read-only API cannot create-or-update. Excluded from the denominator, not zeroed.'
    reason: read_only
screenshot: https://apis.io/screenshots/leeo-insurance-services/leeo-insurance-services-2026-07-25T224822.png
security:
- kind: authentication
  name: LEEO Insurance Services Authentication
  slug: leeo-insurance-services-authentication
  summary_line: apiKey · 1 scheme
- kind: domain-security
  name: LEEO Insurance Services Domain Security
  slug: leeo-insurance-services-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 3
skills:
- name: LEEO driver safety review
  slug: leeo-insurance-services-driver-safety-review
  url: https://artifacts.apis.io/leeo-insurance-services/skills/leeo-insurance-services-driver-safety-review.md
- name: LEEO fleet reporting export
  slug: leeo-insurance-services-fleet-reporting
  url: https://artifacts.apis.io/leeo-insurance-services/skills/leeo-insurance-services-fleet-reporting.md
- name: LEEO trip investigation
  slug: leeo-insurance-services-trip-investigation
  url: https://artifacts.apis.io/leeo-insurance-services/skills/leeo-insurance-services-trip-investigation.md
slug: leeo-insurance-services
tags:
- Company
- Insurance
- Insurtech
- Commercial Auto Insurance
- Telematics
- Fleet Management
- Driving Behavior
- Risk Management
- Managing General Agent
- Mobile SDK
website: https://leeoinsurance.com/
---
