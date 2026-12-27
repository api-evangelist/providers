---
access_model:
  confidence: medium
  label: Enterprise
  onboarding: unknown
  pricing: enterprise
  public: false
  source:
  - authentication
  - scopes
  - rate-limits
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-native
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
    error_semantics: documented
    event_surface_described: verified
    idempotency: documented
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: verified
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: false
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
  score: 53.3
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 5
  human_in_the_loop: 0
  name: Ontraport Agentic Access
  operation_count: 11
  slug: ontraport-agentic-access
  summary_line: 11 operations · 5 acting
api_count: 1
apis:
- description: RESTful API providing CRUD access to contacts, transactions, tags, sequences, forms, landing pages, and ecommerce objects. Authentication uses two headers, Api-Key and Api-Appid, on every request, wit
  name: Ontraport REST API
  slug: rest-api
- baseURL: https://api.ontraport.com/1
  baseurl_source: declared
  description: Object metadata and field information.
  name: Ontraport Metadata API
  phrasing_intents:
  - id: getObjectsMeta
    intent: Get field metadata for an object type
    question: What fields does a contact object have?
  - id: getObjectsGetInfo
    intent: Get collection counts for an object type
    question: How many contacts are in my account?
  - id: postObjectsFieldeditor
    intent: Create custom fields and sections
    question: How do I add a custom field to a contact?
  phrasing_ops: 3
  slug: ontraport-metadata-api
- baseURL: https://api.ontraport.com/1
  baseurl_source: declared
  description: Generic CRUD operations across Ontraport object types.
  name: Ontraport Objects API
  phrasing_intents:
  - id: getObjects
    intent: List objects of a given type
    question: How do I pull a batch of contacts or transactions from Ontraport?
  - id: postObjects
    intent: Create new objects
    question: How do I add a new contact or transaction?
  - id: putObjects
    intent: Update an object's data
    question: How do I change an existing object's fields in one call?
  - id: deleteObjects
    intent: Delete objects
    question: How do I permanently remove a contact or transaction?
  - id: getObject
    intent: Retrieve one object by ID
    question: How do I fetch a single contact or transaction by its ID?
  - id: postObjectsSaveorupdate
    intent: Save or merge an object
    question: How do I create a contact or merge it with an existing one if the email matches?
  - id: getObjectsTag
    intent: List objects tagged with a tag
    question: Which contacts or transactions carry a particular tag?
  - id: getObjectGetByEmail
    intent: Look up an object by email
    question: How do I find a contact's ID from their email address?
  phrasing_ops: 8
  slug: ontraport-objects-api
- description: Ontraport's first-party, hosted, remote MCP server. A streamable-HTTP endpoint an agent POSTs to directly at https://mcp.ontraport.com — there is no package to install and no local stdio process. It i
  name: Ontraport MCP Server
  slug: mcp
artifact_total: 23
asyncapis:
- description: ''
  name: Ontraport Webhooks
  slug: ontraport-webhooks
collections:
- collection_type: open
  name: Ontraport REST Metadata API
  slug: open-ontraport-metadata-api
- collection_type: open
  name: Ontraport REST Metadata Objects API
  slug: open-ontraport-objects-api
- collection_type: open
  name: Ontraport REST API
  slug: open-ontraport
common:
- group: agent
  href: https://artifacts.apis.io/ontraport/agentic-access/ontraport-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/ontraport-agentic-access.yml
- group: agent
  href: https://artifacts.apis.io/ontraport/mcp/ontraport-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/ontraport-mcp.yml
- group: build
  href: https://artifacts.apis.io/ontraport/mcp/ontraport-tool-crosswalk.yml
  title: ''
  type: ToolCrosswalk
  url: mcp/ontraport-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/ontraport/well-known/ontraport-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/ontraport-well-known.yml
- group: auth
  href: https://artifacts.apis.io/ontraport/scopes/ontraport-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/ontraport-scopes.yml
- group: build
  href: https://artifacts.apis.io/ontraport/packages/ontraport-packages.yml
  title: ''
  type: Packages
  url: packages/ontraport-packages.yml
- group: build
  href: https://artifacts.apis.io/ontraport/packages/ontraport-packages.yml
  title: ''
  type: SDKs
  url: packages/ontraport-packages.yml
- group: agent
  href: https://artifacts.apis.io/ontraport/llms/ontraport-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/ontraport-llms.txt
- group: agent
  href: https://artifacts.apis.io/ontraport/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/ontraport/conventions/ontraport-conventions.yml
  title: ''
  type: Conventions
  url: conventions/ontraport-conventions.yml
- group: design
  href: https://artifacts.apis.io/ontraport/conventions/ontraport-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/ontraport-conventions.yml
- group: design
  href: https://artifacts.apis.io/ontraport/errors/ontraport-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/ontraport-problem-types.yml
- group: operate
  href: https://artifacts.apis.io/ontraport/rate-limits/ontraport-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/ontraport-rate-limits.yml
- group: design
  href: https://artifacts.apis.io/ontraport/data-model/ontraport-data-model.yml
  title: ''
  type: DataModel
  url: data-model/ontraport-data-model.yml
- group: operate
  href: https://artifacts.apis.io/ontraport/changelog/ontraport-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/ontraport-changelog.yml
- group: design
  href: https://artifacts.apis.io/ontraport/lifecycle/ontraport-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/ontraport-lifecycle.yml
- group: operate
  title: ''
  type: StatusPage
  url: https://ontraportstatus.com
- group: design
  href: https://artifacts.apis.io/ontraport/conformance/ontraport-conformance.yml
  title: ''
  type: Conformance
  url: conformance/ontraport-conformance.yml
- group: auth
  href: https://artifacts.apis.io/ontraport/security/ontraport-trust-center.yml
  title: ''
  type: Compliance
  url: security/ontraport-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/ontraport/security/ontraport-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/ontraport-trust-center.yml
- group: design
  href: https://artifacts.apis.io/ontraport/asyncapi/ontraport-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/ontraport-webhooks.yml
- group: commercial
  href: https://artifacts.apis.io/ontraport/plans/ontraport-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/ontraport-plans-pricing.yml
- group: build
  href: https://artifacts.apis.io/ontraport/collections/ontraport.postman_collection.json
  title: ''
  type: PostmanCollection
  url: collections/ontraport.postman_collection.json
- group: build
  href: https://artifacts.apis.io/ontraport/collections/ontraport.opencollection.json
  title: ''
  type: OpenCollection
  url: collections/ontraport.opencollection.json
- group: auth
  href: https://artifacts.apis.io/ontraport/security/ontraport-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/ontraport-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/ontraport/authentication/ontraport-authentication.yml
  title: ''
  type: Authentication
  url: authentication/ontraport-authentication.yml
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/ontraport
- group: company
  title: ''
  type: Website
  url: https://ontraport.com
- group: docs
  title: ''
  type: Documentation
  url: https://api.ontraport.com/doc/
- group: commercial
  title: ''
  type: Pricing
  url: https://ontraport.com/pricing
- group: start
  title: ''
  type: Signup
  url: https://ontraport.com/freetrial
- group: operate
  title: ''
  type: Support
  url: https://support.ontraport.com
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/Ontraport
- group: company
  title: ''
  type: Blog
  url: https://ontraport.com/blog/feed/
- group: docs
  title: ''
  type: APIReference
  url: https://api.ontraport.com/doc/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://ontraport.com/features/platform/api
- group: start
  title: ''
  type: GettingStarted
  url: https://api.ontraport.com/doc/#authentication
- group: start
  title: ''
  type: Login
  url: https://app.ontraport.com/login.php
- group: commercial
  title: ''
  type: TermsOfService
  url: https://ontraport.com/legal
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://ontraport.com/legal
- group: operate
  title: ''
  type: HelpCenter
  url: https://ontraport.com/support
- group: company
  title: ''
  type: About
  url: https://ontraport.com/about
- group: company
  title: ''
  type: Careers
  url: https://ontraport.com/careers
- group: commercial
  href: https://artifacts.apis.io/ontraport/terms/ontraport-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/ontraport-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/ontraport/privacy/ontraport-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/ontraport-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/ontraport/eligibility/ontraport-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/ontraport-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/ontraport/ai-preferences/ontraport-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/ontraport-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/ontraport/data-license/ontraport-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/ontraport-data-license.yml
created: '2026-05-11'
description: Ontraport is a business automation platform combining CRM, marketing automation, email marketing, landing pages, ecommerce, and membership site capabilities for small businesses and entrepreneurs. The platform unifies contact management, sales pipelines, payment processing, and visual automation campaigns in a single workspace. Ontraport's REST API exposes contacts, transactions, tags, sequences, forms, landing pages, and ecommerce objects using API-Key and Api-Appid header authentication, through a generic object interface where the record type is selected by an integer object type ID rather than by a path segment. Ontraport also runs a first-party remote MCP server at https://mcp.ontraport.com, publishing 47 tools across CRUD, query, management and commerce and authorizing them with OAuth 2.1 (PKCE, dynamic client registration) under a single mcp:tools scope.
finops:
- has_sources: true
  method: derived
  name: Ontraport Finops
  primary_unit: ''
  service_category: ''
  slug: ontraport-finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/ontraport.png
layout: provider
mcp_servers:
- description: Ontraport ships a first-party, hosted, remote MCP server at https://mcp.ontraport.com. It is a streamable-HTTP MCP endpoint an agent POSTs to directly — there is no package to install and no stdio pro
  name: Ontraport MCP Server
  slug: ontraport-mcp-server
modified: '2026-08-13'
name: Ontraport
nav: Providers
network: true
overview: 'Ontraport publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 4 APIs, including Metadata API, Objects API, and 2 more. Tagged areas include CRM, Marketing Automation, Email Marketing, E-Commerce, and Landing Pages.


  The Ontraport catalog on APIs.io includes 1 event-driven AsyncAPI specification and 1 Spectral governance ruleset.


  Ontraport''s developer surface includes changelog, authentication, documentation, pricing, signup flow, support, engineering blog, and 41 more developer resources.'
plans:
- name: Ontraport Plans Pricing
  plan_count: 0
  slug: ontraport-plans-pricing
random_paper: 1
rate_limits:
- limit_count: 1
  name: Ontraport Rate Limits
  slug: ontraport-rate-limits
rules:
- authorship: generated
  effective_rule_count: 91
  extends:
  - spectral:oas
  name: Ontraport API Rules
  rule_count: 50
  severity_counts:
    error: 48
    hint: 0
    info: 1
    warn: 1
  slug: ontraport-rules
scopes:
- name: Ontraport Scopes
  scope_count: 1
  slug: ontraport-scopes
  summary_line: 1 scope
score:
  band: strong
  composite: 61.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.72
      facet: regulatory
      mean: 19.5
      score: 37.6
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 59.43
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 61.44
  coverage:
    artifact_dirs: 39
    catalog_earned: 49.5
    catalog_earned_first_party: 8.0
    catalog_gap: 65.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 63.8
    contract_governance: 31.8
    contract_quality: 57.9
    developer_ergonomics: 65.7
    discoverability: 75.0
    operational_transparency: 59.5
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-states
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
  previous_composite: 61.4
  provenance:
    agentic_access: derived
    conformance: first-party
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 2
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    jurisdictions:
    - jurisdiction: EU
      standard: gdpr
    jurisdictions_satisfied: 1
    matched_via: tags
    regime: Payments
    regime_id: payments
    score: 37.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/ontraport/ontraport-2026-06-20T190730.png
security:
- kind: authentication
  name: Ontraport Authentication
  slug: ontraport-authentication
  summary_line: apiKey/oauth2 · 4 schemes
- kind: domain-security
  name: Ontraport Domain Security
  slug: ontraport-domain-security
  summary_line: TLSv1.3 · DMARC
- kind: vulnerability-disclosure
  name: Ontraport Vulnerability Disclosure
  slug: ontraport-vulnerability-disclosure
  summary_line: Hackerone
- kind: trust-center
  name: Ontraport Trust Center
  slug: ontraport-trust-center
  summary_line: PCI DSS, GDPR
skill_count: 4
skills:
- name: ontraport-connect-mcp
  slug: ontraport-connect-mcp
  url: https://artifacts.apis.io/ontraport/skills/ontraport-connect-mcp.md
- name: ontraport-page-a-collection
  slug: ontraport-page-a-collection
  url: https://artifacts.apis.io/ontraport/skills/ontraport-page-a-collection.md
- name: ontraport-subscribe-webhook
  slug: ontraport-subscribe-webhook
  url: https://artifacts.apis.io/ontraport/skills/ontraport-subscribe-webhook.md
- name: ontraport-upsert-contact
  slug: ontraport-upsert-contact
  url: https://artifacts.apis.io/ontraport/skills/ontraport-upsert-contact.md
slug: ontraport
tags:
- CRM
- Marketing Automation
- Email Marketing
- E-Commerce
- Landing Pages
- Membership Sites
- MCP
- AI Agents
- Payments
- Sales Automation
website: https://ontraport.com
---
