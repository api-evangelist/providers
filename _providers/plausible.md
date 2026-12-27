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
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 36.6
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 12
  human_in_the_loop: 0
  name: Plausible Agentic Access
  operation_count: 18
  slug: plausible-agentic-access
  summary_line: 18 operations · 12 acting
api_count: 3
apis:
- baseURL: https://plausible.io/api/v1
  baseurl_source: declared
  description: The CustomProps API from Plausible — 2 operation(s) for customprops.
  name: Plausible CustomProps API
  phrasing_intents:
  - id: listCustomProps
    intent: List custom properties
    question: What custom properties are defined for my site?
  - id: createCustomProp
    intent: Create a custom property
    question: How do I add a custom property to track user data?
  - id: deleteCustomProp
    intent: Delete a custom property
    question: How do I remove a custom property I no longer track?
  phrasing_ops: 3
  slug: plausible-customprops-api
- baseURL: https://plausible.io/api
  baseurl_source: declared
  description: Submit pageviews and custom events.
  name: Plausible Events API
  phrasing_intents:
  - id: recordEvent
    intent: Record a pageview or custom event
    question: How do I send a pageview from a server or bot?
  phrasing_ops: 1
  slug: plausible-events-api
- baseURL: https://plausible.io/api/v1
  baseurl_source: declared
  description: The Goals API from Plausible — 2 operation(s) for goals.
  name: Plausible Goals API
  phrasing_intents:
  - id: listGoals
    intent: List a site's goals
    question: What goals are set up on my site?
  - id: upsertGoal
    intent: Create or find a goal
    question: How do I add a goal that fires when a user lands on a page?
  - id: deleteGoal
    intent: Delete a goal
    question: How do I remove a goal I no longer track?
  phrasing_ops: 3
  slug: plausible-goals-api
- baseURL: https://plausible.io/api/v1
  baseurl_source: declared
  description: The Guests API from Plausible — 2 operation(s) for guests.
  name: Plausible Guests API
  phrasing_intents:
  - id: listGuests
    intent: List site guests and invitations
    question: Who has been invited to my site?
  - id: upsertGuest
    intent: Invite or manage a guest
    question: How do I invite a teammate to my site?
  - id: deleteGuest
    intent: Remove a guest or invitation
    question: How do I revoke a guest invitation?
  phrasing_ops: 3
  slug: plausible-guests-api
- baseURL: https://plausible.io/api/v2
  baseurl_source: declared
  description: Run analytics queries against site data.
  name: Plausible Query API
  phrasing_intents:
  - id: runQuery
    intent: Run a query against site analytics
    question: How do I get a site's pageviews and visits for a date range?
  phrasing_ops: 1
  slug: plausible-query-api
- baseURL: https://plausible.io/api/v1
  baseurl_source: declared
  description: The Sites API from Plausible — 2 operation(s) for sites.
  name: Plausible Sites API
  phrasing_intents:
  - id: listSites
    intent: List my Plausible sites
    question: Which websites are connected to my Plausible account?
  - id: createSite
    intent: Add a new site
    question: How do I add a new website to my account?
  - id: getSite
    intent: Get a site
    question: What timezone and tracker settings does one of my sites have?
  - id: updateSite
    intent: Update a site
    question: Can I change the domain or tracker script of an existing site?
  - id: deleteSite
    intent: Delete a site
    question: How do I remove a site from my account?
  phrasing_ops: 5
  slug: plausible-sites-api
- baseURL: https://plausible.io/api/v1
  baseurl_source: declared
  description: The Teams API from Plausible — 1 operation(s) for teams.
  name: Plausible Teams API
  phrasing_intents:
  - id: listTeams
    intent: List teams in my account
    question: Which teams exist in my Plausible account?
  phrasing_ops: 1
  slug: plausible-teams-api
- baseURL: https://plausible.io/api/v1
  baseurl_source: declared
  description: The Shared Links API from Plausible — 1 operation(s) for shared links.
  name: Plausible Shared Links API
  phrasing_intents:
  - id: upsertSharedLink
    intent: Create or find a shared link
    question: How do I create a shared link to a report?
  phrasing_ops: 1
  slug: plausible-shared-links-api
artifact_total: 31
collections:
- collection_type: open
  name: Plausible Events CustomProps API
  slug: open-plausible-customprops-api
- collection_type: open
  name: Plausible CustomProps Events API
  slug: open-plausible-events-api
- collection_type: open
  name: Plausible Events API
  slug: open-plausible-events
- collection_type: open
  name: Plausible Events CustomProps Goals API
  slug: open-plausible-goals-api
- collection_type: open
  name: Plausible Events CustomProps Guests API
  slug: open-plausible-guests-api
- collection_type: open
  name: Plausible Events CustomProps Query API
  slug: open-plausible-query-api
- collection_type: open
  name: Plausible Events CustomProps SharedLinks API
  slug: open-plausible-sharedlinks-api
- collection_type: open
  name: Plausible Events CustomProps Sites API
  slug: open-plausible-sites-api
- collection_type: open
  name: Plausible Sites API
  slug: open-plausible-sites
- collection_type: open
  name: Plausible Stats API
  slug: open-plausible-stats
- collection_type: open
  name: Plausible Events CustomProps Teams API
  slug: open-plausible-teams-api
common:
- group: other
  href: https://artifacts.apis.io/plausible/capabilities/plausible-capability-edges.yml
  title: Plausible Business Capability Map
  type: CapabilityMap
  url: capabilities/plausible-capability-edges.yml
- group: other
  href: https://artifacts.apis.io/plausible/overlays/plausible-sharedlinks-api-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/plausible-sharedlinks-api-overlay.yaml
- group: commercial
  title: AGPL-3.0
  type: License
  url: https://github.com/plausible/analytics/blob/master/LICENSE
- group: build
  href: https://artifacts.apis.io/plausible/packages/plausible-packages.yml
  title: ''
  type: Packages
  url: packages/plausible-packages.yml
- group: build
  href: https://artifacts.apis.io/plausible/packages/plausible-packages.yml
  title: ''
  type: SDKs
  url: packages/plausible-packages.yml
- group: build
  href: https://artifacts.apis.io/plausible/mcp/plausible-tool-crosswalk.yml
  title: ''
  type: ToolCrosswalk
  url: mcp/plausible-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/plausible/llms/plausible-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/plausible-llms.txt
- group: design
  href: https://artifacts.apis.io/plausible/conformance/plausible-conformance.yml
  title: ''
  type: Conformance
  url: conformance/plausible-conformance.yml
- group: auth
  title: ''
  type: Compliance
  url: https://plausible.io/compliance
- group: design
  href: https://artifacts.apis.io/plausible/errors/plausible-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/plausible-problem-types.yml
- group: design
  href: https://artifacts.apis.io/plausible/lifecycle/plausible-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/plausible-lifecycle.yml
- group: operate
  title: ''
  type: StatusPage
  url: https://plausible.io/status
- group: design
  href: https://artifacts.apis.io/plausible/conventions/plausible-conventions.yml
  title: ''
  type: Conventions
  url: conventions/plausible-conventions.yml
- group: operate
  href: https://artifacts.apis.io/plausible/changelog/plausible-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/plausible-changelog.yml
- group: design
  href: https://artifacts.apis.io/plausible/components/plausible-components.yml
  title: ''
  type: Components
  url: components/plausible-components.yml
- group: design
  href: https://artifacts.apis.io/plausible/data-model/plausible-data-model.yml
  title: ''
  type: DataModel
  url: data-model/plausible-data-model.yml
- group: start
  href: https://artifacts.apis.io/plausible/sandbox/plausible-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/plausible-sandbox.yml
- group: auth
  href: https://artifacts.apis.io/plausible/security/plausible-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/plausible-vulnerability-disclosure.yml
- group: auth
  title: ''
  type: Security
  url: https://plausible.io/vulnerability-disclosure-program
- group: agent
  href: https://artifacts.apis.io/plausible/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: commercial
  href: https://artifacts.apis.io/plausible/plans/plausible-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/plausible-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/plausible/rate-limits/plausible-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/plausible-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/plausible/finops/plausible-finops.yml
  title: ''
  type: FinOps
  url: finops/plausible-finops.yml
- group: agent
  href: https://artifacts.apis.io/plausible/mcp/plausible-mcp.yml
  title: ''
  type: X-MCPServerCandidate
  url: mcp/plausible-mcp.yml
- group: operate
  title: ''
  type: Roadmap
  url: https://plausible.io/roadmap
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/plausible
- group: build
  title: ''
  type: SourceCode
  url: https://github.com/plausible/analytics
- group: docs
  title: ''
  type: APIReference
  url: https://plausible.io/docs/stats-api
- group: start
  title: ''
  type: DeveloperPortal
  url: https://plausible.io/docs/data-access
- group: other
  title: ''
  type: Playground
  url: https://plausible.io/docs/stats-api-playground
- group: start
  title: ''
  type: Demo
  url: https://plausible.io/plausible.io
- group: commercial
  title: ''
  type: DataProcessingAgreement
  url: https://plausible.io/dpa
- group: other
  title: ''
  type: Imprint
  url: https://plausible.io/imprint
- group: company
  title: ''
  type: Bluesky
  url: https://bsky.app/profile/plausible.io
- group: company
  title: ''
  type: Mastodon
  url: https://fosstodon.org/@plausible
- group: agent
  href: https://artifacts.apis.io/plausible/agentic-access/plausible-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/plausible-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/plausible/security/plausible-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/plausible-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/plausible/authentication/plausible-authentication.yml
  title: ''
  type: Authentication
  url: authentication/plausible-authentication.yml
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/plausible-analytics
- group: company
  title: ''
  type: Website
  url: https://plausible.io
- group: docs
  title: ''
  type: Documentation
  url: https://plausible.io/docs
- group: docs
  title: ''
  type: APIDocumentation
  url: https://plausible.io/docs/stats-api
- group: start
  title: ''
  type: GettingStarted
  url: https://plausible.io/docs/add-website
- group: company
  title: ''
  type: Blog
  url: https://plausible.io/blog
- group: commercial
  title: ''
  type: Pricing
  url: https://plausible.io/pricing
- group: build
  title: ''
  type: GitHub
  url: https://github.com/plausible/analytics
- group: start
  title: ''
  type: Login
  url: https://plausible.io/login
- group: start
  title: ''
  type: Signup
  url: https://plausible.io/register
- group: operate
  title: ''
  type: Support
  url: https://plausible.io/contact
- group: other
  title: ''
  type: SelfHosted
  url: https://plausible.io/self-hosted-web-analytics
- group: operate
  title: ''
  type: ChangeLog
  url: https://github.com/plausible/analytics/releases
- group: commercial
  title: ''
  type: TermsOfService
  url: https://plausible.io/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://plausible.io/privacy
- group: other
  title: ''
  type: DataPolicy
  url: https://plausible.io/data-policy
- group: commercial
  href: https://artifacts.apis.io/plausible/terms/plausible-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/plausible-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/plausible/privacy/plausible-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/plausible-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/plausible/compliance/plausible-compliance.yml
  title: ''
  type: Attestations
  url: compliance/plausible-compliance.yml
- group: other
  href: https://artifacts.apis.io/plausible/eligibility/plausible-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/plausible-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/plausible/data-license/plausible-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/plausible-data-license.yml
created: '2026-03-26'
description: Plausible is an open source, privacy-friendly web analytics platform designed as a lightweight alternative to Google Analytics. It provides essential website traffic metrics without using cookies or collecting personal data, making it compliant with GDPR, CCPA, and other privacy regulations out of the box. It can be self-hosted or used as a cloud service.
finops:
- has_sources: true
  method: derived
  name: Plausible Finops
  primary_unit: ''
  service_category: ''
  slug: plausible-finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/plausible.png
layout: provider
modified: '2026-08-13'
name: Plausible
nav: Providers
network: true
overview: 'Plausible publishes 3 API contracts, indexed on the [APIs.io](https://apis.io/) network as 8 APIs, including CustomProps API, Events API, Goals API, and 5 more. Tagged areas include Analytics, Cookie-Free, Event Tracking, GDPR, and Goal Conversions.


  The Plausible catalog on APIs.io includes 1 Spectral governance ruleset.


  Plausible''s developer surface includes changelog, sandbox, API reference, authentication, documentation, getting-started guide, engineering blog, and 52 more developer resources.'
plans:
- name: Plausible Plans Pricing
  plan_count: 4
  slug: plausible-plans-pricing
random_paper: 1
rate_limits:
- limit_count: 3
  name: Plausible Rate Limits
  slug: plausible-rate-limits
rules:
- authorship: generated
  effective_rule_count: 99
  extends:
  - spectral:oas
  name: Plausible API Rules
  rule_count: 58
  severity_counts:
    error: 56
    hint: 0
    info: 1
    warn: 1
  slug: plausible-rules
score:
  band: strong
  composite: 66.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 3.08
      facet: regulatory
      mean: 15.1
      score: 35.6
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 63.86
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 66.23
  coverage:
    artifact_dirs: 41
    catalog_earned: 68.5
    catalog_earned_first_party: 24.0
    catalog_gap: 46.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 76.6
    contract_governance: 31.8
    contract_quality: 53.5
    developer_ergonomics: 71.5
    discoverability: 71.4
    operational_transparency: 76.2
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - estonia
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
  previous_composite: 66.2
  provenance:
    agentic_access: derived
    conformance: first-party
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 8
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    jurisdictions:
    - jurisdiction: EU
      standard: gdpr
    - jurisdiction: US
      standard: ccpa
    jurisdictions_satisfied: 2
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 35.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/plausible/plausible-2026-06-20T191759.png
security:
- kind: authentication
  name: Plausible Authentication
  slug: plausible-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: Plausible Domain Security
  slug: plausible-domain-security
  summary_line: TLSv1.3 · DMARC
- kind: vulnerability-disclosure
  name: Plausible Vulnerability Disclosure
  slug: plausible-vulnerability-disclosure
  summary_line: Hackerone · security.txt · contact published
skill_count: 4
skills:
- name: Provision a Plausible site
  slug: plausible-provision-site
  url: https://artifacts.apis.io/plausible/skills/plausible-provision-site.md
- name: Query Plausible site traffic
  slug: plausible-query-site-traffic
  url: https://artifacts.apis.io/plausible/skills/plausible-query-site-traffic.md
- name: Send server-side events to Plausible
  slug: plausible-send-server-side-events
  url: https://artifacts.apis.io/plausible/skills/plausible-send-server-side-events.md
- name: Share and embed a Plausible dashboard
  slug: plausible-share-and-embed-dashboard
  url: https://artifacts.apis.io/plausible/skills/plausible-share-and-embed-dashboard.md
slug: plausible
tags:
- Analytics
- Cookie-Free
- Event Tracking
- GDPR
- Goal Conversions
- Open Source
- Privacy
- Self-Hosted
- Site Management
- Web Analytics
website: https://plausible.io
---
