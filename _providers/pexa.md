---
access_model:
  confidence: medium
  gated: none
  gated_source:
  - onboarding
  label: Enterprise · Self-serve signup
  onboarding: self-serve
  pricing: enterprise
  public: false
  source:
  - authentication
  - scopes
  - security
  - sandbox
  trial: false
  try_now: false
agent_readiness:
  band: agent-native
  dimensions:
    agent_card: false
    agent_skills: derived
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: served
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: verified
    event_surface_described: verified
    idempotency: documented
    markdown_negotiation: na
    mcp_server: false
    mcp_tool_quality: na
    onboarding_descriptor: false
    openapi_examples: partial
    operation_distinctiveness: false
    pagination_ratio: partial
    protected_resource_metadata: false
    rate_limit_signal: false
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 44.8
  scored_at: '2026-11-28'
agentic_access:
- acting_count: 42
  human_in_the_loop: 0
  name: PEXA Agentic Access
  operation_count: 81
  slug: pexa-agentic-access
  summary_line: 81 operations · 42 acting
api_count: 7
apis:
- baseURL: https://api.pexa.com.au
  baseurl_source: declared
  description: The PEXA Exchange API covers key facets of PEXA Exchange e-conveyancing functionality — creating and updating workspaces, invitations, participants, land title references, documents, conversations, fi
  name: PEXA Exchange API
  slug: pexa-exchange-api
- baseURL: https://plus.pexa.com.au/api/plus/v1
  baseurl_source: contract
  description: The Billing API from PEXA — 1 operation(s) for billing.
  name: PEXA Billing API
  slug: pexa-billing-api
- baseURL: https://api.pexa.com.au
  baseurl_source: declared
  description: The Conversation API from PEXA — 8 operation(s) for conversation.
  name: PEXA Conversation API
  slug: pexa-conversation-api
- baseURL: https://api.pexa.com.au
  baseurl_source: declared
  description: The Document API from PEXA — 4 operation(s) for document.
  name: PEXA Document API
  slug: pexa-document-api
- baseURL: https://api.pexa.com.au
  baseurl_source: declared
  description: The Invitation API from PEXA — 6 operation(s) for invitation.
  name: PEXA Invitation API
  slug: pexa-invitation-api
- baseURL: https://api.pexa.com.au
  baseurl_source: declared
  description: The Landtitle API from PEXA — 2 operation(s) for landtitle.
  name: PEXA Landtitle API
  slug: pexa-landtitle-api
- baseURL: https://api.pexa.com.au
  baseurl_source: declared
  description: The Notification API from PEXA — 1 operation(s) for notification.
  name: PEXA Notification API
  slug: pexa-notification-api
- baseURL: https://api.pexa.com.au
  baseurl_source: declared
  description: The Notification Service [$] API from PEXA — 0 operation(s) for notification service [$].
  name: PEXA Notification Service [$] API
  slug: pexa-notification-service-api
- baseURL: https://api.pexa.com.au
  baseurl_source: declared
  description: Registration related endpoints
  name: PEXA Notification Registration API
  slug: pexa-notificationregistration-api
- baseURL: https://api.pexa.com.au
  baseurl_source: declared
  description: The Project API from PEXA — 4 operation(s) for project.
  name: PEXA Project API
  slug: pexa-project-api
- baseURL: https://api.pexa.com.au
  baseurl_source: declared
  description: The Settlement API from PEXA — 8 operation(s) for settlement.
  name: PEXA Settlement API
  slug: pexa-settlement-api
- baseURL: https://api.pexa.com.au
  baseurl_source: declared
  description: The Standalone Discharge Experience API from PEXA — 1 operation(s) for standalone discharge experience.
  name: PEXA Standalone Discharge Experience API
  slug: pexa-standalone-discharge-experience-api
- baseURL: https://api.pexa.com.au
  baseurl_source: declared
  description: The Subscriber API from PEXA — 6 operation(s) for subscriber.
  name: PEXA Subscriber API
  slug: pexa-subscriber-api
- baseURL: https://plus.pexa.com.au/api/plus/v1
  baseurl_source: contract
  description: The TitleSearch API from PEXA — 3 operation(s) for titlesearch.
  name: PEXA Title Search API
  slug: pexa-titlesearch-api
- baseURL: https://api.pexa.com.au
  baseurl_source: declared
  description: The User API from PEXA — 2 operation(s) for user.
  name: PEXA User API
  slug: pexa-user-api
- baseURL: https://api.pexa.com.au
  baseurl_source: declared
  description: The Workspace API from PEXA — 9 operation(s) for workspace.
  name: PEXA Workspace API
  slug: pexa-workspace-api
- baseURL: https://api.pexa.com.au
  baseurl_source: declared
  description: The Workspaces API from PEXA — 6 operation(s) for workspaces.
  name: PEXA Workspaces API
  slug: pexa-workspaces-api
- baseURL: https://api.pexa.com.au
  baseurl_source: declared
  description: The Health Check API from PEXA — 2 operation(s) for health check.
  name: PEXA Health Check API
  slug: pexa-health-check-api
artifact_total: 39
asyncapis:
- description: ''
  name: Pexa Notification Webhooks
  slug: pexa-notification-webhooks
collections:
- collection_type: postman
  name: Notification Service [$]
  slug: postman-pexa-notification-service
- collection_type: postman
  name: PEXA Plus Marketplace B2B API
  slug: postman-pexa-plus-marketplace-b2b-api-oas300
- collection_type: postman
  name: PEXA Plus Marketplace B2B API
  slug: postman-pexa-plus-marketplace-b2b-api
- collection_type: postman
  name: Projects API
  slug: postman-pexa-projects-api-v4
- collection_type: postman
  name: Standalone Discharge Experience API
  slug: postman-pexa-standalone-discharge-experience-api
- collection_type: open
  name: PEXA Exchange API
  slug: open-pexa-exchange-api-legacy-swagger
- collection_type: open
  name: PEXA Exchange API
  slug: open-pexa-exchange-api-swagger
common:
- group: commercial
  href: https://artifacts.apis.io/pexa/plans/pexa-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/pexa-plans-pricing.yml
- group: other
  href: https://artifacts.apis.io/pexa/capabilities/pexa-capability-edges.yml
  title: ''
  type: CapabilityMap
  url: capabilities/pexa-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/pexa/skills/pexa-discharge-a-mortgage.md
  title: ''
  type: AgentSkill
  url: skills/pexa-discharge-a-mortgage.md
- group: agent
  href: https://artifacts.apis.io/pexa/skills/pexa-order-a-title-search.md
  title: ''
  type: AgentSkill
  url: skills/pexa-order-a-title-search.md
- group: build
  title: ''
  type: PostmanWorkspace
  url: https://www.postman.com/kinlaneapi/pexa/overview
- group: agent
  href: https://artifacts.apis.io/pexa/agentic-access/pexa-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/pexa-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/pexa/security/pexa-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/pexa-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/pexa/security/pexa-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/pexa-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/pexa/scopes/pexa-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/pexa-scopes.yml
- group: auth
  href: https://artifacts.apis.io/pexa/authentication/pexa-authentication.yml
  title: ''
  type: Authentication
  url: authentication/pexa-authentication.yml
- group: company
  title: ''
  type: Website
  url: https://www.pexa.com.au/
- group: start
  title: ''
  type: Portal
  url: https://developer.pexa.com.au/
- group: docs
  title: ''
  type: Documentation
  url: https://developer.pexa.com.au/
- group: start
  title: ''
  type: SignUp
  url: https://www.pexa.com.au/pexa-apis/
- group: commercial
  title: ''
  type: Pricing
  url: https://www.pexa.com.au/api-pricing/
- group: docs
  title: ''
  type: Documentation
  url: https://www.pexa.com.au/staticly-media/2024/10/PEXA_Integration_Principles-sm-1728949058.pdf
- group: auth
  title: ''
  type: Authentication
  url: https://auth.pexa.com.au/.well-known/openid-configuration
- group: operate
  title: ''
  type: StatusPage
  url: https://status.pexa.com.au/
- group: operate
  title: ''
  type: Support
  url: https://www.pexa.com.au/contact-us/
- group: company
  title: ''
  type: Blog
  url: https://www.pexa-group.com/content-hub/news/
- group: company
  title: ''
  type: About
  url: https://www.pexa-group.com/about/
- group: company
  title: ''
  type: InvestorRelations
  url: https://www.pexa-group.com/investor-centre/
- group: agent
  href: https://artifacts.apis.io/pexa/well-known/pexa-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/pexa-well-known.yml
- group: auth
  href: https://artifacts.apis.io/pexa/well-known/pexa-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/pexa-security.txt
- group: auth
  title: ''
  type: Security
  url: https://www.pexa.com.au/security/
- group: design
  href: https://artifacts.apis.io/pexa/conventions/pexa-conventions.yml
  title: ''
  type: Conventions
  url: conventions/pexa-conventions.yml
- group: design
  href: https://artifacts.apis.io/pexa/conventions/pexa-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/pexa-conventions.yml
- group: design
  href: https://artifacts.apis.io/pexa/errors/pexa-error-codes.yml
  title: ''
  type: ErrorCatalog
  url: errors/pexa-error-codes.yml
- group: design
  href: https://artifacts.apis.io/pexa/errors/pexa-problem-types.yml
  title: ''
  type: ErrorCodes
  url: errors/pexa-problem-types.yml
- group: design
  href: https://artifacts.apis.io/pexa/lifecycle/pexa-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/pexa-lifecycle.yml
- group: operate
  href: https://artifacts.apis.io/pexa/changelog/pexa-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/pexa-changelog.yml
- group: operate
  title: ''
  type: ChangeLog
  url: https://developer.pexa.com.au/Exchange/docs/changelog/
- group: start
  href: https://artifacts.apis.io/pexa/sandbox/pexa-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/pexa-sandbox.yml
- group: design
  href: https://artifacts.apis.io/pexa/conformance/pexa-conformance.yml
  title: ''
  type: Conformance
  url: conformance/pexa-conformance.yml
- group: auth
  title: ''
  type: Compliance
  url: https://compliance.pexa.com.au/
- group: design
  href: https://artifacts.apis.io/pexa/data-model/pexa-data-model.yml
  title: ''
  type: DataModel
  url: data-model/pexa-data-model.yml
- group: design
  href: https://artifacts.apis.io/pexa/components/pexa-components.yml
  title: ''
  type: Components
  url: components/pexa-components.yml
- group: build
  href: https://artifacts.apis.io/pexa/packages/pexa-packages.yml
  title: ''
  type: Packages
  url: packages/pexa-packages.yml
- group: agent
  href: https://artifacts.apis.io/pexa/mcp/pexa-mcp.yml
  title: ''
  type: X-MCPServerCandidate
  url: mcp/pexa-mcp.yml
- group: agent
  href: https://artifacts.apis.io/pexa/llms/pexa-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/pexa-llms.txt
- group: agent
  href: https://artifacts.apis.io/pexa/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/pexa/asyncapi/pexa-notification-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/pexa-notification-webhooks.yml
- group: other
  href: https://artifacts.apis.io/pexa/overlays/pexa-exchange-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/pexa-exchange-overlay.yaml
- group: other
  href: https://artifacts.apis.io/pexa/overlays/pexa-exchange-legacy-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/pexa-exchange-legacy-overlay.yaml
- group: other
  href: https://artifacts.apis.io/pexa/overlays/pexa-projects-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/pexa-projects-overlay.yaml
- group: other
  href: https://artifacts.apis.io/pexa/overlays/pexa-notification-service-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/pexa-notification-service-overlay.yaml
- group: other
  href: https://artifacts.apis.io/pexa/overlays/pexa-standalone-discharge-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/pexa-standalone-discharge-overlay.yaml
- group: other
  href: https://artifacts.apis.io/pexa/overlays/pexa-plus-marketplace-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/pexa-plus-marketplace-overlay.yaml
- group: other
  href: https://artifacts.apis.io/pexa/overlays/pexa-plus-marketplace-oas300-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/pexa-plus-marketplace-oas300-overlay.yaml
- group: start
  title: ''
  type: DeveloperPortal
  url: https://developer.pexa.com.au/
- group: docs
  title: ''
  type: APIReference
  url: https://developer.pexa.com.au/Exchange/api/apireference/
- group: start
  title: ''
  type: GettingStarted
  url: https://www.pexa.com.au/pexa-apis/
- group: operate
  title: ''
  type: HelpCenter
  url: https://help.pexa.com.au/s/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.pexa.com.au/terms-conditions/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.pexa.com.au/privacy-policy/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/PEXA-AU
- group: commercial
  href: https://artifacts.apis.io/pexa/terms/pexa-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/pexa-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/pexa/privacy/pexa-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/pexa-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/pexa/compliance/pexa-compliance.yml
  title: ''
  type: Attestations
  url: compliance/pexa-compliance.yml
- group: other
  href: https://artifacts.apis.io/pexa/eligibility/pexa-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/pexa-eligibility.yml
created: '2026-07-26'
description: 'PEXA (Property Exchange Australia) operates Australia''s dominant Electronic Lodgement Network (ELN), the digital rail on which property is settled and title dealings are lodged with the state land registries. Where the Australian real estate value chain splits into a listings duopoly (REA Group and Domain) sitting over progressively privatised state land registries, PEXA occupies the transaction layer underneath both — electronic conveyancing, settlement funds movement, digital signing and lodgement — and e-conveyancing is now effectively mandated for most dealings in most Australian jurisdictions, making PEXA the closest thing in the property sector to a required, national, machine-readable rail. Its API posture is correspondingly unusual: PEXA publishes a genuine developer portal at developer.pexa.com.au with Swagger UI reference documentation and machine-readable OpenAPI/Swagger contracts for the Exchange, Projects, Notification (webhooks), Standalone Discharge and PEXA
  Plus Marketplace APIs, and the ARNECC Model Operating Requirements oblige it to offer API access to third parties on an equivalent basis. But that surface is not self-serve: PEXA states plainly that access to the Developer Portal and to test or production credentials is contingent on having signed PEXA''s API Agreement, so a developer registers via a form, is validated and approved, signs an agreement, and is then issued OAuth 2.0 client credentials (or mutual TLS). RESO is absent — it is a North American MLS standard with no bearing on Australian e-conveyancing — so there is no RESO Web API or Data Dictionary certification here, and none should be expected. This is a well-documented, regulated, licensed-access API estate rather than an open one.'
finops:
- has_sources: true
  method: derived
  name: PEXA Finops
  primary_unit: ''
  service_category: ''
  slug: pexa-finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/pexa.png
layout: provider
modified: '2026-07-26'
name: PEXA
nav: Providers
network: true
overview: 'PEXA publishes 7 API contracts, indexed on the [APIs.io](https://apis.io/) network as 18 APIs, including Exchange API, Billing API, Conversation API, and 15 more. Tagged areas include Real Estate, Australia, Conveyancing, Property Settlement, and Land Registry.


  The PEXA catalog on APIs.io includes 1 event-driven AsyncAPI specification and 1 Spectral governance ruleset.


  PEXA''s developer surface includes authentication, developer portal, documentation, signup flow, pricing, support, engineering blog, and 53 more developer resources.'
plans:
- name: PEXA Plans Pricing
  plan_count: 0
  slug: pexa-plans-pricing
random_paper: 14
rules:
- authorship: generated
  effective_rule_count: 103
  extends:
  - spectral:oas
  name: PEXA API Rules
  rule_count: 62
  severity_counts:
    error: 42
    hint: 0
    info: 4
    warn: 16
  slug: pexa-rules
scopes:
- name: PEXA Scopes
  scope_count: 11
  slug: pexa-scopes
  summary_line: 11 scopes · clientCredentials/authorizationCode
score:
  band: strong
  composite: 57.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 4.5
      facet: regulatory
      mean: 15.1
      score: 45.1
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 53.19
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 56.98
  coverage:
    artifact_dirs: 40
    catalog_earned: 44.5
    catalog_earned_first_party: 0.0
    catalog_gap: 70.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 57.4
    contract_governance: 31.8
    contract_quality: 56.1
    developer_ergonomics: 53.7
    discoverability: 78.6
    operational_transparency: 40.5
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - australia
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - anz
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 57.0
  provenance:
    agentic_access: derived
    conformance: first-party
    contracts:
      callable: 33.3
      derived: 0
      marker_coverage: 0.0
      total: 17
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 45.1
  schema_version: 0.30.0
  scored_at: '2026-11-28'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/pexa/pexa-2026-07-27T125357.png
security:
- kind: authentication
  name: PEXA Authentication
  slug: pexa-authentication
  summary_line: oauth2/mutualTLS · 3 schemes
- kind: domain-security
  name: PEXA Domain Security
  slug: pexa-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
- kind: vulnerability-disclosure
  name: PEXA Vulnerability Disclosure
  slug: pexa-vulnerability-disclosure
  summary_line: Hackerone · security.txt · contact published
skill_count: 5
skills:
- name: Create a PEXA workspace and take it to settlement
  slug: pexa-create-workspace-and-settle
- name: Discharge a mortgage through PEXA
  slug: pexa-discharge-a-mortgage
- name: Order a title search and reconcile billing on PEXA Plus Marketplace
  slug: pexa-order-a-title-search
- name: Settle a multi-lot development through PEXA Projects
  slug: pexa-settle-a-multi-lot-project
- name: Subscribe to PEXA workspace events over webhooks
  slug: pexa-subscribe-to-workspace-events
slug: pexa
tags:
- Real Estate
- Australia
- Conveyancing
- Property Settlement
- Land Registry
- Title
- PropTech
- Mortgage
- Digital Signing
- Webhook
website: https://www.pexa.com.au/
---
