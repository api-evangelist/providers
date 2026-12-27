---
access_model:
  confidence: medium
  gated: none
  gated_source:
  - onboarding
  label: Freemium · Self-serve signup
  onboarding: self-serve
  pricing: freemium
  public: false
  source:
  - plans
  - authentication
  - security
  trial: false
  try_now: true
agent_readiness:
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: bearer
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: verified
    event_surface_described: false
    idempotency: false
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
    pagination_ratio: false
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: derived
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 23.9
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 6
  human_in_the_loop: 0
  name: Certn Agentic Access
  operation_count: 14
  slug: certn-agentic-access
  summary_line: 14 operations · 6 acting
api_count: 1
apis:
- baseURL: https://api.certn.co/api/v1
  baseurl_source: declared
  description: Invite or instantly screen applicants and list applications (HR and PM surfaces).
  name: Certn Applications API
  phrasing_intents:
  - id: inviteHrApplicant
    intent: Invite an HR applicant to screen
    question: How do I send an HR applicant a link to fill in their screening information?
  - id: quickScreenHrApplicant
    intent: Screen an HR applicant instantly
    question: Can I screen an HR applicant without emailing them first?
  - id: listHrApplicants
    intent: List HR applications
    question: Which HR applications have been submitted?
  - id: invitePmApplicant
    intent: Invite a property-management applicant
    question: How do I invite a property management applicant to complete a screening?
  - id: quickScreenPmApplicant
    intent: Screen a property management applicant instantly
    question: Can I screen a rental applicant with just their email?
  - id: listPmApplicants
    intent: List property-management applications
    question: Which property management applications have been submitted?
  phrasing_ops: 6
  slug: certn-applications-api
- baseURL: https://api.certn.co/api/v1
  baseurl_source: declared
  description: Individual check types requested and returned within an application.
  name: Certn Checks API
  phrasing_intents:
  - id: listAvailableChecks
    intent: List background check types
    question: Which background check types can I order for a candidate?
  phrasing_ops: 1
  slug: certn-checks-api
- baseURL: https://api.certn.co/api/v1
  baseurl_source: declared
  description: Predefined bundles of checks and application upgrades.
  name: Certn Packages API
  phrasing_intents:
  - id: upgradeHrApplication
    intent: Add checks to an existing HR application
    question: Can I add more screening checks to an applicant's application after the first report?
  - id: listPackages
    intent: List screening packages
    question: Which screening packages are available for my team?
  phrasing_ops: 2
  slug: certn-packages-api
- baseURL: https://api.certn.co/api/v1
  baseurl_source: declared
  description: Consolidated applicant screening reports and results.
  name: Certn Reports API
  phrasing_intents:
  - id: getApplicantReport
    intent: Get an applicant's consolidated screening report
    question: What does the overall risk assessment say about a candidate?
  phrasing_ops: 1
  slug: certn-reports-api
- baseURL: https://api.certn.co/api/v1
  baseurl_source: declared
  description: Organizational hierarchy - Superteams, Teams, Users, reference templates.
  name: Certn Teams and Users API
  phrasing_intents:
  - id: listUsers
    intent: List users in my account
    question: Who are the users in my Certn account?
  - id: listTeams
    intent: List teams in my account
    question: What teams exist in my account?
  - id: getAddressReferenceTemplates
    intent: List address reference templates for a team
    question: What address reference templates are configured for a team?
  phrasing_ops: 3
  slug: certn-teams-and-users-api
- baseURL: https://api.certn.co/api/v1
  baseurl_source: declared
  description: Signed server-to-server callbacks for screening status updates.
  name: Certn Webhooks API
  phrasing_intents:
  - id: receiveWebhook
    intent: Receive screening status updates
    question: How does Certn notify me when a background check completes?
  phrasing_ops: 1
  slug: certn-webhooks-api
artifact_total: 21
collections:
- collection_type: open
  name: Certn Applications API
  slug: open-certn-applications-api
- collection_type: open
  name: Certn Applications Checks API
  slug: open-certn-checks-api
- collection_type: open
  name: Certn Applications Packages API
  slug: open-certn-packages-api
- collection_type: open
  name: Certn Applications Reports API
  slug: open-certn-reports-api
- collection_type: open
  name: Certn Applications Teams and Users API
  slug: open-certn-teams-and-users-api
- collection_type: open
  name: Certn Applications Webhooks API
  slug: open-certn-webhooks-api
- collection_type: open
  name: Certn API
  slug: open-certn
common:
- group: company
  title: ''
  type: BlogRSS
  url: https://certn.co/feed/
- group: other
  href: https://artifacts.apis.io/certn/capabilities/certn-capability-edges.yml
  title: Certn Business Capability Map
  type: CapabilityMap
  url: capabilities/certn-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/certn/agentic-access/certn-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/certn-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/certn/security/certn-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/certn-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/certn/security/certn-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/certn-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/certn/authentication/certn-authentication.yml
  title: ''
  type: Authentication
  url: authentication/certn-authentication.yml
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/Certn
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/certn
- group: company
  title: ''
  type: Website
  url: https://certn.co
- group: docs
  title: ''
  type: Documentation
  url: https://docs.certn.co/api
- group: commercial
  href: https://artifacts.apis.io/certn/plans/certn-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/certn-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/certn/rate-limits/certn-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/certn-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/certn/finops/certn-finops.yml
  title: ''
  type: FinOps
  url: finops/certn-finops.yml
- group: company
  title: ''
  type: Blog
  url: https://certn.co/blog/feed
created: '2026-07-03'
description: Certn is a Canada-based, globally operating background check and identity verification platform. Its RESTful API lets HR, property management, gig, and marketplace platforms order and retrieve criminal record checks, identity verification, credit, employment, education, credential, and reference checks across 200+ countries, then receive results and adjudicated reports. The API authenticates with OAuth 2.0 client credentials (Client ID / Client Secret exchanged for a Bearer token) and pushes status updates via signed webhooks. The original api.certn.co v1 REST API is deprecated (discontinued 2026-08-05) in favor of the newer CertnCentric APIs; both are modeled here honestly.
finops:
- has_sources: true
  method: generated
  name: Certn Finops
  primary_unit: ''
  service_category: Identity and Background Screening
  slug: certn-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/certn.png
layout: provider
modified: '2026-10-06'
name: Certn
nav: Providers
network: true
overview: 'Certn publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 6 APIs, including Applications API, Checks API, Packages API, and 3 more. Tagged areas include Background Checks, Identity Verification, Criminal Record Check, Screening, and Human Resources.


  The Certn catalog on APIs.io includes 1 Spectral governance ruleset.


  Certn''s developer surface includes authentication, documentation, engineering blog, and 11 more developer resources.'
plans:
- name: Certn Plans Pricing
  plan_count: 4
  slug: certn-plans-pricing
random_paper: 20
rate_limits:
- limit_count: 3
  name: Certn Rate Limits
  slug: certn-rate-limits
rules:
- authorship: generated
  effective_rule_count: 110
  extends:
  - spectral:oas
  name: Certn API Rules
  rule_count: 69
  severity_counts:
    error: 65
    hint: 0
    info: 1
    warn: 3
  slug: certn-rules
score:
  band: thin
  composite: 26.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.01
      facet: regulatory
      mean: 18.8
      score: 18.9
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 27.27
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 26.58
  coverage:
    artifact_dirs: 18
    catalog_earned: 47.5
    catalog_earned_first_party: 0.0
    catalog_gap: 67.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 6.4
    contract_governance: 13.6
    contract_quality: 36.6
    developer_ergonomics: 29.1
    discoverability: 66.1
    operational_transparency: 21.4
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - canada
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
  previous_composite: 26.6
  provenance:
    agentic_access: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 6
  regulatory:
    applies: true
    matched_via: weak_tags
    regime: Employment & Payroll
    regime_id: employment_payroll
    score: 18.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/certn/certn-2026-07-25T205011.png
security:
- kind: authentication
  name: Certn Authentication
  slug: certn-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: Certn Domain Security
  slug: certn-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Certn Vulnerability Disclosure
  slug: certn-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: certn
tags:
- Background Checks
- Identity Verification
- Criminal Record Check
- Screening
- Human Resources
- Compliance
- Trust and Safety
website: https://certn.co
---
