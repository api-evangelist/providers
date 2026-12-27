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
  - scopes
  - rate-limits
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-ready
  band_gated_from: agent-native
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: signal
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: verified
    event_surface_described: verified
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: verified
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: verified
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
  score: 60.7
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 5
  human_in_the_loop: 0
  name: UserGems Agentic Access
  operation_count: 5
  slug: usergems-agentic-access
  summary_line: 5 operations · 5 acting
api_count: 1
apis:
- baseURL: https://api.usergems.com/v1
  baseurl_source: declared
  description: Add and remove accounts UserGems should source prospects against.
  name: UserGems Accounts API
  phrasing_intents:
  - id: addAccount
    intent: Add a target account to source prospects for
    question: How do I get UserGems to start finding prospects at a target company?
  - id: deleteAccount
    intent: Remove a target account from prospecting
    question: How can I stop getting prospects for a company I added as a target account?
  phrasing_ops: 2
  slug: usergems-accounts-api
- baseURL: https://api.usergems.com/v1
  baseurl_source: declared
  description: Add and remove contacts UserGems should track for job changes.
  name: UserGems Contacts API
  phrasing_intents:
  - id: addContact
    intent: Track a contact for job changes
    question: How do I get alerted when a champion or customer contact changes jobs?
  - id: deleteContact
    intent: Stop tracking a contact for job changes
    question: How do I stop watching a person for job changes?
  phrasing_ops: 2
  slug: usergems-contacts-api
- baseURL: https://api.usergems.com/v1
  baseurl_source: declared
  description: Honor data-subject deletion requests for tracked contacts.
  name: UserGems Privacy API
  phrasing_intents:
  - id: privacyDelete
    intent: Erase a person's data for a privacy request
    question: How do I handle a GDPR right-to-erasure request for someone in UserGems?
  phrasing_ops: 1
  slug: usergems-privacy-api
- description: Hosted remote MCP server that lets an agent in Claude, ChatGPT or any MCP-compatible client work against the customer's own UserGems workspace — searching accounts and prospects, pulling signal and sc
  name: UserGems MCP
  slug: usergems-mcp
artifact_total: 60
asyncapis:
- description: ''
  name: Usergems Webhooks
  slug: usergems-webhooks
collections:
- collection_type: postman
  name: UserGems Accounts API
  slug: postman-usergems-accounts-api
- collection_type: postman
  name: UserGems Accounts Contacts API
  slug: postman-usergems-contacts-api
- collection_type: postman
  name: UserGems Accounts Privacy API
  slug: postman-usergems-privacy-api
- collection_type: open
  name: UserGems Accounts API
  slug: open-usergems-accounts-api
- collection_type: open
  name: UserGems API
  slug: open-usergems-api
- collection_type: open
  name: UserGems Accounts Contacts API
  slug: open-usergems-contacts-api
- collection_type: open
  name: UserGems Accounts Privacy API
  slug: open-usergems-privacy-api
common:
- group: other
  href: https://artifacts.apis.io/usergems/capabilities/usergems-capability-edges.yml
  title: UserGems Business Capability Map
  type: CapabilityMap
  url: capabilities/usergems-capability-edges.yml
- group: build
  title: ''
  type: PostmanWorkspace
  url: https://www.postman.com/kinlaneapi/usergems/overview
- group: agent
  href: https://artifacts.apis.io/usergems/agentic-access/usergems-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/usergems-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/usergems/security/usergems-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/usergems-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/usergems/security/usergems-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/usergems-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/usergems/security/usergems-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/usergems-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/usergems/authentication/usergems-authentication.yml
  title: ''
  type: Authentication
  url: authentication/usergems-authentication.yml
- group: agent
  href: https://artifacts.apis.io/usergems/mcp/usergems-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/usergems-mcp.yml
- group: build
  href: https://artifacts.apis.io/usergems/mcp/usergems-tool-crosswalk.yml
  title: ''
  type: ToolCrosswalk
  url: mcp/usergems-tool-crosswalk.yml
- group: auth
  href: https://artifacts.apis.io/usergems/scopes/usergems-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/usergems-scopes.yml
- group: agent
  href: https://artifacts.apis.io/usergems/well-known/usergems-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/usergems-well-known.yml
- group: other
  href: https://artifacts.apis.io/usergems/well-known/usergems-robots.txt
  title: ''
  type: ContentSignal
  url: well-known/usergems-robots.txt
- group: agent
  href: https://artifacts.apis.io/usergems/llms/usergems-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/usergems-llms.txt
- group: build
  href: https://artifacts.apis.io/usergems/packages/usergems-packages.yml
  title: ''
  type: Packages
  url: packages/usergems-packages.yml
- group: design
  href: https://artifacts.apis.io/usergems/conventions/usergems-conventions.yml
  title: ''
  type: Conventions
  url: conventions/usergems-conventions.yml
- group: design
  href: https://artifacts.apis.io/usergems/errors/usergems-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/usergems-problem-types.yml
- group: design
  href: https://artifacts.apis.io/usergems/lifecycle/usergems-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/usergems-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/usergems/conformance/usergems-conformance.yml
  title: ''
  type: Conformance
  url: conformance/usergems-conformance.yml
- group: auth
  title: ''
  type: Compliance
  url: https://www.usergems.com/data-security
- group: auth
  title: ''
  type: Security
  url: https://www.usergems.com/legal-security/security
- group: design
  href: https://artifacts.apis.io/usergems/data-model/usergems-data-model.yml
  title: ''
  type: DataModel
  url: data-model/usergems-data-model.yml
- group: design
  href: https://artifacts.apis.io/usergems/asyncapi/usergems-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/usergems-webhooks.yml
- group: agent
  href: https://artifacts.apis.io/usergems/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: company
  title: ''
  type: Website
  url: https://www.usergems.com
- group: start
  title: ''
  type: DeveloperPortal
  url: https://app.usergems.com/api/documentation
- group: docs
  title: ''
  type: APIReference
  url: https://app.usergems.com/api/documentation
- group: start
  title: ''
  type: GettingStarted
  url: https://help.usergems.com/article/using-the-usergems-api
- group: start
  title: ''
  type: Portal
  url: https://www.usergems.com/product/overview
- group: docs
  title: ''
  type: Documentation
  url: https://app.usergems.com/api/documentation
- group: docs
  title: ''
  type: Documentation
  url: https://help.usergems.com/article/using-the-usergems-api
- group: docs
  title: ''
  type: Documentation
  url: https://help.usergems.com
- group: docs
  title: ''
  type: Documentation
  url: https://help.usergems.com/article/usergems-implementation-guide-salesforce-crm
- group: docs
  title: ''
  type: Documentation
  url: https://help.usergems.com/article/usergems-implementation-guide-hubspot-crm
- group: docs
  title: ''
  type: Documentation
  url: https://help.usergems.com/article/how-many-salesforce-api-calls-does-usergems-use
- group: docs
  title: ''
  type: Documentation
  url: https://help.usergems.com/article/usergems-outreach-configuration
- group: other
  title: ''
  type: Product
  url: https://www.usergems.com/product/api
- group: start
  title: ''
  type: SignUp
  url: https://www.usergems.com/contact
- group: start
  title: ''
  type: Login
  url: https://app.usergems.com/login
- group: commercial
  title: ''
  type: Pricing
  url: https://www.usergems.com/pricing
- group: company
  title: ''
  type: Blog
  url: https://www.usergems.com/blog
- group: other
  title: ''
  type: Customers
  url: https://www.usergems.com/customers
- group: company
  title: ''
  type: Careers
  url: https://www.usergems.com/careers
- group: operate
  title: ''
  type: Contact
  url: https://www.usergems.com/contact
- group: operate
  title: ''
  type: Support
  url: mailto:support@usergems.com
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.usergems.com/legal-security/privacy-policy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.usergems.com/legal-security/terms
- group: auth
  title: ''
  type: TrustCenter
  url: https://trust.usergems.com
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/usergems
- group: company
  title: ''
  type: Twitter
  url: https://x.com/usergems
- group: learn
  title: ''
  type: YouTube
  url: https://www.youtube.com/@UserGems
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/usergems
- group: commercial
  href: https://artifacts.apis.io/usergems/plans/usergems-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/usergems-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/usergems/rate-limits/usergems-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/usergems-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/usergems/finops/usergems-finops.yml
  title: ''
  type: FinOps
  url: finops/usergems-finops.yml
- group: other
  href: https://artifacts.apis.io/usergems/privacy/usergems-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/usergems-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/usergems/compliance/usergems-compliance.yml
  title: ''
  type: Attestations
  url: compliance/usergems-compliance.yml
created: '2026-05-25'
description: UserGems is a San Francisco-based sales intelligence platform that tracks champion job changes and surfaces buying signals so sales and marketing teams can prioritize outbound and ABM motions. The platform packages 30+ native signals (job changes, contact-level intent, M&A, hiring, web visits), Gem-E AI agents for prospect list building and email personalization, and custom AI scoring trained on 600+ closed-won patterns. UserGems exposes a public REST API at api.usergems.com/v1 that lets customers programmatically add and remove contacts to track for job changes, add and remove target accounts, and honor data-subject deletion requests. That API is deliberately write-only — there are no read or GET endpoints — authenticates with a single company-wide X-Api-Key header, is capped at 20 requests per second with one record per request, and acknowledges enqueueing rather than completion. UserGems also ships a hosted remote MCP server at app.usergems.com/mcp/usergems, in gated early
  access as of August 2026, that lets agents in Claude or ChatGPT search accounts and prospects, pull signal and score history, run research, draft Gem-E messages, and build and run campaigns including CRM writes, sequence enrollment and ad-audience sync — authorized with OAuth 2.0, dynamic client registration, PKCE S256 and a single mcp:use scope. Native integrations include Salesforce, HubSpot, Microsoft Dynamics, Outreach, Salesloft, Gong Engage, Marketo, LinkedIn Ads, Meta Ads, and Google Ads.
examples:
- key_count: 6
  name: UserGems Add Account Example
  slug: usergems-add-account-example
- key_count: 8
  name: UserGems Add Contact Example
  slug: usergems-add-contact-example
- key_count: 1
  name: UserGems Privacy Delete Example
  slug: usergems-privacy-delete-example
features:
- Gem-E AI agents for prospect list building and email personalization
- 30+ native signals (job changes, contact-level intent, hiring, M&A, web visits)
- Custom AI scoring trained on 600+ closed-won patterns
- Intelligent workflows orchestrating ads, outreach, and CRM updates
- Contact-level intent (specific buyers, not just account-level)
- Outbound REST API for contact and account submission with up to 100 custom signal fields per contact
- Privacy delete endpoint for GDPR/CCPA right-to-erasure
- X-Api-Key header authentication
- Asynchronous queue-based processing
- Customer-configurable Salesforce API cap (default 20K calls per 24h per instance)
- Native integrations with Salesforce, HubSpot, Dynamics, Outreach, Salesloft, Gong, Marketo, LinkedIn/Meta/Google Ads
- Chrome extension for in-workflow access
- SOC 2 Type 2, GDPR, and CCPA compliance posture
- Money-back ROI guarantee — $100K spend tied to $100K pipeline
finops:
- has_sources: true
  method: derived
  name: UserGems Finops
  primary_unit: subscription
  service_category: ''
  slug: usergems-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/usergems.png
integrations:
- category: CRM
  name: Salesforce
- category: CRM
  name: HubSpot
- category: CRM
  name: Microsoft Dynamics
- category: Sales Engagement
  name: Outreach
- category: Sales Engagement
  name: Salesloft
- category: Sales Engagement
  name: Gong Engage
- category: Marketing Automation
  name: HubSpot Marketing
- category: Marketing Automation
  name: Marketo
- category: Advertising
  name: LinkedIn Ads
- category: Advertising
  name: Meta Ads
- category: Advertising
  name: Google Ads
- category: Productivity
  name: Chrome Extension
json_schemas:
- name: UserGems Account
  property_count: 7
  slug: usergems-account
- name: UserGems Contact
  property_count: 9
  slug: usergems-contact
jsonld:
- class_count: 0
  name: Usergems Context
  property_count: 3
  slug: usergems-context
layout: provider
mcp_servers:
- description: 'UserGems ships a hosted, remote MCP server — "UserGems MCP" — that lets an agent build and run GTM campaigns against the customer''s own UserGems workspace and CRM from Claude or ChatGPT. The endpoint '
  name: UserGems MCP
  slug: usergems-mcp
modified: '2026-08-13'
name: UserGems
nav: Providers
network: true
overview: 'UserGems publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 4 APIs, including Accounts API, Contacts API, Privacy API, and 1 more. Tagged areas include Sales Intelligence, Outbound, Account Based Marketing, Champion Tracking, and Job Changes.


  The UserGems catalog on APIs.io includes 1 event-driven AsyncAPI specification, 1 JSON-LD context, and 2 Spectral governance rulesets.


  UserGems'' developer surface includes authentication, API reference, getting-started guide, developer portal, documentation, signup flow, pricing, and 49 more developer resources.'
plans:
- name: UserGems Plans Pricing
  plan_count: 6
  slug: usergems-plans-pricing
- name: UserGems Price Estimates
  plan_count: 0
  slug: usergems-price-estimates
random_paper: 35
rate_limits:
- limit_count: 5
  name: UserGems Rate Limits
  slug: usergems-rate-limits
rules:
- authorship: generated
  effective_rule_count: 5
  extends: []
  name: UserGems — jsonschema rules
  rule_count: 5
  severity_counts:
    error: 0
    hint: 0
    info: 2
    warn: 3
  slug: usergems-jsonschema-spectral-rules
- authorship: unmarked
  effective_rule_count: 74
  extends:
  - spectral:oas
  - spectral:asyncapi
  name: UserGems API Rules
  rule_count: 6
  severity_counts:
    error: 4
    hint: 0
    info: 0
    warn: 2
  slug: usergems-rules
scopes:
- name: UserGems Scopes
  scope_count: 1
  slug: usergems-scopes
  summary_line: 1 scope · authorizationCode
score:
  band: exemplar
  composite: 70.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 4.45
      facet: regulatory
      mean: 15.1
      score: 44.8
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 66.21
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 69.96
  coverage:
    artifact_dirs: 39
    catalog_earned: 82.5
    catalog_earned_first_party: 24.0
    catalog_gap: 32.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 89.4
    contract_governance: 31.8
    contract_quality: 75.1
    developer_ergonomics: 58.7
    discoverability: 75.0
    operational_transparency: 50.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-states
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - north-america
  previous_composite: 70.0
  provenance:
    agentic_access: derived
    conformance: first-party
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 3
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 44.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/usergems/usergems-2026-06-20T200715.png
security:
- kind: authentication
  name: UserGems Authentication
  slug: usergems-authentication
  summary_line: apiKey/oauth2 · 2 schemes
- kind: domain-security
  name: UserGems Domain Security
  slug: usergems-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: UserGems Vulnerability Disclosure
  slug: usergems-vulnerability-disclosure
  summary_line: Hackerone · security.txt · contact published
- kind: trust-center
  name: UserGems Trust Center
  slug: usergems-trust-center
  summary_line: SOC 2 Type II, GDPR, CCPA, EU AI Act (limited risk)
skill_count: 3
skills:
- name: Honor a UserGems data-subject erasure request
  slug: usergems-honor-erasure-request
  url: https://artifacts.apis.io/usergems/skills/usergems-honor-erasure-request.md
- name: Manage UserGems target accounts
  slug: usergems-manage-target-accounts
  url: https://artifacts.apis.io/usergems/skills/usergems-manage-target-accounts.md
- name: Track champion contacts in UserGems
  slug: usergems-track-champion-contacts
  url: https://artifacts.apis.io/usergems/skills/usergems-track-champion-contacts.md
slug: usergems
tags:
- Sales Intelligence
- Outbound
- Account Based Marketing
- Champion Tracking
- Job Changes
- Buying Signals
- AI Scoring
- Sales Engagement
- CRM
- Revenue Operations
- Go-To-Market
- MCP
- AI Agents
website: https://www.usergems.com
---
