---
access_model:
  confidence: high
  label: Paid
  onboarding: unknown
  pricing: paid
  public: false
  source:
  - plans
  - authentication
  - rate-limits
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
    agentic_access: false
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: documented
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
    protected_resource_metadata: verified
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 40.3
  scored_at: '2026-12-26'
api_count: 1
apis:
- baseURL: https://{company}.namely.com/api/v1
  baseurl_source: declared
  description: The Comments API from Namely — 3 operation(s) for comments.
  name: Namely Comments API
  phrasing_intents:
  - id: GET_events-id-comments
    intent: List comments on an event
    question: What comments have been left on a company event?
  - id: POST_events-id-comments
    intent: Comment on an event
    question: How do I post a comment on a company event?
  - id: DELETE_events-eventID-comments-commentID
    intent: Delete an event comment
    question: Can I delete a comment someone left on an event?
  phrasing_ops: 3
  slug: namely-comments-api
- baseURL: https://{company}.namely.com/api/v1
  baseurl_source: declared
  description: The Company Info API from Namely — 1 operation(s) for company info.
  name: Namely Company Info API
  phrasing_intents:
  - id: GET_companies-info
    intent: Get company information
    question: What authentication methods does our company use?
  phrasing_ops: 1
  slug: namely-company-info-api
- baseURL: https://{company}.namely.com/api/v1
  baseurl_source: declared
  description: The Company Resources API from Namely — 5 operation(s) for company resources.
  name: Namely Company Resources API
  phrasing_intents:
  - id: GET_folders
    intent: List company folders
    question: What folders exist in our company's resources?
  - id: POST_folders
    intent: Create company folders
    question: How do I create a new folder for company resources?
  - id: GET_resources-id
    intent: Get a company resource
    question: How do I look up one company resource by ID?
  - id: GET_folders-id-resources
    intent: List resources in a folder
    question: Which resources are in a particular company folder?
  - id: DELETE_folders-id-resources
    intent: Delete a resource from a folder
    question: How do I remove a file from a company folder?
  - id: GET_resources
    intent: List resources not in any folder
    question: Which company resources are not in any folder?
  - id: PUT_folders-id
    intent: Rename a company folder
    question: How do I rename an existing company folder?
  - id: DELETE_folders-id
    intent: Delete a company folder
    question: How do I delete a company folder?
  phrasing_ops: 8
  slug: namely-company-resources-api
- baseURL: https://{company}.namely.com/api/v1
  baseurl_source: declared
  description: The Countries API from Namely — 2 operation(s) for countries.
  name: Namely Countries API
  phrasing_intents:
  - id: GET_countries
    intent: List all countries
    question: Which countries are supported in Namely?
  - id: GET_countries-id
    intent: Get a country and its subdivisions
    question: What subdivisions does a given country have?
  phrasing_ops: 2
  slug: namely-countries-api
- baseURL: https://{company}.namely.com/api/v1
  baseurl_source: declared
  description: The Events API from Namely — 2 operation(s) for events.
  name: Namely Events API
  phrasing_intents:
  - id: GET_events
    intent: List company social events
    question: What birthdays and anniversaries are coming up for my employees?
  - id: POST_events
    intent: Post an announcement
    question: How do I post a company-wide announcement?
  - id: GET_events-id
    intent: Get one event
    question: Who commented on a particular event?
  phrasing_ops: 3
  slug: namely-events-api
- baseURL: https://{company}.namely.com/api/v1
  baseurl_source: declared
  description: The Groups API from Namely — 3 operation(s) for groups.
  name: Namely Groups API
  phrasing_intents:
  - id: GET_groups
    intent: List all groups
    question: What groups exist in our organization?
  - id: GET_groups-id
    intent: Get a group
    question: How do I look up one group by ID?
  - id: GET_group_types
    intent: List group types
    question: What group types are available?
  phrasing_ops: 3
  slug: namely-groups-api
- baseURL: https://{company}.namely.com/api/v1
  baseurl_source: declared
  description: The Groups & Teams API from Namely — 7 operation(s) for groups & teams.
  name: Namely Groups & Teams API
  phrasing_intents:
  - id: GET_groups
    intent: List all groups
    question: What groups exist in our company, like departments and office locations?
  - id: GET_groups-id
    intent: Get a group
    question: How do I look up one group by its ID?
  - id: GET_group_types
    intent: List group types
    question: What group types exist in Namely?
  - id: GET_group_types-id
    intent: Get a group type and its linked profiles
    question: What does a single Namely group type look like, including the profiles tied to it?
  - id: GET_group_types-id-groups
    intent: List groups of a group type
    question: Which groups belong to a given group type?
  - id: GET_teams
    intent: List all teams
    question: What teams are set up in our account?
  - id: GET_teams-id
    intent: Get a team
    question: How do I look up one team by its ID?
  phrasing_ops: 7
  slug: namely-groups-teams-api
- baseURL: https://{company}.namely.com/api/v1
  baseurl_source: declared
  description: The Home Feed API from Namely — 10 operation(s) for home feed.
  name: Namely Home Feed API
  phrasing_intents:
  - id: GET_events
    intent: List feed events
    question: What birthdays and anniversaries are on the company feed?
  - id: POST_events
    intent: Post an announcement to the feed
    question: How do I post a company-wide announcement to the feed?
  - id: GET_events-id
    intent: Get a feed event
    question: Who posted a particular feed event?
  - id: DELETE_events-id
    intent: Delete a feed announcement
    question: How do I remove an announcement from the feed?
  - id: GET_events-id-comments
    intent: List comments on a feed event
    question: What comments have people left on an announcement?
  - id: GET_likes-event-event_id-recent
    intent: List who liked a feed event
    question: Who liked a particular announcement?
  - id: GET_likes-event_comment-comment-id-recent
    intent: List who liked a comment on a feed event
    question: Who liked a specific comment on an announcement?
  - id: POST_events-id-comments
    intent: Comment on a feed event
    question: How do I comment on an announcement?
  phrasing_ops: 13
  slug: namely-home-feed-api
- baseURL: https://{company}.namely.com/api/v1
  baseurl_source: declared
  description: The Job Tier API from Namely — 2 operation(s) for job tier.
  name: Namely Job Tier API
  phrasing_intents:
  - id: GET_job_tiers
    intent: List job tiers
    question: What job tiers exist in Namely?
  - id: POST_job_tiers
    intent: Create a job tier
    question: How do I create a new job tier?
  - id: GET_job_tiers-id
    intent: Get a job tier
    question: What is a particular job tier?
  - id: PUT_job_tiers-id
    intent: Rename a job tier
    question: How do I rename a job tier?
  phrasing_ops: 4
  slug: namely-job-tier-api
- baseURL: https://{company}.namely.com/api/v1
  baseurl_source: declared
  description: The Job Title API from Namely — 2 operation(s) for job title.
  name: Namely Job Title API
  phrasing_intents:
  - id: GET_job_titles
    intent: List all job titles
    question: What job titles are available in Namely?
  - id: POST_job_titles
    intent: Create a job title
    question: How do I add a new job title?
  - id: GET_job_titles-id
    intent: Get a job title
    question: What is a specific job title?
  - id: PUT_job_titles-id
    intent: Update a job title
    question: How do I change a job title's label or parent tier?
  phrasing_ops: 4
  slug: namely-job-title-api
- baseURL: https://{company}.namely.com/api/v1
  baseurl_source: declared
  description: The Jobs Info API from Namely — 4 operation(s) for jobs info.
  name: Namely Jobs Info API
  phrasing_intents:
  - id: GET_job_tiers
    intent: List all job tiers
    question: What job tiers are set up in Namely?
  - id: POST_job_tiers
    intent: Create a job tier
    question: How do I add a new job tier?
  - id: GET_job_tiers-id
    intent: Get a job tier
    question: What is the label of a particular job tier?
  - id: PUT_job_tiers-id
    intent: Rename a job tier
    question: How do I rename an existing job tier?
  - id: GET_job_titles
    intent: List all job titles
    question: Which job titles exist in Namely?
  - id: POST_job_titles
    intent: Create a job title
    question: How do I add a new job title under a job tier?
  - id: GET_job_titles-id
    intent: Get a job title
    question: What is the label and parent tier of a job title?
  - id: PUT_job_titles-id
    intent: Rename or reassign a job title
    question: How do I rename a job title?
  phrasing_ops: 8
  slug: namely-jobs-info-api
- baseURL: https://{company}.namely.com/api/v1
  baseurl_source: declared
  description: The Likes API from Namely — 1 operation(s) for likes.
  name: Namely Likes API
  phrasing_intents:
  - id: GET_likes-event-event_id-recent
    intent: List who liked an event
    question: Who liked a particular event?
  phrasing_ops: 1
  slug: namely-likes-api
- baseURL: https://{company}.namely.com/api/v1
  baseurl_source: declared
  description: The Namely System Info API from Namely — 2 operation(s) for namely system info.
  name: Namely System Info API
  phrasing_intents:
  - id: GET_countries
    intent: List countries
    question: Which countries are supported in Namely?
  - id: GET_countries-id
    intent: Get a country and its subdivisions
    question: What subdivisions does a country have?
  phrasing_ops: 2
  slug: namely-namely-system-info-api
- baseURL: https://{company}.namely.com/api/v1
  baseurl_source: declared
  description: The Notifications API from Namely — 2 operation(s) for notifications.
  name: Namely Notifications API
  phrasing_intents:
  - id: GET_notifications
    intent: List my notifications
    question: What time off, mentions and generic notifications have I received?
  - id: GET_notifications-id
    intent: List a profile's notifications
    question: How do I see the notifications for a specific employee?
  phrasing_ops: 2
  slug: namely-notifications-api
- baseURL: https://{company}.namely.com/api/v1
  baseurl_source: declared
  description: The Profile Fields API from Namely — 4 operation(s) for profile fields.
  name: Namely Profile Fields API
  phrasing_intents:
  - id: GET_profiles-fields
    intent: List profile fields
    question: What profile fields are configured for my company?
  - id: POST_profiles-fields
    intent: Create a profile field
    question: How do I add a custom field to an employee profile section?
  - id: GET_profiles-fields-id
    intent: Get a profile field
    question: What label and section is a particular profile field in?
  - id: PUT_profiles-fields-id
    intent: Update a profile field
    question: Can I move an existing profile field to a different section?
  - id: GET_profiles-fields-sections
    intent: List profile field sections
    question: Which sections contain profile fields?
  - id: GET_profiles-fields-sections-id
    intent: Get a profile field section
    question: Which profile field section is a given section ID?
  - id: PUT_profiles-fields-sections-id
    intent: Rename a profile field section
    question: Can I rename a profile field section?
  phrasing_ops: 7
  slug: namely-profile-fields-api
- baseURL: https://{company}.namely.com/api/v1
  baseurl_source: declared
  description: The Profile Fields Sections API from Namely — 2 operation(s) for profile fields sections.
  name: Namely Profile Fields Sections API
  phrasing_intents:
  - id: GET_profiles-fields-sections
    intent: List profile field sections
    question: What profile field sections are configured at my company?
  - id: GET_profiles-fields-sections-id
    intent: Get a profile field section
    question: How do I look up one profile field section by id?
  - id: PUT_profiles-fields-sections-id
    intent: Rename a profile field section
    question: Can I rename a section on employee profile forms?
  phrasing_ops: 3
  slug: namely-profile-fields-sections-api
- baseURL: https://{company}.namely.com/api/v1
  baseurl_source: declared
  description: The Profiles API from Namely — 3 operation(s) for profiles.
  name: Namely Profiles API
  phrasing_intents:
  - id: GET_profiles
    intent: List employee profiles
    question: How do I pull every employee profile from Namely?
  - id: POST_profiles
    intent: Create an employee profile as a draft
    question: How do I create a new employee profile that starts as a pending onboarding session?
  - id: GET_profiles-id
    intent: Get an employee profile
    question: How do I look up one employee's profile by ID?
  - id: PUT_profiles-id
    intent: Update an employee profile
    question: How do I change an employee's job title?
  - id: GET_profiles-me
    intent: Get my own profile
    question: How do I see the profile that owns my API token?
  phrasing_ops: 5
  slug: namely-profiles-api
- baseURL: https://{company}.namely.com/api/v1
  baseurl_source: declared
  description: The Reports API from Namely — 1 operation(s) for reports.
  name: Namely Reports API
  phrasing_intents:
  - id: GET_reports-id
    intent: Get a report's data
    question: How do I pull the latest data from a report I built in Namely?
  phrasing_ops: 1
  slug: namely-reports-api
- baseURL: https://{company}.namely.com/api/v1
  baseurl_source: declared
  description: The Teams API from Namely — 1 operation(s) for teams.
  name: Namely Teams API
  phrasing_intents:
  - id: GET_teams
    intent: List teams and team categories
    question: What teams exist in our Namely org?
  phrasing_ops: 1
  slug: namely-teams-api
artifact_total: 27
common:
- group: company
  title: ''
  type: BlogRSS
  url: https://namely.com/feed/
- group: other
  href: https://artifacts.apis.io/namely/capabilities/namely-capability-edges.yml
  title: Namely Business Capability Map
  type: CapabilityMap
  url: capabilities/namely-capability-edges.yml
- group: auth
  href: https://artifacts.apis.io/namely/security/namely-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/namely-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://namely.com/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://developers.namely.com/
- group: docs
  title: ''
  type: Documentation
  url: https://developers.namely.com/
- group: docs
  title: ''
  type: APIReference
  url: https://developers.namely.com/docs/namely-api/12dab89109ded-namely-api
- group: start
  title: ''
  type: GettingStarted
  url: https://developers.namely.com/docs/namely-api/72f9086e4f0e7-introduction
- group: auth
  href: https://artifacts.apis.io/namely/authentication/namely-authentication.yml
  title: ''
  type: Authentication
  url: authentication/namely-authentication.yml
- group: company
  title: ''
  type: Blog
  url: https://namely.com/blog/
- group: operate
  title: ''
  type: Support
  url: https://namely.com/employee-support/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/namely
- group: commercial
  title: ''
  type: Pricing
  url: https://namely.com/lp/pricing/
- group: start
  title: ''
  type: Login
  url: https://namely.com/login/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://namely.com/tos/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://namely.com/privacy/
- group: operate
  title: ''
  type: StatusPage
  url: https://status.namely.com/
- group: operate
  href: https://artifacts.apis.io/namely/changelog/namely-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/namely-changelog.yml
- group: design
  href: https://artifacts.apis.io/namely/lifecycle/namely-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/namely-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/namely/conventions/namely-conventions.yml
  title: ''
  type: Conventions
  url: conventions/namely-conventions.yml
- group: design
  href: https://artifacts.apis.io/namely/conformance/namely-conformance.yml
  title: ''
  type: Conformance
  url: conformance/namely-conformance.yml
- group: design
  href: https://artifacts.apis.io/namely/data-model/namely-data-model.yml
  title: ''
  type: DataModel
  url: data-model/namely-data-model.yml
- group: design
  href: https://artifacts.apis.io/namely/errors/namely-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/namely-problem-types.yml
- group: operate
  href: https://artifacts.apis.io/namely/rate-limits/namely-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/namely-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/namely/plans/namely-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/namely-plans-pricing.yml
- group: build
  href: https://artifacts.apis.io/namely/packages/namely-packages.yml
  title: ''
  type: Packages
  url: packages/namely-packages.yml
- group: build
  href: https://artifacts.apis.io/namely/packages/namely-packages.yml
  title: ''
  type: SDKs
  url: packages/namely-packages.yml
- group: start
  href: https://artifacts.apis.io/namely/sandbox/namely-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/namely-sandbox.yml
- group: agent
  href: https://artifacts.apis.io/namely/mcp/namely-mcp.yml
  title: ''
  type: X-MCPServerCandidate
  url: mcp/namely-mcp.yml
- group: agent
  href: https://artifacts.apis.io/namely/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: other
  href: https://artifacts.apis.io/namely/overlays/namely-api-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/namely-api-overlay.yaml
- group: agent
  title: ''
  type: LLMsTxt
  url: https://namely.com/llms.txt
- group: agent
  href: https://artifacts.apis.io/namely/llms/namely-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/namely-llms.txt
- group: commercial
  href: https://artifacts.apis.io/namely/terms/namely-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/namely-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/namely/privacy/namely-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/namely-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/namely/eligibility/namely-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/namely-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/namely/ai-preferences/namely-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/namely-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/namely/data-license/namely-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/namely-data-license.yml
created: '2026-08-26'
description: Namely is a mid-market Human Capital Management (HCM) platform combining HR, payroll, onboarding, benefits administration, time and attendance, performance management and applicant tracking, delivered as a multi-tenant SaaS on customer subdomains. It publishes a public developer portal on Stoplight carrying a Swagger 2.0 contract for its REST API v1 (39 paths, 54 operations, 95 schemas) covering employee profiles, the tenant-specific profile field schema, groups and teams, job titles and tiers, company resources, the social home feed, notifications and reports. Alongside the REST API, Namely runs a SCIM 2.0 provisioning surface acting as the source of record for identity providers such as Okta, and supports SAML 2.0 single sign-on as a service provider. Authentication is either a 3-legged OAuth 2.0 authorization code grant for partner integrations or a Personal Access Token for a customer's own integrations, both minted inside the customer's own tenant. Namely merged into the
  combined Vensure Employer Solutions / PrismHR organisation in September 2022.
finops:
- has_sources: true
  method: derived
  name: Namely Finops
  primary_unit: employee
  service_category: ''
  slug: namely-finops
  template: false
image: https://namely.com/wp-content/uploads/2023/11/Namely.svg
layout: provider
modified: '2026-10-06'
name: Namely
nav: Providers
network: true
overview: 'Namely publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 19 APIs, including Comments API, Company Info API, Company Resources API, and 16 more. Tagged areas include Human Resources, HCM, Payroll, Employee Data, and Onboarding.


  The Namely catalog on APIs.io includes 1 Spectral governance ruleset.


  Namely''s developer surface includes documentation, API reference, getting-started guide, authentication, engineering blog, support, pricing, and 31 more developer resources.'
plans:
- name: Namely Plans Pricing
  plan_count: 4
  slug: namely-plans-pricing
random_paper: 6
rate_limits:
- limit_count: 1
  name: Namely Rate Limits
  slug: namely-rate-limits
rules:
- authorship: generated
  effective_rule_count: 89
  extends:
  - spectral:oas
  name: Namely API Rules
  rule_count: 48
  severity_counts:
    error: 35
    hint: 0
    info: 2
    warn: 11
  slug: namely-rules
score:
  band: strong
  composite: 61.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.26
      facet: regulatory
      mean: 18.8
      score: 27.2
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 60.8
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 61.35
  coverage:
    artifact_dirs: 37
    catalog_earned: 64.5
    catalog_earned_first_party: 20.0
    catalog_gap: 50.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 83.0
    contract_governance: 31.8
    contract_quality: 47.8
    developer_ergonomics: 71.5
    discoverability: 73.2
    operational_transparency: 52.4
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-states
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
  previous_composite: 61.4
  provenance:
    conformance: first-party
    contracts:
      callable: 0.0
      derived: 0
      marker_coverage: 0.0
      total: 19
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Employment & Payroll
    regime_id: employment_payroll
    score: 27.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/namely/namely-2026-09-02T150721.png
security:
- kind: authentication
  name: Namely Authentication
  slug: namely-authentication
  summary_line: 3 schemes
- kind: domain-security
  name: Namely Domain Security
  slug: namely-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 2
skills:
- name: namely-employee-directory-sync
  slug: namely-employee-directory-sync
  url: https://artifacts.apis.io/namely/skills/namely-employee-directory-sync.md
- name: namely-profile-schema-management
  slug: namely-profile-schema-management
  url: https://artifacts.apis.io/namely/skills/namely-profile-schema-management.md
slug: namely
tags:
- Human Resources
- HCM
- Payroll
- Employee Data
- Onboarding
- Benefits
- Applicant Tracking
- Performance Management
- SCIM
- SSO
- Identity Provisioning
- Workforce Management
- Identity Federation
- Employee Benefits
website: https://namely.com/
---
