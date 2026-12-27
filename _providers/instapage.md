---
access_model:
  confidence: high
  label: Self-serve signup, 14-day free trial, API included on every paid plan with a tiered daily call quota
  onboarding: self-serve
  pricing: paid
  public: false
  source:
  - https://instapage.com/plans
  - https://devdocs.instapage.com/
  trial: true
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
    pagination_ratio: partial
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: verified
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 30.0
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 21
  human_in_the_loop: 0
  name: Instapage Agentic Access
  operation_count: 39
  slug: instapage-agentic-access
  summary_line: 39 operations · 21 acting
api_count: 11
apis:
- baseURL: https://api.instapage.com/v1
  baseurl_source: declared
  description: Create, read, rename and delete Instapage workspaces — the top-level tenant container that holds a customer's landing pages, integrations, domains and assets.
  name: Instapage Workspaces API
  phrasing_intents:
  - id: listWorkspaces
    intent: List workspaces
    question: Which workspaces does my API token have access to?
  - id: createWorkspace
    intent: Create a workspace
    question: How do I create a new workspace for my account?
  - id: getWorkspace
    intent: Get a workspace
    question: What are the details of a specific workspace?
  - id: renameWorkspace
    intent: Rename a workspace
    question: How do I rename an existing workspace?
  - id: deleteWorkspace
    intent: Delete a workspace
    question: How do I delete a workspace?
  phrasing_ops: 5
  slug: instapage-workspaces-api
- baseURL: https://api.instapage.com/v1
  baseurl_source: declared
  description: Bulk visit, conversion and lead statistics for pages and experiences.
  name: Instapage Analytics API
  phrasing_intents:
  - id: getAnalytics
    intent: Get page analytics for a workspace
    question: How do I pull page views and conversions for a workspace over a date range?
  phrasing_ops: 1
  slug: instapage-analytics-api
- baseURL: https://api.instapage.com/v1
  baseurl_source: declared
  description: Image asset folders and images inside a workspace.
  name: Instapage Assets API
  phrasing_intents:
  - id: listImageFolders
    intent: List image folders in a workspace
    question: Which image folders exist in my workspace?
  - id: listImagesInFolder
    intent: List images in an image folder
    question: What images are in a particular image folder?
  - id: uploadImage
    intent: Upload an image to an image folder
    question: How do I upload a new image to an image folder?
  phrasing_ops: 3
  slug: instapage-assets-api
- baseURL: https://api.instapage.com/v1
  baseurl_source: declared
  description: Collections are groups of pages sharing one template with placeholder-driven content, plus the individual collection pages inside them.
  name: Instapage Collections API
  phrasing_intents:
  - id: listCollections
    intent: List a workspace's collections
    question: Which landing page collections exist in my workspace?
  - id: getCollection
    intent: Get one collection
    question: How do I look up a single collection by its ID?
  - id: listCollectionPages
    intent: List pages in a collection
    question: Which pages are in a particular collection?
  - id: createCollectionPage
    intent: Add a page to a collection
    question: How do I add a new page to an existing collection?
  - id: publishCollectionPage
    intent: Publish a collection page
    question: How do I make a collection page live for visitors?
  - id: unpublishCollectionPage
    intent: Take a collection page offline
    question: How do I take a collection page offline without deleting it?
  - id: deleteCollectionPage
    intent: Delete a collection page
    question: How do I permanently remove a page from a collection?
  phrasing_ops: 7
  slug: instapage-collections-api
- baseURL: https://api.instapage.com/v1
  baseurl_source: declared
  description: Custom domains connected to a workspace.
  name: Instapage Domains API
  phrasing_intents:
  - id: listDomains
    intent: List custom domains for a workspace
    question: Which custom domains are connected to my workspace?
  phrasing_ops: 1
  slug: instapage-domains-api
- baseURL: https://api.instapage.com/v1
  baseurl_source: declared
  description: A/B and AI experiments running against landing pages.
  name: Instapage Experiments API
  phrasing_intents:
  - id: listExperiments
    intent: List experiments in a workspace
    question: Which A/B experiments are running in my workspace?
  phrasing_ops: 1
  slug: instapage-experiments-api
- baseURL: https://api.instapage.com/v1
  baseurl_source: declared
  description: Retrieve and delete the lead data captured by landing page forms.
  name: Instapage Form Submissions API
  phrasing_intents:
  - id: retrieveFormSubmissions
    intent: Get form submissions from pages
    question: How do I pull form submissions from specific landing pages?
  - id: deleteFormSubmissions
    intent: Delete form submissions
    question: How do I permanently delete form submissions?
  phrasing_ops: 2
  slug: instapage-form-submissions-api
- baseURL: https://api.instapage.com/v1
  baseurl_source: declared
  description: Groups (folders) organise landing pages inside a workspace.
  name: Instapage Groups API
  phrasing_intents:
  - id: listGroups
    intent: List folders in a workspace
    question: What folders exist in my workspace?
  - id: createGroup
    intent: Create a folder in a workspace
    question: How do I create a new folder to organize pages?
  - id: updateGroup
    intent: Rename a folder
    question: Can I rename an existing folder?
  - id: deleteGroup
    intent: Delete an empty folder
    question: How do I delete a folder I no longer need?
  phrasing_ops: 4
  slug: instapage-groups-api
- baseURL: https://api.instapage.com/v1
  baseurl_source: declared
  description: Create, retrieve, update, publish, export and delete Instapage landing pages.
  name: Instapage Pages API
  phrasing_intents:
  - id: listPages
    intent: List pages in a workspace
    question: Which landing pages exist in my workspace?
  - id: getPage
    intent: Get a page's details
    question: What are the details of one page in my workspace?
  - id: updatePage
    intent: Move a page between groups
    question: Can I move a page into a different group?
  - id: deletePage
    intent: Delete a page
    question: How do I delete a page from my workspace?
  - id: publishPage
    intent: Publish a page
    question: How do I publish a landing page so it goes live?
  - id: updatePublishedPageUrl
    intent: Change a published page's URL
    question: Can I change the URL of a page that is already published?
  - id: unpublishPage
    intent: Unpublish a page
    question: Can I take a published page offline again?
  - id: searchPages
    intent: Search pages across workspaces
    question: Can I find a page by its title across all my workspaces?
  phrasing_ops: 10
  slug: instapage-pages-api
- baseURL: https://api.instapage.com/v1
  baseurl_source: declared
  description: Personalized experiences attached to a landing page.
  name: Instapage Personalizations API
  phrasing_intents:
  - id: listPersonalizations
    intent: List a page's personalized experiences
    question: What personalized experiences are set up on a landing page?
  phrasing_ops: 1
  slug: instapage-personalizations-api
- baseURL: https://api.instapage.com/v1
  baseurl_source: declared
  description: Manage the people who have access to a workspace and their access levels.
  name: Instapage Team Members API
  phrasing_intents:
  - id: listTeamMembers
    intent: List team members in a workspace
    question: Who are the team members of a workspace?
  - id: inviteTeamMembers
    intent: Invite new team members to a workspace
    question: How do I invite new people to a workspace?
  - id: updateTeamMembers
    intent: Change roles of existing team members
    question: How do I change the roles of team members already in a workspace?
  - id: removeTeamMembers
    intent: Remove team members from a workspace
    question: How do I remove people from a workspace?
  phrasing_ops: 4
  slug: instapage-team-members-api
artifact_total: 37
collections:
- collection_type: open
  name: Instapage Analytics API
  slug: open-instapage-analytics
- collection_type: open
  name: Instapage Assets API
  slug: open-instapage-assets
- collection_type: open
  name: Instapage Collections API
  slug: open-instapage-collections
- collection_type: open
  name: Instapage Domains API
  slug: open-instapage-domains
- collection_type: open
  name: Instapage Experiments API
  slug: open-instapage-experiments
- collection_type: open
  name: Instapage Form Submissions API
  slug: open-instapage-form-submissions
- collection_type: open
  name: Instapage Groups API
  slug: open-instapage-groups
- collection_type: open
  name: Instapage Pages API
  slug: open-instapage-pages
- collection_type: open
  name: Instapage Personalizations API
  slug: open-instapage-personalizations
- collection_type: open
  name: Instapage Team Members API
  slug: open-instapage-team-members
- collection_type: open
  name: Instapage Workspaces API
  slug: open-instapage-workspaces-api
- collection_type: open
  name: Instapage API
  slug: open-instapage
common:
- group: other
  href: https://artifacts.apis.io/instapage/overlays/instapage-team-members-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/instapage-team-members-overlay.yaml
- group: other
  href: https://artifacts.apis.io/instapage/overlays/instapage-pages-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/instapage-pages-overlay.yaml
- group: other
  href: https://artifacts.apis.io/instapage/overlays/instapage-groups-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/instapage-groups-overlay.yaml
- group: other
  href: https://artifacts.apis.io/instapage/overlays/instapage-personalizations-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/instapage-personalizations-overlay.yaml
- group: other
  href: https://artifacts.apis.io/instapage/overlays/instapage-collections-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/instapage-collections-overlay.yaml
- group: other
  href: https://artifacts.apis.io/instapage/overlays/instapage-experiments-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/instapage-experiments-overlay.yaml
- group: other
  href: https://artifacts.apis.io/instapage/overlays/instapage-analytics-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/instapage-analytics-overlay.yaml
- group: other
  href: https://artifacts.apis.io/instapage/overlays/instapage-form-submissions-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/instapage-form-submissions-overlay.yaml
- group: other
  href: https://artifacts.apis.io/instapage/overlays/instapage-domains-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/instapage-domains-overlay.yaml
- group: other
  href: https://artifacts.apis.io/instapage/overlays/instapage-assets-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/instapage-assets-overlay.yaml
- group: agent
  href: https://artifacts.apis.io/instapage/agentic-access/instapage-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/instapage-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/instapage/security/instapage-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/instapage-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/instapage/security/instapage-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/instapage-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/instapage/authentication/instapage-authentication.yml
  title: ''
  type: Authentication
  url: authentication/instapage-authentication.yml
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/Instapage
- group: company
  title: ''
  type: Website
  url: https://instapage.com
- group: docs
  title: ''
  type: Documentation
  url: https://devdocs.instapage.com/
- group: commercial
  title: ''
  type: Pricing
  url: https://instapage.com/pricing
- group: start
  title: ''
  type: Signup
  url: https://app.instapage.com/auth/signup
- group: company
  title: ''
  type: Blog
  url: https://instapage.com/blog
- group: operate
  title: ''
  type: Help Center
  url: https://help.instapage.com
- group: other
  title: ''
  type: API Overview
  url: https://instapage.com/api
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/instapage
- group: build
  href: https://artifacts.apis.io/instapage/packages/instapage-packages.yml
  title: ''
  type: Packages
  url: packages/instapage-packages.yml
- group: agent
  href: https://artifacts.apis.io/instapage/llms/instapage-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/instapage-llms.txt
- group: design
  href: https://artifacts.apis.io/instapage/conventions/instapage-conventions.yml
  title: ''
  type: Conventions
  url: conventions/instapage-conventions.yml
- group: design
  href: https://artifacts.apis.io/instapage/errors/instapage-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/instapage-problem-types.yml
- group: design
  href: https://artifacts.apis.io/instapage/lifecycle/instapage-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/instapage-lifecycle.yml
- group: operate
  href: https://artifacts.apis.io/instapage/changelog/instapage-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/instapage-changelog.yml
- group: design
  href: https://artifacts.apis.io/instapage/data-model/instapage-data-model.yml
  title: ''
  type: DataModel
  url: data-model/instapage-data-model.yml
- group: design
  href: https://artifacts.apis.io/instapage/conformance/instapage-conformance.yml
  title: ''
  type: Conformance
  url: conformance/instapage-conformance.yml
- group: commercial
  href: https://artifacts.apis.io/instapage/plans/instapage-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/instapage-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/instapage/rate-limits/instapage-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/instapage-rate-limits.yml
- group: agent
  href: https://artifacts.apis.io/instapage/skills/_index.yml
  title: Instapage Agent Skills
  type: AgentSkill
  url: skills/_index.yml
- group: auth
  href: https://artifacts.apis.io/instapage/security/instapage-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/instapage-vulnerability-disclosure.yml
- group: operate
  title: ''
  type: StatusPage
  url: https://status.instapage.com/
- group: auth
  title: ''
  type: Security
  url: https://policies.airslate.com/bug-bounty-program
- group: auth
  title: ''
  type: Compliance
  url: https://instapage.com/security
- group: start
  title: ''
  type: DeveloperPortal
  url: https://devdocs.instapage.com/
- group: docs
  title: ''
  type: APIReference
  url: https://devdocs.instapage.com/
- group: start
  title: ''
  type: GettingStarted
  url: https://devdocs.instapage.com/#getting-started
- group: operate
  title: ''
  type: Support
  url: https://help.instapage.com/hc/en-us
- group: commercial
  title: ''
  type: TermsOfService
  url: https://instapage.com/terms-of-service
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://instapage.com/privacy-policy
- group: start
  title: ''
  type: SignUp
  url: https://app.instapage.com/auth/signup
- group: start
  title: ''
  type: Login
  url: https://app.instapage.com/auth/login/
- group: commercial
  href: https://artifacts.apis.io/instapage/terms/instapage-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/instapage-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/instapage/privacy/instapage-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/instapage-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/instapage/compliance/instapage-compliance.yml
  title: ''
  type: Attestations
  url: compliance/instapage-compliance.yml
- group: other
  href: https://artifacts.apis.io/instapage/eligibility/instapage-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/instapage-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/instapage/ai-preferences/instapage-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/instapage-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/instapage/data-license/instapage-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/instapage-data-license.yml
created: '2026-05-11'
description: Instapage is a landing page and post-click optimization platform that lets marketers build, personalize, A/B test, and analyze landing pages used in paid advertising and conversion campaigns. The platform includes a drag and drop builder, AdMap for ad-to-page connection, heatmaps, experiments, and AI-powered content generation, and integrates with major ad platforms, CRMs, and marketing automation tools. Instapage's REST API provides programmatic access to landing pages, leads, accounts, and team members using a Personal API Token for authentication.
finops:
- has_sources: true
  method: derived
  name: Instapage Finops
  primary_unit: ''
  service_category: ''
  slug: instapage-finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/instapage.png
layout: provider
modified: '2026-08-13'
name: Instapage
nav: Providers
network: true
overview: 'Instapage publishes 11 API contracts indexed on the [APIs.io](https://apis.io/) network, including Workspaces API, Analytics API, Assets API, and 8 more. Tagged areas include Landing Pages, Conversion Optimization, Marketing, A/B Testing, and Post-Click Optimization.


  The Instapage catalog on APIs.io includes 1 Spectral governance ruleset.


  Instapage''s developer surface includes authentication, documentation, pricing, signup flow, engineering blog, changelog, API reference, and 45 more developer resources.'
plans:
- name: Instapage Plans Pricing
  plan_count: 3
  slug: instapage-plans-pricing
random_paper: 36
rate_limits:
- limit_count: 2
  name: Instapage Rate Limits
  slug: instapage-rate-limits
rules:
- authorship: generated
  effective_rule_count: 116
  extends:
  - spectral:oas
  name: Instapage API Rules
  rule_count: 75
  severity_counts:
    error: 66
    hint: 0
    info: 1
    warn: 8
  slug: instapage-rules
score:
  band: developing
  composite: 44.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.43
      facet: regulatory
      mean: 15.1
      score: 24.6
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 43.64
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 44.36
  coverage:
    artifact_dirs: 38
    catalog_earned: 64.5
    catalog_earned_first_party: 20.0
    catalog_gap: 50.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 61.7
    contract_governance: 18.2
    contract_quality: 19.9
    developer_ergonomics: 49.4
    discoverability: 71.4
    operational_transparency: 54.8
  previous_composite: 44.4
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 11
      marker_coverage: 100.0
      total: 11
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 24.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/instapage/instapage-2026-06-20T183418.png
security:
- kind: authentication
  name: Instapage Authentication
  slug: instapage-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: Instapage Domain Security
  slug: instapage-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Instapage Vulnerability Disclosure
  slug: instapage-vulnerability-disclosure
  summary_line: Hackerone · contact published
- kind: trust-center
  name: Instapage Trust Center
  slug: instapage-trust-center
  summary_line: SOC 2, ISO 27001, GDPR, CCPA/CPRA
skill_count: 5
skills:
- name: Export Instapage form submissions (leads)
  slug: instapage-export-leads
  url: https://artifacts.apis.io/instapage/skills/instapage-export-leads.md
- name: Launch an Instapage landing page
  slug: instapage-launch-a-landing-page
  url: https://artifacts.apis.io/instapage/skills/instapage-launch-a-landing-page.md
- name: Manage Instapage workspace access
  slug: instapage-manage-workspace-access
  url: https://artifacts.apis.io/instapage/skills/instapage-manage-workspace-access.md
- name: Publish an Instapage collection page
  slug: instapage-publish-a-collection-page
  url: https://artifacts.apis.io/instapage/skills/instapage-publish-a-collection-page.md
- name: Report on Instapage page performance
  slug: instapage-report-on-page-performance
  url: https://artifacts.apis.io/instapage/skills/instapage-report-on-page-performance.md
slug: instapage
tags:
- Landing Pages
- Conversion Optimization
- Marketing
- A/B Testing
- Post-Click Optimization
- Lead Generation
website: https://instapage.com
---
