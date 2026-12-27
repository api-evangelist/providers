---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - authentication
  - scopes
  - security
  - '{''url'': ''https://envisagenow.com'', ''status'': 301, ''note'': ''declared website redirects to https://www.acadis.com/ — a different registrable domain (envisagenow.com -> acadis.com), possible rename or acquisition (probed 2026-09-03, roadmap#169)''}'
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
api_count: 0
artifact_total: 4
common:
- group: company
  title: ''
  type: Website
  url: https://envisagenow.com
- group: company
  title: ''
  type: Blog
  url: https://www.acadis.com/types/blog/
- group: operate
  title: ''
  type: Support
  url: https://www.acadis.com/contact-acadis/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.acadis.com/privacy-policy/
- group: start
  title: ''
  type: Login
  url: https://community.envisagenow.com/cares/s/login/
- group: start
  title: ''
  type: Portal
  url: https://community.envisagenow.com/cares/s/
- group: agent
  href: https://artifacts.apis.io/envisagenow/well-known/envisagenow-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/envisagenow-well-known.yml
- group: auth
  href: https://artifacts.apis.io/envisagenow/authentication/envisagenow-authentication.yml
  title: ''
  type: Authentication
  url: authentication/envisagenow-authentication.yml
- group: auth
  href: https://artifacts.apis.io/envisagenow/scopes/envisagenow-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/envisagenow-scopes.yml
- group: design
  href: https://artifacts.apis.io/envisagenow/conformance/envisagenow-conformance.yml
  title: ''
  type: Conformance
  url: conformance/envisagenow-conformance.yml
- group: auth
  href: https://artifacts.apis.io/envisagenow/security/envisagenow-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/envisagenow-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/envisagenow/security/envisagenow-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/envisagenow-vulnerability-disclosure.yml
- group: auth
  title: ''
  type: Security
  url: https://www.acadis.com/acadis-security-issue-reporting/
- group: agent
  href: https://artifacts.apis.io/envisagenow/llms/envisagenow-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/envisagenow-llms.txt
- group: other
  href: https://artifacts.apis.io/envisagenow/privacy/envisagenow-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/envisagenow-privacy-policy.yml
created: '2026-07-17'
description: Envisage Technologies LLC builds the Acadis Readiness Suite, a unified public-safety training, compliance, and performance management software platform used by more than 10,000 agencies and 2 million-plus first responders across law enforcement, fire and rescue, corrections, emergency communications, federal, military, and local-government organizations. Product lines include the Acadis Readiness Suite (recruit & hire, training & testing, compliance management, academy automation, performance management, internal affairs and case management, inventory, budgeting, and a blended/virtual LMS), Guardian Tracking (an early-intervention system for smaller agencies), and the Acadis Network for individuals. The company operates as envisagenow.com (now redirecting to acadis.com) and is a portfolio company of Norwest Venture Partners. Envisage publishes no public developer API; this profile is API Evangelist enrichment assembled from publicly discoverable surfaces only, including the
  Acadis Readiness Community Salesforce Experience Cloud identity provider.
image: https://www.acadis.com/wp-content/uploads/2021/08/home-banner-img.jpg
layout: provider
modified: '2026-07-19'
name: Envisagenow
nav: Providers
network: true
overview: 'Envisagenow is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Public Safety, Training, Compliance, and Performance Management.


  Envisagenow''s developer surface includes engineering blog, support, developer portal, authentication, and 11 more developer resources.'
random_paper: 30
scopes:
- name: Envisagenow Scopes
  scope_count: 36
  slug: envisagenow-scopes
  summary_line: 36 scopes · authorizationCode
score:
  band: emerging
  composite: 22.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 3.31
      facet: regulatory
      mean: 13.3
      score: 35.4
      weight: 0.15
    base: 19.22
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 22.53
  coverage:
    artifact_dirs: 10
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 23.4
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 27.9
    discoverability: 55.4
    operational_transparency: 9.5
  previous_composite: 22.5
  provenance:
    conformance: first-party
  regulatory:
    applies: true
    matched_via: tags
    regime: Government & Public Sector
    regime_id: government
    score: 35.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/envisagenow/envisagenow-2026-07-25T213448.png
security:
- kind: authentication
  name: Envisagenow Authentication
  slug: envisagenow-authentication
  summary_line: openIdConnect/oauth2 · 2 schemes
- kind: domain-security
  name: Envisagenow Domain Security
  slug: envisagenow-domain-security
  summary_line: TLSv1.3 · HSTS
- kind: vulnerability-disclosure
  name: Envisagenow Vulnerability Disclosure
  slug: envisagenow-vulnerability-disclosure
  summary_line: Hackerone
slug: envisagenow
tags:
- Company
- Public Safety
- Training
- Compliance
- Performance Management
- Law Enforcement
- First Responders
- Government
- Software-as-a-Service
website: https://envisagenow.com
---
