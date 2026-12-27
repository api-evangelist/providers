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
  band: agent-ready
  band_gated_from: agent-native
  dimensions:
    agent_card: false
    agent_skills: verified
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: false
    event_surface_described: documented
    idempotency: false
    markdown_negotiation: true
    mcp_registry_listing: na
    mcp_server: verified
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: derived
    ratelimit_headers_declared: na
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 49.1
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 14
  human_in_the_loop: 0
  name: Tally Agentic Access
  operation_count: 26
  slug: tally-agentic-access
  summary_line: 26 operations · 14 acting
api_count: 1
apis:
- description: REST API for managing forms and fetching/deleting submissions. Bearer token auth using API keys created from the workspace dashboard. Free on every Tally plan including the Free tier.
  name: Tally REST API
  slug: rest
- description: JavaScript embed library exposing Tally.openPopup, Tally.closePopup, Tally.loadEmbeds and event listeners for form load, page view, submission and popup close.
  name: Tally Embed JS
  slug: embed
- baseURL: https://api.tally.so
  baseurl_source: declared
  description: The Forms API from Tally — 3 operation(s) for forms.
  name: Tally Forms API
  phrasing_intents:
  - id: listForms
    intent: List forms
    question: Which forms exist in my workspace?
  - id: createForm
    intent: Create a form
    question: How do I create a new form?
  - id: getForm
    intent: Fetch a form
    question: How do I view the settings and blocks of one form?
  - id: updateForm
    intent: Update a form's settings or blocks
    question: How do I change the settings of an existing form?
  - id: deleteForm
    intent: Delete a form
    question: How do I delete a form?
  - id: listFormQuestions
    intent: List questions in a form
    question: What questions are in a given form?
  phrasing_ops: 6
  slug: tally-forms-api
- baseURL: https://api.tally.so
  baseurl_source: declared
  description: The Organization API from Tally — 4 operation(s) for organization.
  name: Tally Organization API
  phrasing_intents:
  - id: listOrganizationUsers
    intent: List organization users
    question: Who are the members of my organization?
  - id: removeOrganizationUser
    intent: Remove an organization user
    question: How do I remove someone from my organization?
  - id: listInvites
    intent: List organization invites
    question: Which invites have been sent to our organization?
  - id: createInvite
    intent: Send an organization invite
    question: How do I invite someone to join my organization?
  - id: cancelInvite
    intent: Cancel an organization invite
    question: How do I withdraw an invite I sent?
  phrasing_ops: 5
  slug: tally-organization-api
- baseURL: https://api.tally.so
  baseurl_source: declared
  description: The Submissions API from Tally — 2 operation(s) for submissions.
  name: Tally Submissions API
  phrasing_intents:
  - id: listSubmissions
    intent: List a form's submissions
    question: What answers have been submitted to my form?
  - id: getSubmission
    intent: Fetch one form submission
    question: Can I see a single submission to my form?
  - id: deleteSubmission
    intent: Delete a form submission
    question: Can I delete a single submission from my form?
  phrasing_ops: 3
  slug: tally-submissions-api
- baseURL: https://api.tally.so
  baseurl_source: declared
  description: The Users API from Tally — 1 operation(s) for users.
  name: Tally Users API
  phrasing_intents:
  - id: getCurrentUser
    intent: Get the current user
    question: Which user is my API key authenticated as?
  phrasing_ops: 1
  slug: tally-users-api
- baseURL: https://api.tally.so
  baseurl_source: declared
  description: The Webhooks API from Tally — 4 operation(s) for webhooks.
  name: Tally Webhooks API
  phrasing_intents:
  - id: listWebhooks
    intent: List webhooks
    question: Which webhooks are set up on my workspace?
  - id: createWebhook
    intent: Create a webhook
    question: How do I send form submission data to my own server?
  - id: updateWebhook
    intent: Update a webhook
    question: Can I change the URL of an existing webhook?
  - id: deleteWebhook
    intent: Delete a webhook
    question: How do I remove a webhook I no longer need?
  - id: listWebhookEvents
    intent: List events sent to a webhook
    question: Which events has a webhook already sent?
  - id: retryWebhookEvent
    intent: Retry a webhook event
    question: A webhook event failed to deliver, can I send it again?
  phrasing_ops: 6
  slug: tally-webhooks-api
- baseURL: https://api.tally.so
  baseurl_source: declared
  description: The Workspaces API from Tally — 2 operation(s) for workspaces.
  name: Tally Workspaces API
  phrasing_intents:
  - id: listWorkspaces
    intent: List workspaces
    question: Which workspaces do I have access to?
  - id: createWorkspace
    intent: Create a workspace
    question: How do I create a new workspace?
  - id: getWorkspace
    intent: Fetch a workspace
    question: What are the details of one workspace?
  - id: updateWorkspace
    intent: Update a workspace
    question: How do I rename or change a workspace?
  - id: deleteWorkspace
    intent: Delete a workspace
    question: How do I delete a workspace?
  phrasing_ops: 5
  slug: tally-workspaces-api
artifact_total: 23
collections:
- collection_type: open
  name: Tally REST Forms API
  slug: open-tally-forms-api
- collection_type: open
  name: Tally REST Forms Organization API
  slug: open-tally-organization-api
- collection_type: open
  name: Tally REST Forms Submissions API
  slug: open-tally-submissions-api
- collection_type: open
  name: Tally REST Forms Users API
  slug: open-tally-users-api
- collection_type: open
  name: Tally REST Forms Webhooks API
  slug: open-tally-webhooks-api
- collection_type: open
  name: Tally REST Forms Workspaces API
  slug: open-tally-workspaces-api
- collection_type: open
  name: Tally REST API
  slug: open-tally
common:
- group: company
  title: ''
  type: BlogRSS
  url: https://blog.tally.so/rss/
- group: other
  href: https://artifacts.apis.io/tally/capabilities/tally-capability-edges.yml
  title: Tally Business Capability Map
  type: CapabilityMap
  url: capabilities/tally-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/tally/agentic-access/tally-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/tally-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/tally/security/tally-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/tally-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/tally/authentication/tally-authentication.yml
  title: ''
  type: Authentication
  url: authentication/tally-authentication.yml
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/withtally
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/meettally
- group: company
  title: ''
  type: Website
  url: https://tally.so/
- group: docs
  title: ''
  type: Documentation
  url: https://developers.tally.so/
- group: commercial
  title: ''
  type: Pricing
  url: https://tally.so/pricing
- group: operate
  title: ''
  type: HelpCenter
  url: https://tally.so/help
- group: commercial
  href: https://artifacts.apis.io/tally/plans/tally-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/tally-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/tally/rate-limits/tally-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/tally-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/tally/finops/tally-finops.yml
  title: ''
  type: FinOps
  url: finops/tally-finops.yml
- group: agent
  title: ''
  type: LlmsText
  url: https://tally.so/llms.txt
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/withtally/tally-podcraft
created: '2026-05-08'
description: Tally is a Notion-style form and survey builder offering unlimited forms and submissions on its free plan. The Tally API exposes forms, submissions and webhooks programmatically and is free to use across all plans (including Free). Tally also publishes a JS embed library and an MCP server for AI integration.
finops:
- has_sources: true
  method: generated
  name: Tally Finops
  primary_unit: plan-month
  service_category: Forms / Surveys
  slug: tally-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/tally.png
layout: provider
mcp_servers:
- description: Remote MCP server at mcp.tally.so over HTTP.
  name: Tally MCP Server
  slug: tally
modified: '2026-10-06'
name: Tally
nav: Providers
network: true
overview: 'Tally publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 8 APIs, including Forms API, Organization API, Submissions API, and 5 more. Tagged areas include Forms, Surveys, No-Code, Free, and Notion-style.


  The Tally catalog on APIs.io includes 1 Spectral governance ruleset.


  Tally''s developer surface includes authentication, documentation, pricing, and 13 more developer resources.'
plans:
- name: Tally Plans Pricing
  plan_count: 3
  slug: tally-plans-pricing
random_paper: 30
rate_limits:
- limit_count: 2
  name: Tally Rate Limits
  slug: tally-rate-limits
rules:
- authorship: generated
  effective_rule_count: 81
  extends:
  - spectral:oas
  name: Tally API Rules
  rule_count: 40
  severity_counts:
    error: 38
    hint: 0
    info: 1
    warn: 1
  slug: tally-rules
score:
  band: thin
  composite: 31.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.1
      facet: regulatory
      mean: 15.1
      score: 7.8
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 33.48
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 31.68
  coverage:
    artifact_dirs: 21
    catalog_earned: 49.5
    catalog_earned_first_party: 0.0
    catalog_gap: 65.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 21.3
    contract_governance: 13.6
    contract_quality: 49.9
    developer_ergonomics: 27.2
    discoverability: 75.0
    operational_transparency: 16.7
  previous_composite: 31.7
  provenance:
    agentic_access: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 6
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 7.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/tally/tally-2026-06-20T194908.png
security:
- kind: authentication
  name: Tally Authentication
  slug: tally-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: Tally Domain Security
  slug: tally-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: tally
tags:
- Forms
- Surveys
- No-Code
- Free
- Notion-style
- Webhook
- MCP
- Accounting
website: https://tally.so/
---
