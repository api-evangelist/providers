---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - authentication
  - scopes
  - security
  - sandbox
  trial: false
  try_now: false
agent_readiness:
  band: agent-ready
  band_gated_from: agent-native
  dimensions:
    agent_card: false
    agent_skills: derived
    agentic_access: false
    agentic_commerce: false
    auth_clarity: served
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: true
    dynamic_client_registration: true
    error_semantics: verified
    event_surface_described: verified
    idempotency: false
    markdown_negotiation: na
    mcp_server: documented
    mcp_tool_quality: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: distinct
    pagination_ratio: false
    protected_resource_metadata: false
    rate_limit_signal: false
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 50.3
  scored_at: '2026-11-28'
api_count: 9
apis:
- baseURL: https://api.tackle.io
  baseurl_source: declared
  description: Operations for API Authentication
  name: Tackle.io Authentication API
  slug: tackleio-authentication-api
- baseURL: https://contracts.tackle.io
  baseurl_source: contract
  description: The Contracts API from Tackle.io — 2 operation(s) for contracts.
  name: Tackle.io Contracts API
  slug: tackleio-contracts-api
- baseURL: https://msft.offers.tackle.io
  baseurl_source: contract
  description: Microsoft marketplace currency and conversion helpers.
  name: Tackle.io Currencies API
  slug: tackleio-currencies-api
- baseURL: https://msft.cosell.tackle.io
  baseurl_source: contract
  description: 'Look up customer accounts in Microsoft Partner Center before creating a referral. Use these endpoints to determine `customerProfile.ids` and the `dealSensitivity` value (`USFed` vs `None`) you should '
  name: Tackle.io Customers API
  slug: tackleio-customers-api
- baseURL: https://api.tackle.io
  baseurl_source: declared
  description: The Disbursements API from Tackle.io — 1 operation(s) for disbursements.
  name: Tackle.io Disbursements API
  slug: tackleio-disbursements-api
- baseURL: https://scim.tackle.io
  baseurl_source: contract
  description: Legacy entitlements endpoint - returns flat role objects
  name: Tackle.io Entitlements API
  slug: tackleio-entitlements-api
- baseURL: https://scim.tackle.io
  baseurl_source: contract
  description: SCIM 2.0 Groups endpoint - returns full Group resources (RFC 7643 §4.2)
  name: Tackle.io Groups API
  slug: tackleio-groups-api
- baseURL: https://aws.cosell.tackle.io
  baseurl_source: contract
  description: Create (test-environment-only), read, update, and list co-sell invitations — AWS-led requests to partner with you on a specific opportunity. Use the update operation to accept or reject an invitation,
  name: Tackle.io Invitations API
  slug: tackleio-invitations-api
- baseURL: https://api.tackle.io
  baseurl_source: declared
  description: The Invoices API from Tackle.io — 1 operation(s) for invoices.
  name: Tackle.io Invoices API
  slug: tackleio-invoices-api
- baseURL: https://aws.offers.tackle.io/api
  baseurl_source: contract
  description: AWS Marketplace context endpoints used to assemble offers and amendments.
  name: Tackle.io Marketplace API
  slug: tackleio-marketplace-api
- baseURL: https://api.tackle.io
  baseurl_source: declared
  description: The Metering API from Tackle.io — 2 operation(s) for metering.
  name: Tackle.io Metering API
  slug: tackleio-metering-api
- baseURL: https://msft.offers.tackle.io
  baseurl_source: contract
  description: Buyer instruction notification operations.
  name: Tackle.io Notifications API
  slug: tackleio-notifications-api
- baseURL: https://aws.cosell.tackle.io
  baseurl_source: contract
  description: 'Create, read, update, and list co-sell opportunities — the partner- originated (Outbound / Partner Referral) and AWS-originated (Inbound / AWS Referral) deals tracked in AWS Partner Central. Includes '
  name: Tackle.io Opportunities API
  slug: tackleio-opportunities-api
- baseURL: https://msft.cosell.tackle.io
  baseurl_source: contract
  description: Look up partner organizations in Microsoft Partner Center. Use the returned `organizationId` when adding a non-Microsoft partner via `inviteContexts`.
  name: Tackle.io Partners API
  slug: tackleio-partners-api
- baseURL: https://msft.offers.tackle.io
  baseurl_source: contract
  description: Private offer lifecycle actions such as archive, cancel, and sync.
  name: Tackle.io Private Offer Actions API
  slug: tackleio-private-offer-actions-api
- baseURL: https://aws.offers.tackle.io/api
  baseurl_source: contract
  description: AWS private-offer lifecycle (create, read, update, cancel, push to marketplace).
  name: Tackle.io Private Offers API
  slug: tackleio-private-offers-api
- baseURL: https://msft.offers.tackle.io
  baseurl_source: contract
  description: Microsoft product and plan detail lookup.
  name: Tackle.io Products API
  slug: tackleio-products-api
- baseURL: https://msft.cosell.tackle.io
  baseurl_source: contract
  description: Create, read, update, and list events on Microsoft Partner Center co-sell referrals (both outbound and inbound).
  name: Tackle.io Referrals API
  slug: tackleio-referrals-api
- baseURL: https://api.tackle.io
  baseurl_source: declared
  description: Operations for Order Registrations
  name: Tackle.io Registrations API
  slug: tackleio-registrations-api
- baseURL: https://prospect.tackle.io
  baseurl_source: contract
  description: Score domains and search scored accounts.
  name: Tackle.io Scores API
  slug: tackleio-scores-api
- baseURL: https://scim.tackle.io
  baseurl_source: contract
  description: Service provider configuration and capabilities
  name: Tackle.io Service Provider API
  slug: tackleio-service-provider-api
- baseURL: https://gcp.cosell.tackle.io
  baseurl_source: contract
  description: Vendor-level reference data, including the picklist endpoint that supplies the acceptable values for opportunity fields.
  name: Tackle.io Settings API
  slug: tackleio-settings-api
- baseURL: https://aws.cosell.tackle.io
  baseurl_source: contract
  description: List the co-sell solutions registered with AWS Partner Central for your account. Solution identifiers are referenced by `solutions` on opportunities.
  name: Tackle.io Solutions API
  slug: tackleio-solutions-api
- baseURL: https://api.tackle.io
  baseurl_source: declared
  description: Operations for Subscriptions
  name: Tackle.io Subscriptions API
  slug: tackleio-subscriptions-api
- baseURL: https://scim.tackle.io
  baseurl_source: contract
  description: User management operations
  name: Tackle.io Users API
  slug: tackleio-users-api
- baseURL: https://api.tackle.io
  baseurl_source: declared
  conformant_ops: 0
  description: Operations for API Versions
  name: Tackle.io Version API
  slug: tackleio-version-api
- baseURL: https://api.tackle.io
  baseurl_source: declared
  description: Operations for Webhooks
  name: Tackle.io Webhooks API
  slug: tackleio-webhooks-api
artifact_total: 65
asyncapis:
- description: ''
  name: Tackleio Webhooks
  slug: tackleio-webhooks
collections:
- collection_type: open
  name: Tackle Public Contracts Authentication API
  slug: open-tackleio-authentication-api
- collection_type: open
  name: Tackle Public Authentication Contracts API
  slug: open-tackleio-contracts-api
- collection_type: open
  name: Tackle Public Contracts Authentication Currencies API
  slug: open-tackleio-currencies-api
- collection_type: open
  name: Tackle Public Contracts Authentication Customers API
  slug: open-tackleio-customers-api
- collection_type: open
  name: Tackle Public Contracts Authentication Disbursements API
  slug: open-tackleio-disbursements-api
- collection_type: open
  name: Tackle Public Contracts Authentication Entitlements API
  slug: open-tackleio-entitlements-api
- collection_type: open
  name: Tackle Public Contracts Authentication Groups API
  slug: open-tackleio-groups-api
- collection_type: open
  name: Tackle Public Contracts Authentication Invitations API
  slug: open-tackleio-invitations-api
- collection_type: open
  name: Tackle Public Contracts Authentication Invoices API
  slug: open-tackleio-invoices-api
- collection_type: open
  name: Tackle Public Contracts Authentication Marketplace API
  slug: open-tackleio-marketplace-api
- collection_type: open
  name: Tackle Public Contracts Authentication Metering API
  slug: open-tackleio-metering-api
- collection_type: open
  name: Tackle Public Contracts Authentication Notifications API
  slug: open-tackleio-notifications-api
- collection_type: open
  name: Tackle Public Contracts Authentication Opportunities API
  slug: open-tackleio-opportunities-api
- collection_type: open
  name: Tackle Public Contracts Authentication Partners API
  slug: open-tackleio-partners-api
- collection_type: open
  name: Tackle Public Contracts Authentication Private Offer Actions API
  slug: open-tackleio-private-offer-actions-api
- collection_type: open
  name: Tackle Public Contracts Authentication Private Offers API
  slug: open-tackleio-private-offers-api
- collection_type: open
  name: Tackle Public Contracts Authentication Products API
  slug: open-tackleio-products-api
- collection_type: open
  name: Tackle Contracts Authentication public API
  slug: open-tackleio-public-api
- collection_type: open
  name: Tackle Public Contracts Authentication Referrals API
  slug: open-tackleio-referrals-api
- collection_type: open
  name: Tackle Public Contracts Authentication Registrations API
  slug: open-tackleio-registrations-api
- collection_type: open
  name: Tackle Public Contracts Authentication Scores API
  slug: open-tackleio-scores-api
- collection_type: open
  name: Tackle Public Contracts Authentication Service Provider API
  slug: open-tackleio-service-provider-api
- collection_type: open
  name: Tackle Public Contracts Authentication Settings API
  slug: open-tackleio-settings-api
- collection_type: open
  name: Tackle Public Contracts Authentication Solutions API
  slug: open-tackleio-solutions-api
- collection_type: open
  name: Tackle Public Contracts Authentication Subscriptions API
  slug: open-tackleio-subscriptions-api
- collection_type: open
  name: Tackle Public Contracts Authentication Users API
  slug: open-tackleio-users-api
- collection_type: open
  name: Tackle Public Contracts Authentication Version API
  slug: open-tackleio-version-api
- collection_type: open
  name: Tackle Public Contracts Authentication Webhooks API
  slug: open-tackleio-webhooks-api
common:
- group: other
  href: https://artifacts.apis.io/tackleio/capabilities/tackleio-capability-edges.yml
  title: ''
  type: CapabilityMap
  url: capabilities/tackleio-capability-edges.yml
- group: other
  href: https://artifacts.apis.io/tackleio/overlays/tackleio-contracts-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/tackleio-contracts-overlay.yaml
- group: start
  title: ''
  type: DeveloperPortal
  url: https://developers.tackle.io/
- group: docs
  title: ''
  type: Documentation
  url: https://developers.tackle.io/docs/getting-started
- group: docs
  title: ''
  type: APIReference
  url: https://developers.tackle.io/reference
- group: start
  title: ''
  type: GettingStarted
  url: https://developers.tackle.io/docs/getting-started
- group: auth
  href: https://artifacts.apis.io/tackleio/authentication/tackleio-authentication.yml
  title: ''
  type: Authentication
  url: authentication/tackleio-authentication.yml
- group: auth
  href: https://artifacts.apis.io/tackleio/scopes/tackleio-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/tackleio-scopes.yml
- group: agent
  href: https://artifacts.apis.io/tackleio/well-known/tackleio-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/tackleio-well-known.yml
- group: agent
  href: https://artifacts.apis.io/tackleio/mcp/tackleio-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/tackleio-mcp.yml
- group: agent
  href: https://artifacts.apis.io/tackleio/llms/tackleio-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/tackleio-llms.txt
- group: agent
  href: https://artifacts.apis.io/tackleio/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/tackleio/conventions/tackleio-conventions.yml
  title: ''
  type: Conventions
  url: conventions/tackleio-conventions.yml
- group: design
  href: https://artifacts.apis.io/tackleio/errors/tackleio-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/tackleio-problem-types.yml
- group: design
  href: https://artifacts.apis.io/tackleio/conformance/tackleio-conformance.yml
  title: ''
  type: Conformance
  url: conformance/tackleio-conformance.yml
- group: auth
  href: https://artifacts.apis.io/tackleio/security/tackleio-trust-center.yml
  title: ''
  type: Compliance
  url: security/tackleio-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/tackleio/security/tackleio-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/tackleio-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/tackleio/security/tackleio-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/tackleio-domain-security.yml
- group: design
  href: https://artifacts.apis.io/tackleio/lifecycle/tackleio-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/tackleio-lifecycle.yml
- group: operate
  href: https://artifacts.apis.io/tackleio/lifecycle/tackleio-lifecycle.yml
  title: ''
  type: Deprecation
  url: lifecycle/tackleio-lifecycle.yml
- group: operate
  title: ''
  type: StatusPage
  url: https://status.tackle.io
- group: operate
  href: https://artifacts.apis.io/tackleio/changelog/tackleio-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/tackleio-changelog.yml
- group: design
  href: https://artifacts.apis.io/tackleio/data-model/tackleio-data-model.yml
  title: ''
  type: DataModel
  url: data-model/tackleio-data-model.yml
- group: start
  href: https://artifacts.apis.io/tackleio/sandbox/tackleio-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/tackleio-sandbox.yml
- group: design
  href: https://artifacts.apis.io/tackleio/asyncapi/tackleio-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/tackleio-webhooks.yml
- group: operate
  title: ''
  type: Support
  url: https://help.tackle.io/
- group: company
  title: ''
  type: Blog
  url: https://tackle.io/resources-category/blogs/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://tackle.io/terms-conditions/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://tackle.io/privacy-policy-tackle-platform/
- group: company
  title: ''
  type: Website
  url: https://tackle.io
- group: commercial
  href: https://artifacts.apis.io/tackleio/terms/tackleio-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/tackleio-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/tackleio/privacy/tackleio-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/tackleio-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/tackleio/eligibility/tackleio-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/tackleio-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/tackleio/ai-preferences/tackleio-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/tackleio-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/tackleio/data-license/tackleio-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/tackleio-data-license.yml
created: '2026-07-17'
description: 'Tackle.io is the Cloud Marketplace and Co-Sell platform that helps software vendors list, sell, co-sell, and meter through the AWS, Microsoft Azure, and Google Cloud marketplaces. The Tackle developer surface spans nine services: a core Platform API (authentication, webhooks, metering/usage records, products, subscriptions, disbursements, invoices, registrations), a Prospect buyer-signal scoring API, Co-Sell APIs for AWS Partner Central, Microsoft Partner Center, and Google Cloud, Private Offer APIs for the AWS and Microsoft marketplaces, a public Contracts API, and a SCIM 2.0 user-provisioning API. Authentication is OAuth 2.0 client-credentials (machine-to-machine) issuing short-lived JWT bearer tokens gated by fine-grained RBAC permissions.'
image: https://files.readme.io/f0c77fe-tackle-logo-light_1.png
layout: provider
mcp_servers:
- description: Remote MCP server over streamable HTTP.
  name: Tackle API MCP Server
  slug: tackle-api-mcp-server
modified: '2026-07-21'
name: Tackle.io
nav: Providers
network: true
overview: 'Tackle.io publishes 9 API contracts, indexed on the [APIs.io](https://apis.io/) network as 27 APIs, including Authentication API, Contracts API, Currencies API, and 24 more. Tagged areas include Company, Cloud, Cloud Marketplace, Co-Sell, and AWS Marketplace.


  The Tackle.io catalog on APIs.io includes 1 event-driven AsyncAPI specification and 1 Spectral governance ruleset.


  Tackle.io''s developer surface includes documentation, API reference, getting-started guide, authentication, changelog, sandbox, support, and 28 more developer resources.'
random_paper: 12
rules:
- authorship: generated
  effective_rule_count: 102
  extends:
  - spectral:oas
  name: Tackle.io API Rules
  rule_count: 61
  severity_counts:
    error: 41
    hint: 0
    info: 3
    warn: 17
  slug: tackleio-rules
scopes:
- name: Tackle.io Scopes
  scope_count: 0
  slug: tackleio-scopes
  summary_line: OAuth 2.0 · no documented scopes
score:
  band: strong
  composite: 62.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.73
      facet: regulatory
      mean: 15.1
      score: 33.3
      weight: 0.15
    - against: peer mean
      contribution: 5.4
      facet: upsert
      mean: 7.06
      score: 61.1
      weight: 0.1
    base: 54.09
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 62.23
  coverage:
    artifact_dirs: 34
    catalog_earned: 44.5
    catalog_earned_first_party: 0.0
    catalog_gap: 70.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 44.7
    contract_governance: 18.2
    contract_quality: 66.0
    developer_ergonomics: 66.1
    discoverability: 76.7
    operational_transparency: 42.9
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 62.2
  provenance:
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 27
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 33.3
  schema_version: 0.30.0
  scored_at: '2026-11-28'
  trend: flat
  upsert:
    applies: true
    score: 61.1
screenshot: https://apis.io/screenshots/tackleio/tackleio-2026-08-17T082241.png
security:
- kind: authentication
  name: Tackle.io Authentication
  slug: tackleio-authentication
  summary_line: apiKey/http/oauth2 · 5 schemes
- kind: domain-security
  name: Tackle.io Domain Security
  slug: tackleio-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: trust-center
  name: Tackle.io Trust Center
  slug: tackleio-trust-center
  summary_line: SOC 2
skill_count: 3
skills:
- name: create-aws-cosell-opportunity
  slug: tackleio-create-aws-cosell-opportunity
- name: create-aws-private-offer
  slug: tackleio-create-aws-private-offer
- name: score-buyer-domains
  slug: tackleio-score-buyer-domains
slug: tackleio
tags:
- Company
- Cloud
- Cloud Marketplace
- Co-Sell
- AWS Marketplace
- Azure Marketplace
- Google Cloud Marketplace
- Private Offers
- Metering
- SCIM
- Webhook
- B2B SaaS
website: https://tackle.io
---
