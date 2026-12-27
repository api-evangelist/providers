---
access_model:
  confidence: medium
  gated: none
  gated_source:
  - onboarding
  label: Free · Self-serve signup
  onboarding: self-serve
  pricing: free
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
    auth_clarity: bearer
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: verified
    event_surface_described: verified
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: paginated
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
  score: 35.5
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 6
  human_in_the_loop: 1
  name: Formstack Agentic Access
  operation_count: 13
  slug: formstack-agentic-access
  summary_line: 13 operations · 6 acting · 1 human-in-the-loop
api_count: 1
apis:
- description: REST API for creating, reading, updating, and deleting forms in a Formstack account, including form configuration, styling, and access rules.
  name: Formstack Forms API
  slug: forms
- description: Read, create, update, and delete form submissions; supports filtering by date, search, and field values. Returns submitted field data and metadata.
  name: Formstack Submissions API
  slug: submissions
- description: Programmatically manage form fields - text, select, file upload, signature, payment, calculation, and others - including ordering, validation, and conditional logic.
  name: Formstack Fields API
  slug: fields
- description: Configure webhook subscriptions to receive submission events at a customer-provided URL, with retry semantics for failed deliveries.
  name: Formstack Webhooks API
  slug: webhooks
- description: Manage folder organization for forms within a Formstack account.
  name: Formstack Folders API
  slug: folders
- description: Programmatic interface to Formstack Documents (formerly WebMerge) for generating PDFs, Word docs, and other templated documents from data payloads.
  name: Formstack Documents API
  slug: documents
- description: Electronic signature API for sending documents for signature, tracking status, and retrieving signed copies. Part of the Formstack Suite.
  name: Formstack Sign API
  slug: sign
- description: Workflow automation surface for routing submissions, documents, and approvals across multi-step business processes.
  name: Formstack Workflows API
  slug: workflows
- description: OAuth 2.0 authorization server used to authenticate API clients and issue access tokens for the Formstack REST API.
  name: Formstack OAuth 2.0
  slug: oauth2
- baseURL: https://www.formstack.com/api/v2
  baseurl_source: declared
  description: PartnerApi
  name: Formstack Partner API
  phrasing_intents:
  - id: listSubaccountMembershipPersonalAccessTokens
    intent: List a subaccount user's personal access tokens
    question: Which personal access tokens exist for a user in a subaccount?
  - id: createSubaccountMembershipPersonalAccessToken
    intent: Create a personal access token for a subaccount user
    question: How do I give a subaccount user a personal access token?
  - id: revokeSubaccountMembershipPersonalAccessToken
    intent: Revoke a subaccount user's personal access token
    question: How do I revoke a personal access token a subaccount user owns?
  - id: showSsoConfig
    intent: Get a subaccount's SSO configuration
    question: What SSO settings does a subaccount have?
  - id: listSubaccountProvisioningAvailableProducts
    intent: List products available for provisioning a subaccount
    question: Which products can I provision for a subaccount?
  - id: createNewSubaccountPreview
    intent: Preview provisioning a new subaccount
    question: Can I preview what a new subaccount would look like before creating it?
  - id: listSubaccounts
    intent: List subaccounts
    question: Which subaccounts exist under my organization?
  - id: createNewSubaccount
    intent: Create a new subaccount
    question: How do I create a new subaccount for a customer?
  phrasing_ops: 13
  slug: formstack-partnerapi-api
artifact_total: 30
collections:
- collection_type: open
  name: Formstack Webhooks
  slug: open-formstack-asyncapi
- collection_type: open
  name: Formstack Confirmations API
  slug: open-formstack-confirmations-api
- collection_type: open
  name: Formstack Confirmations Fields API
  slug: open-formstack-fields-api
- collection_type: open
  name: Formstack Confirmations Folders API
  slug: open-formstack-folders-api
- collection_type: open
  name: Formstack Confirmations Forms API
  slug: open-formstack-forms-api
- collection_type: open
  name: Formstack Confirmations Notifications API
  slug: open-formstack-notifications-api
- collection_type: open
  name: Formstack Confirmations Subaccounts API
  slug: open-formstack-subaccounts-api
- collection_type: open
  name: Formstack Confirmations Submissions API
  slug: open-formstack-submissions-api
- collection_type: open
  name: Formstack Confirmations Webhooks API
  slug: open-formstack-webhooks-api
- collection_type: open
  name: Formstack API
  slug: open-formstack
common:
- group: other
  href: https://artifacts.apis.io/formstack/capabilities/formstack-capability-edges.yml
  title: Formstack Business Capability Map
  type: CapabilityMap
  url: capabilities/formstack-capability-edges.yml
- group: commercial
  href: https://artifacts.apis.io/formstack/plans/formstack-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/formstack-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/formstack/rate-limits/formstack-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/formstack-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/formstack/finops/formstack-finops.yml
  title: ''
  type: FinOps
  url: finops/formstack-finops.yml
- group: agent
  href: https://artifacts.apis.io/formstack/agentic-access/formstack-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/formstack-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/formstack/security/formstack-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/formstack-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/formstack/security/formstack-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/formstack-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/formstack/security/formstack-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/formstack-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/formstack/authentication/formstack-authentication.yml
  title: ''
  type: Authentication
  url: authentication/formstack-authentication.yml
- group: auth
  href: https://artifacts.apis.io/formstack/scopes/formstack-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/formstack-scopes.yml
- group: company
  title: ''
  type: Website
  url: https://www.formstack.com/
- group: docs
  title: ''
  type: Documentation
  url: https://developers.formstack.com/
- group: operate
  title: ''
  type: ChangeLog
  url: https://developers.formstack.com/changelog
- group: agent
  title: ''
  type: LlmsText
  url: https://developers.formstack.com/llms.txt
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/formstack
- group: build
  title: ''
  type: GitHub
  url: https://github.com/formstack
- group: company
  title: ''
  type: Twitter
  url: https://twitter.com/Formstack
- group: company
  title: ''
  type: Blog
  url: https://www.formstack.com/blog/rss.xml
- group: other
  href: https://artifacts.apis.io/formstack/compliance/formstack-compliance.yml
  title: ''
  type: Attestations
  url: compliance/formstack-compliance.yml
created: '2026-05-23'
description: Formstack is a no-code workplace productivity platform spanning online forms, document generation, electronic signature, and workflow automation. The developer portal at developers.formstack.com exposes a REST API (v2025.0) for forms, submissions, fields, webhooks, folders, and partial submissions, plus product-specific surfaces for Formstack Documents, Formstack Sign, and Formstack Workflows. Authentication uses OAuth 2.0. Machine-readable indexes and OpenAPI artifacts are surfaced at developers.formstack.com/llms.txt.
finops:
- has_sources: false
  method: generated
  name: Formstack Finops
  primary_unit: ''
  service_category: API
  slug: formstack-finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/formstack.png
layout: provider
modified: '2026-05-30'
name: Formstack
nav: Providers
network: true
overview: 'Formstack publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 10 APIs, including Webhooks API, Partner API, and 8 more. Tagged areas include Forms, Documents, E-Signature, Workflow Automation, and No-Code.


  The Formstack catalog on APIs.io includes 1 Spectral governance ruleset.


  Formstack''s developer surface includes authentication, documentation, changelog, GitHub presence, engineering blog, and 14 more developer resources.'
plans:
- name: Formstack Plans Pricing
  plan_count: 1
  slug: formstack-plans-pricing
random_paper: 10
rate_limits:
- limit_count: 2
  name: Formstack Rate Limits
  slug: formstack-rate-limits
rules:
- authorship: generated
  effective_rule_count: 99
  extends:
  - spectral:oas
  name: Formstack API Rules
  rule_count: 58
  severity_counts:
    error: 53
    hint: 0
    info: 2
    warn: 3
  slug: formstack-rules
scopes:
- name: Formstack Scopes
  scope_count: 4
  slug: formstack-scopes
  summary_line: 4 scopes · authorizationCode
score:
  band: thin
  composite: 37.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.82
      facet: regulatory
      mean: 15.1
      score: 33.9
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 35.37
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 37.49
  coverage:
    artifact_dirs: 21
    catalog_earned: 45.5
    catalog_earned_first_party: 0.0
    catalog_gap: 69.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 14.9
    contract_governance: 13.6
    contract_quality: 61.5
    developer_ergonomics: 23.3
    discoverability: 73.2
    operational_transparency: 26.2
  previous_composite: 37.5
  provenance:
    agentic_access: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 50.0
      total: 2
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 33.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/formstack/formstack-2026-06-20T181438.png
security:
- kind: authentication
  name: Formstack Authentication
  slug: formstack-authentication
  summary_line: oauth2 · 1 scheme
- kind: domain-security
  name: Formstack Domain Security
  slug: formstack-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Formstack Vulnerability Disclosure
  slug: formstack-vulnerability-disclosure
  summary_line: no policy recorded
- kind: trust-center
  name: Formstack Trust Center
  slug: formstack-trust-center
  summary_line: SOC 2, ISO 27001, ISO 27017, ISO 27018, PCI DSS, HIPAA, FedRAMP, GDPR, CSA STAR
slug: formstack
tags:
- Forms
- Documents
- E-Signature
- Workflow Automation
- No-Code
- OAuth
- Authentication
website: https://www.formstack.com/
---
