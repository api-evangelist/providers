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
  trial: false
  try_now: false
agent_readiness:
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: false
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: false
    delegated_identity: served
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
  score: 13.4
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: The CentralReach Enhanced API lets partner organizations connect securely to the CentralReach platform and integrate with third-party applications. Authentication is OAuth 2.0 client-credentials again
  name: CentralReach Enhanced API
  slug: centralreach-enhanced-api
artifact_total: 5
common:
- group: company
  title: ''
  type: Blog
  url: https://centralreach.com/news/
- group: company
  title: ''
  type: BlogRSS
  url: https://centralreach.com/feed/
- group: auth
  href: https://artifacts.apis.io/centralreach/security/centralreach-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/centralreach-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://centralreach.com/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://centralreach.com/resources/api/
- group: docs
  title: ''
  type: Documentation
  url: https://centralreach.com/resources/api/requests/
- group: start
  title: ''
  type: GettingStarted
  url: https://centralreach.com/resources/api/
- group: operate
  title: ''
  type: Support
  url: https://community.centralreach.com/
- group: company
  title: ''
  type: Blog
  url: https://centralreach.com/cr-blog/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/CentralReach
- group: start
  title: ''
  type: SignUp
  url: https://centralreach.com/book-demo/
- group: start
  title: ''
  type: Login
  url: https://login.centralreach.com/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://centralreach.com/legal/terms-policies/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://centralreach.com/legal/privacy-policy/
- group: operate
  title: ''
  type: StatusPage
  url: https://status.centralreach.com/
- group: auth
  title: ''
  type: Compliance
  url: https://centralreach.com/about/security/
- group: auth
  href: https://artifacts.apis.io/centralreach/authentication/centralreach-authentication.yml
  title: ''
  type: Authentication
  url: authentication/centralreach-authentication.yml
- group: auth
  href: https://artifacts.apis.io/centralreach/scopes/centralreach-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/centralreach-scopes.yml
- group: design
  href: https://artifacts.apis.io/centralreach/conventions/centralreach-conventions.yml
  title: ''
  type: Conventions
  url: conventions/centralreach-conventions.yml
- group: design
  href: https://artifacts.apis.io/centralreach/errors/centralreach-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/centralreach-problem-types.yml
- group: design
  href: https://artifacts.apis.io/centralreach/lifecycle/centralreach-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/centralreach-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/centralreach/conformance/centralreach-conformance.yml
  title: ''
  type: Conformance
  url: conformance/centralreach-conformance.yml
- group: auth
  href: https://artifacts.apis.io/centralreach/security/centralreach-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/centralreach-trust-center.yml
- group: agent
  href: https://artifacts.apis.io/centralreach/well-known/centralreach-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/centralreach-well-known.yml
- group: other
  href: https://artifacts.apis.io/centralreach/privacy/centralreach-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/centralreach-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/centralreach/compliance/centralreach-compliance.yml
  title: ''
  type: Attestations
  url: compliance/centralreach-compliance.yml
created: '2026-07-17'
description: CentralReach is a healthcare software and services platform for organizations that serve children and adults diagnosed with autism and related intellectual and developmental disabilities (IDD). Its integrated practice-management and electronic-medical-record (EMR) system covers clinical data collection, scheduling, note drafting and auditing, claims management and billing, staff training and certification, and caregiver engagement across ABA therapy, multidisciplinary therapy, and special-education providers. CentralReach publishes a gated Enhanced API (OAuth 2.0 client-credentials, JWT) at partners-api.centralreach.com for securely connecting the platform to critical third-party applications, with access provisioned through a dedicated CentralReach representative. Surfaced as a portfolio company of Insight Partners and enriched by the API Evangelist pipeline.
image: https://centralreach.com/wp-content/uploads/2022/05/logo-centralreach-navy-teal-yoast.jpg
layout: provider
modified: '2026-10-06'
name: CentralReach
nav: Providers
network: true
overview: 'CentralReach is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Healthcare, ABA Therapy, Autism, and IDD.


  CentralReach''s developer surface includes engineering blog, documentation, getting-started guide, support, signup flow, authentication, and 20 more developer resources.'
random_paper: 20
scopes:
- name: CentralReach Scopes
  scope_count: 4
  slug: centralreach-scopes
  summary_line: 4 scopes · clientCredentials
score:
  band: thin
  composite: 35.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.26
      facet: regulatory
      mean: 12.1
      score: 27.2
      weight: 0.15
    base: 32.91
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 35.18
  coverage:
    artifact_dirs: 16
    catalog_earned: 37.0
    catalog_earned_first_party: 0.0
    catalog_gap: 78.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 48.9
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 55.8
    discoverability: 73.2
    operational_transparency: 19.0
  previous_composite: 35.2
  provenance:
    conformance: first-party
  regulatory:
    applies: true
    jurisdictions:
    - jurisdiction: CA
      standard: pipeda
    - jurisdiction: EU
      standard: gdpr
    - jurisdiction: US
      standard: ferpa
    - jurisdiction: US
      standard: hipaa
    jurisdictions_satisfied: 3
    matched_via: tags
    regime: Health
    regime_id: health
    score: 27.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/centralreach/centralreach-2026-07-25T204931.png
security:
- kind: authentication
  name: CentralReach Authentication
  slug: centralreach-authentication
  summary_line: oauth2/apiKey · 2 schemes
- kind: domain-security
  name: CentralReach Domain Security
  slug: centralreach-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: trust-center
  name: CentralReach Trust Center
  slug: centralreach-trust-center
  summary_line: SOC 2, HIPAA, PCI DSS, FERPA, GDPR, UK GDPR, EU-U.S. Data Privacy Framework, Swiss-U.S. Data Privacy Framework, UK Data Privacy Framework, PIPEDA
slug: centralreach
tags:
- Company
- Healthcare
- ABA Therapy
- Autism
- IDD
- Electronic Health Records
- Practice Management
- Behavioral Health
- Special Education
- Billing
- OAuth
- Authentication
website: https://centralreach.com/
---
