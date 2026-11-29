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
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: negotiable
    consent_identity: false
    delegated_identity: documented
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: verified
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_server: false
    mcp_tool_quality: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: distinct
    pagination_ratio: partial
    protected_resource_metadata: false
    rate_limit_signal: derived
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 30.3
  scored_at: '2026-11-28'
agentic_access:
- acting_count: 5
  human_in_the_loop: 0
  name: Bluebeam Agentic Access
  operation_count: 10
  slug: bluebeam-agentic-access
  summary_line: 10 operations · 5 acting
api_count: 1
apis:
- description: 'The Bluebeam Studio Prime Integration API leverages the Bluebeam Public API to enable third-party application integrations with Studio Prime. APIs support programmatic access to project drawing sets, '
  name: Bluebeam Studio Prime Integration API
  slug: bluebeam-studio-prime-api
- baseURL: https://api.bluebeam.com
  baseurl_source: declared
  description: Document management within sessions
  name: bluebeam Documents API
  phrasing_intents:
  - id: listSessionDocuments
    intent: List documents in a Studio Session
    question: Which PDFs have been uploaded to a Studio Session?
  - id: uploadSessionDocument
    intent: Upload a PDF to a Studio Session
    question: How do I add a PDF to a Studio Session?
  phrasing_ops: 2
  slug: bluebeam-documents-api
- baseURL: https://api.bluebeam.com
  baseurl_source: declared
  description: Markup and annotation access
  name: bluebeam Markups API
  phrasing_intents:
  - id: getDocumentMarkups
    intent: List markups on a document
    question: What annotations and comments are on a page of a Studio document?
  phrasing_ops: 1
  slug: bluebeam-markups-api
- baseURL: https://api.bluebeam.com
  baseurl_source: declared
  description: Studio Session management
  name: bluebeam Sessions API
  phrasing_intents:
  - id: listSessions
    intent: List Studio Sessions
    question: Which Studio Sessions have I been invited to?
  - id: createSession
    intent: Create a Studio Session
    question: How do I start a collaborative review session for a PDF?
  - id: getSession
    intent: Get a Studio Session
    question: What are the details of one Studio Session?
  - id: updateSession
    intent: Update a Studio Session
    question: Can I rename an existing Studio Session?
  - id: finishSession
    intent: Close a Studio Session
    question: How do I close a Studio Session so no more markups can be added?
  phrasing_ops: 5
  slug: bluebeam-sessions-api
- baseURL: https://api.bluebeam.com
  baseurl_source: declared
  description: Session user management
  name: bluebeam Users API
  phrasing_intents:
  - id: listSessionUsers
    intent: List attendees of a Studio session
    question: Who has been invited to or is attending a Studio session?
  - id: inviteSessionUser
    intent: Invite a user to a Studio session
    question: How do I invite a colleague to a Studio session by email?
  phrasing_ops: 2
  slug: bluebeam-users-api
artifact_total: 20
collections:
- collection_type: open
  name: Bluebeam Studio Documents API
  slug: open-bluebeam-documents-api
- collection_type: open
  name: Bluebeam Studio Documents Markups API
  slug: open-bluebeam-markups-api
- collection_type: open
  name: Bluebeam Studio Documents Sessions API
  slug: open-bluebeam-sessions-api
- collection_type: open
  name: Bluebeam Studio API
  slug: open-bluebeam-studio
- collection_type: open
  name: Bluebeam Studio Documents Users API
  slug: open-bluebeam-users-api
common:
- group: other
  href: https://artifacts.apis.io/bluebeam/capabilities/bluebeam-capability-edges.yml
  title: ''
  type: CapabilityMap
  url: capabilities/bluebeam-capability-edges.yml
- group: commercial
  href: https://artifacts.apis.io/bluebeam/plans/bluebeam-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/bluebeam-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/bluebeam/rate-limits/bluebeam-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/bluebeam-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/bluebeam/finops/bluebeam-finops.yml
  title: ''
  type: FinOps
  url: finops/bluebeam-finops.yml
- group: agent
  href: https://artifacts.apis.io/bluebeam/agentic-access/bluebeam-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/bluebeam-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/bluebeam/security/bluebeam-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/bluebeam-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/bluebeam/authentication/bluebeam-authentication.yml
  title: ''
  type: Authentication
  url: authentication/bluebeam-authentication.yml
- group: auth
  href: https://artifacts.apis.io/bluebeam/scopes/bluebeam-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/bluebeam-scopes.yml
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/Bluebeam
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/bluebeam-software
- group: company
  title: ''
  type: Website
  url: https://www.bluebeam.com
- group: start
  title: ''
  type: Portal
  url: https://developers.bluebeam.com/
- group: docs
  title: ''
  type: Documentation
  url: https://support.bluebeam.com/integrations/develop-integrations.html
- group: start
  title: ''
  type: GettingStarted
  url: https://support.bluebeam.com/developer/getting-started-dev-portal.html
- group: auth
  title: ''
  type: Authentication
  url: https://support.bluebeam.com/developer/authentication-guide.html
- group: operate
  title: ''
  type: StatusPage
  url: https://status.bluebeam.com/
- group: company
  title: ''
  type: Blog
  url: https://blog.bluebeam.com/
- group: operate
  title: ''
  type: Support
  url: https://community.bluebeam.com/
- group: docs
  title: ''
  type: Documentation
  url: https://support.bluebeam.com/integrations/integrations-hub.html
- group: docs
  title: ''
  type: OpenAPI
  url: https://raw.githubusercontent.com/api-evangelist/bluebeam/refs/heads/main/openapi/bluebeam-studio-openapi.yml
- group: docs
  title: ''
  type: JSONSchema
  url: https://raw.githubusercontent.com/api-evangelist/bluebeam/refs/heads/main/json-schema/bluebeam-session-schema.json
- group: design
  title: ''
  type: JSONLDContext
  url: https://raw.githubusercontent.com/api-evangelist/bluebeam/refs/heads/main/json-ld/bluebeam-context.jsonld
description: Bluebeam develops smart, simple project efficiency and collaboration software for design and construction professionals worldwide, with its flagship Bluebeam Revu PDF markup and collaboration tool.
finops:
- has_sources: false
  method: generated
  name: Bluebeam Finops
  primary_unit: request
  service_category: API
  slug: bluebeam-finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/bluebeam.png
json_schemas:
- name: Bluebeam Studio Session
  property_count: 13
  slug: bluebeam-session
jsonld:
- class_count: 0
  name: Bluebeam Context
  property_count: 4
  slug: bluebeam-context
layout: provider
modified: '2026-09-16'
name: Bluebeam
nav: Providers
network: true
overview: 'Bluebeam publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 5 APIs, including Documents API, Markups API, Sessions API, and 2 more. Tagged areas include Construction, PDF, Project Management, and Documents.


  The Bluebeam catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Bluebeam''s developer surface includes authentication, developer portal, documentation, getting-started guide, engineering blog, support, and 16 more developer resources.'
plans:
- name: Bluebeam Plans Pricing
  plan_count: 3
  slug: bluebeam-plans-pricing
random_paper: 23
rate_limits:
- limit_count: 5
  name: Bluebeam Rate Limits
  slug: bluebeam-rate-limits
rules:
- authorship: generated
  effective_rule_count: 5
  extends: []
  name: Bluebeam — jsonschema rules
  rule_count: 5
  severity_counts:
    error: 0
    hint: 0
    info: 2
    warn: 3
  slug: bluebeam-jsonschema-spectral-rules
scopes:
- name: Bluebeam Scopes
  scope_count: 3
  slug: bluebeam-scopes
  summary_line: 3 scopes · authorizationCode
score:
  band: thin
  composite: 35.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.83
      facet: regulatory
      mean: 15.1
      score: 20.6
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 35.25
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 35.37
  coverage:
    artifact_dirs: 20
    catalog_earned: 41.3
    catalog_earned_first_party: 0.0
    catalog_gap: 73.8
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 6.4
    contract_governance: 9.8
    contract_quality: 60.2
    developer_ergonomics: 47.6
    discoverability: 48.2
    operational_transparency: 26.2
  previous_composite: 35.4
  provenance:
    agentic_access: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 4
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 20.6
  schema_version: 0.30.0
  scored_at: '2026-11-28'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/bluebeam/bluebeam-2026-06-20T173533.png
security:
- kind: authentication
  name: Bluebeam Authentication
  slug: bluebeam-authentication
  summary_line: oauth2 · 1 scheme
- kind: domain-security
  name: Bluebeam Domain Security
  slug: bluebeam-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: bluebeam
tags:
- Construction
- PDF
- Project Management
- Documents
website: https://www.bluebeam.com
---
