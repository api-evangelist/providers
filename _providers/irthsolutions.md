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
  band: human-only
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
    error_semantics: false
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
  score: 2.5
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: 'RESTful Integration API for the Irthnet / UtiliSphere platform. Secured with a per-integration API key, it lets external systems create and modify users, create and modify map layers, and manage work '
  name: Irth Integration API
  slug: irth-integration-api
artifact_total: 3
common:
- group: company
  title: ''
  type: BlogRSS
  url: https://irthsolutions.com/blog/rss.xml
- group: auth
  href: https://artifacts.apis.io/irthsolutions/security/irthsolutions-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/irthsolutions-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/irthsolutions/authentication/irthsolutions-authentication.yml
  title: ''
  type: Authentication
  url: authentication/irthsolutions-authentication.yml
- group: company
  title: ''
  type: Website
  url: https://irthsolutions.com
- group: docs
  title: ''
  type: Documentation
  url: https://www.irth.com/Irthnet/docs/api
- group: docs
  title: ''
  type: APIReference
  url: https://www.irth.com/Irthnet/docs/api
- group: operate
  title: ''
  type: Support
  url: https://irthsupport.irthsolutions.com/support/home
- group: start
  title: ''
  type: Login
  url: https://irth.com/Irthnet/Logon.aspx
- group: company
  title: ''
  type: Blog
  url: https://irthsolutions.com/blog
- group: commercial
  title: ''
  type: TermsOfService
  url: https://irthsolutions.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://irthsolutions.com/privacy-policy
- group: commercial
  href: https://artifacts.apis.io/irthsolutions/terms/irthsolutions-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/irthsolutions-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/irthsolutions/privacy/irthsolutions-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/irthsolutions-privacy-policy.yml
created: '2026-07-17'
description: Irth Solutions is a SaaS platform provider for critical-infrastructure damage prevention, asset (pipeline) integrity, and stakeholder land management, trusted by energy, utility, and telecom operators across the U.S. and Canada since 1995. Its products include 811 ticket management (UtiliSphere, Exactix, and 811spotter for contractors), one-call center notification, intelligent forms and workflows, inline-inspection and corrosion/crack asset-integrity analytics, and lease, royalty, and right-of-way land management, powered by business intelligence, analytics, and geospatial data. Irth exposes a RESTful Integration API (Irthnet / UtiliSphere) secured with a per-integration API key for creating and modifying users, map layers, and work items in real time.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/irthsolutions.png
layout: provider
modified: '2026-10-06'
name: Irth Solutions
nav: Providers
network: true
overview: 'Irth Solutions is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Damage Prevention, 811 Ticket Management, Utility Locating, and Pipeline Integrity.


  Irth Solutions'' developer surface includes authentication, documentation, API reference, support, engineering blog, and 8 more developer resources.'
random_paper: 7
score:
  band: emerging
  composite: 20.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.09
      facet: regulatory
      mean: 13.2
      score: 13.8
      weight: 0.15
    base: 20.83
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 20.92
  coverage:
    artifact_dirs: 9
    catalog_earned: 37.0
    catalog_earned_first_party: 0.0
    catalog_gap: 78.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 36.2
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 34.9
    discoverability: 66.1
    operational_transparency: 0.0
  previous_composite: 20.9
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Energy & Utilities
    regime_id: energy_utilities
    score: 13.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/irthsolutions/irthsolutions-2026-07-25T222928.png
security:
- kind: authentication
  name: Irth Solutions Authentication
  slug: irthsolutions-authentication
  summary_line: apiKey · 1 scheme
- kind: domain-security
  name: Irth Solutions Domain Security
  slug: irthsolutions-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: irthsolutions
tags:
- Company
- Damage Prevention
- 811 Ticket Management
- Utility Locating
- Pipeline Integrity
- Land Management
- Geospatial
- Software-as-a-Service
- Energy
- Utilities
- Telecommunications
website: https://irthsolutions.com
---
