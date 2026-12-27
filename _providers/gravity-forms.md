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
    agent_skills: partial
    agentic_access: derived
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
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 20.5
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 9
  human_in_the_loop: 0
  name: Gravity Forms Agentic Access
  operation_count: 16
  slug: gravity-forms-agentic-access
  summary_line: 16 operations · 9 acting
api_count: 1
apis:
- description: WordPress-hosted REST API for managing Gravity Forms forms, entries, feeds, fields, notifications, submissions, and results. Uses Basic Auth or OAuth 1.0a with consumer keys generated in the Gravity F
  name: Gravity Forms REST API v2
  slug: rest-api-v2
- baseURL: https://your-wordpress-site.example/wp-json/gf/v2
  baseurl_source: declared
  description: The Entries API from Gravity Forms — 2 operation(s) for entries.
  name: Gravity Forms Entries API
  phrasing_intents:
  - id: listEntries
    intent: List Gravity Forms entries
    question: Where are all the submissions from a Gravity Forms form?
  - id: createEntry
    intent: Submit a form entry
    question: How do I submit a form submission programmatically?
  - id: getEntry
    intent: Get a form entry
    question: How do I fetch one entry by its ID?
  - id: updateEntry
    intent: Update a form entry
    question: How do I edit an existing form entry?
  - id: deleteEntry
    intent: Delete a form entry
    question: How do I delete an entry from a Gravity Forms form?
  phrasing_ops: 5
  slug: gravity-forms-entries-api
- baseURL: https://your-wordpress-site.example/wp-json/gf/v2
  baseurl_source: declared
  description: The Feeds API from Gravity Forms — 1 operation(s) for feeds.
  name: Gravity Forms Feeds API
  phrasing_intents:
  - id: listFeeds
    intent: List form feeds
    question: Which feeds are configured on my Gravity Forms forms?
  - id: createFeed
    intent: Create a form feed
    question: How do I add a new feed to a Gravity Forms form?
  phrasing_ops: 2
  slug: gravity-forms-feeds-api
- baseURL: https://your-wordpress-site.example/wp-json/gf/v2
  baseurl_source: declared
  description: The Forms API from Gravity Forms — 4 operation(s) for forms.
  name: Gravity Forms API
  phrasing_intents:
  - id: listForms
    intent: List forms
    question: Which forms are set up on my Gravity site?
  - id: createForm
    intent: Create a form
    question: How do I create a new form through the API?
  - id: getForm
    intent: Get a form
    question: How do I fetch one form's settings and fields?
  - id: updateForm
    intent: Update a form
    question: Can I change an existing form's settings?
  - id: deleteForm
    intent: Delete a form
    question: How do I delete a form?
  - id: submitForm
    intent: Submit form data
    question: How do I submit data to a form?
  - id: validateForm
    intent: Validate a form submission
    question: Can I check a form submission for errors before saving it?
  phrasing_ops: 7
  slug: gravity-forms-forms-api
- baseURL: https://your-wordpress-site.example/wp-json/gf/v2
  baseurl_source: declared
  description: The Notifications API from Gravity Forms — 1 operation(s) for notifications.
  name: Gravity Forms Notifications API
  phrasing_intents:
  - id: sendNotifications
    intent: Send form notifications
    question: How do I trigger a form notification to send to a user?
  phrasing_ops: 1
  slug: gravity-forms-notifications-api
- baseURL: https://your-wordpress-site.example/wp-json/gf/v2
  baseurl_source: declared
  description: The Results API from Gravity Forms — 1 operation(s) for results.
  name: Gravity Forms Results API
  phrasing_intents:
  - id: getResults
    intent: Get form results
    question: How do I pull the results of a Gravity Forms form?
  phrasing_ops: 1
  slug: gravity-forms-results-api
artifact_total: 18
collections:
- collection_type: open
  name: Gravity Forms REST API v2 Entries API
  slug: open-gravity-forms-entries-api
- collection_type: open
  name: Gravity Forms REST API v2 Entries Feeds API
  slug: open-gravity-forms-feeds-api
- collection_type: open
  name: Gravity REST API v2 Entries Forms API
  slug: open-gravity-forms-forms-api
- collection_type: open
  name: Gravity Forms REST API v2 Entries Notifications API
  slug: open-gravity-forms-notifications-api
- collection_type: open
  name: Gravity Forms REST API v2 Entries Results API
  slug: open-gravity-forms-results-api
- collection_type: open
  name: Gravity Forms REST API v2
  slug: open-gravity-forms
common:
- group: agent
  href: https://artifacts.apis.io/gravity-forms/agentic-access/gravity-forms-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/gravity-forms-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/gravity-forms/security/gravity-forms-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/gravity-forms-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/gravity-forms/security/gravity-forms-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/gravity-forms-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/gravity-forms/security/gravity-forms-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/gravity-forms-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/gravity-forms/authentication/gravity-forms-authentication.yml
  title: ''
  type: Authentication
  url: authentication/gravity-forms-authentication.yml
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/gravityforms
- group: company
  title: ''
  type: Website
  url: https://www.gravityforms.com
- group: docs
  title: ''
  type: Documentation
  url: https://docs.gravityforms.com
- group: docs
  title: ''
  type: API Documentation
  url: https://docs.gravityforms.com/rest-api-v2/
- group: commercial
  title: ''
  type: Pricing
  url: https://www.gravityforms.com/pricing/
- group: start
  title: ''
  type: Signup
  url: https://www.gravityforms.com/pricing/
- group: start
  title: ''
  type: Login
  url: https://www.gravityforms.com/my-account/
- group: operate
  title: ''
  type: Support
  url: https://www.gravityforms.com/support/
- group: company
  title: ''
  type: Blog
  url: https://www.gravityforms.com/blog/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/gravityforms
- group: docs
  title: MCP Documentation
  type: MCPDocumentation
  url: https://docs.gravityforms.com/connecting-to-the-mcp-server/
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/gravityforms/gravityskills
created: '2026-05-11'
description: Gravity Forms is a premium WordPress form plugin used to build advanced forms, surveys, quizzes, payment forms, and workflow applications on WordPress sites. The plugin provides drag-and-drop form building, conditional logic, add-on integrations with CRMs and marketing platforms, and entry management. The Gravity Forms REST API v2 exposes forms, entries, feeds, notifications, and submissions over HTTP using Basic Auth or OAuth 1.0a authentication scoped to API keys.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/gravity-forms.png
layout: provider
modified: '2026-09-16'
name: Gravity Forms
nav: Providers
network: true
overview: 'Gravity Forms publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 6 APIs, including Entries API, Feeds API, and 4 more. Tagged areas include WordPress, Forms, Form Builder, Surveys, and Workflows.


  The Gravity Forms catalog on APIs.io includes 1 Spectral governance ruleset.


  Gravity Forms'' developer surface includes authentication, documentation, pricing, signup flow, support, engineering blog, and 11 more developer resources.'
random_paper: 10
rules:
- authorship: generated
  effective_rule_count: 87
  extends:
  - spectral:oas
  name: Gravity Forms API Rules
  rule_count: 46
  severity_counts:
    error: 44
    hint: 0
    info: 1
    warn: 1
  slug: gravity-forms-rules
score:
  band: thin
  composite: 37.1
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
    base: 36.37
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 37.09
  coverage:
    artifact_dirs: 14
    catalog_earned: 41.5
    catalog_earned_first_party: 0.0
    catalog_gap: 73.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 25.5
    contract_governance: 13.6
    contract_quality: 51.7
    developer_ergonomics: 41.2
    discoverability: 66.1
    operational_transparency: 14.3
  previous_composite: 37.1
  provenance:
    agentic_access: derived
    contracts:
      callable: 0.0
      derived: 0
      marker_coverage: 0.0
      total: 5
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
screenshot: https://apis.io/screenshots/gravity-forms/gravity-forms-2026-06-20T182350.png
security:
- kind: authentication
  name: Gravity Forms Authentication
  slug: gravity-forms-authentication
  summary_line: apiKey/http · 2 schemes
- kind: domain-security
  name: Gravity Forms Domain Security
  slug: gravity-forms-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Gravity Forms Vulnerability Disclosure
  slug: gravity-forms-vulnerability-disclosure
  summary_line: no policy recorded
- kind: trust-center
  name: Gravity Forms Trust Center
  slug: gravity-forms-trust-center
  summary_line: HIPAA, GDPR
slug: gravity-forms
tags:
- WordPress
- Forms
- Form Builder
- Surveys
- Workflows
- Plugins
website: https://www.gravityforms.com
---
