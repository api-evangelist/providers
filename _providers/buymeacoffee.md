---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - plans
  - authentication
  - scopes
  - rate-limits
  - security
  - sandbox
  trial: false
  try_now: false
agent_readiness:
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: bearer
    cli: na
    consent_identity: signal
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: documented
    event_surface_described: verified
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: na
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
  score: 27.5
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 0
  human_in_the_loop: 0
  name: Buy Me a Coffee Agentic Access
  operation_count: 6
  slug: buymeacoffee-agentic-access
  summary_line: 6 operations
api_count: 1
apis:
- description: Server-push HTTP webhooks configured in the dashboard (Integrations - New webhook). Buy Me a Coffee POSTs a JSON event envelope to a subscriber URL for donation, membership / recurring-donation, extra
  name: Buy Me a Coffee Webhooks
  slug: buymeacoffee-webhooks-api
- baseURL: https://developers.buymeacoffee.com/api/v1
  baseurl_source: declared
  description: Extras purchases (shop items and rewards). BETA.
  name: Buy Me a Coffee Extras API
  slug: buymeacoffee-extras-api
- baseURL: https://developers.buymeacoffee.com/api/v1
  baseurl_source: declared
  description: Recurring memberships / subscriptions (members).
  name: Buy Me a Coffee Subscriptions API
  slug: buymeacoffee-subscriptions-api
- baseURL: https://developers.buymeacoffee.com/api/v1
  baseurl_source: declared
  description: One-time supporters (tips / coffees) and their messages.
  name: Buy Me a Coffee Supporters API
  slug: buymeacoffee-supporters-api
artifact_total: 16
asyncapis:
- description: ''
  name: Buymeacoffee Webhooks
  slug: buymeacoffee-webhooks
collections:
- collection_type: open
  name: Buy Me a Coffee Extras API
  slug: open-buymeacoffee-extras-api
- collection_type: open
  name: Buy Me a Coffee Extras Subscriptions API
  slug: open-buymeacoffee-subscriptions-api
- collection_type: open
  name: Buy Me a Coffee Extras Supporters API
  slug: open-buymeacoffee-supporters-api
- collection_type: open
  name: Buy Me a Coffee API
  slug: open-buymeacoffee
common:
- group: design
  href: https://artifacts.apis.io/buymeacoffee/asyncapi/buymeacoffee-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/buymeacoffee-webhooks.yml
- group: design
  href: https://artifacts.apis.io/buymeacoffee/components/buymeacoffee-components.yml
  title: ''
  type: Components
  url: components/buymeacoffee-components.yml
- group: operate
  href: https://artifacts.apis.io/buymeacoffee/changelog/buymeacoffee-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/buymeacoffee-changelog.yml
- group: design
  href: https://artifacts.apis.io/buymeacoffee/conventions/buymeacoffee-conventions.yml
  title: ''
  type: Conventions
  url: conventions/buymeacoffee-conventions.yml
- group: start
  href: https://artifacts.apis.io/buymeacoffee/sandbox/buymeacoffee-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/buymeacoffee-sandbox.yml
- group: auth
  href: https://artifacts.apis.io/buymeacoffee/scopes/buymeacoffee-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/buymeacoffee-scopes.yml
- group: design
  href: https://artifacts.apis.io/buymeacoffee/lifecycle/buymeacoffee-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/buymeacoffee-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/buymeacoffee/errors/buymeacoffee-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/buymeacoffee-problem-types.yml
- group: design
  href: https://artifacts.apis.io/buymeacoffee/conformance/buymeacoffee-conformance.yml
  title: ''
  type: Conformance
  url: conformance/buymeacoffee-conformance.yml
- group: agent
  href: https://artifacts.apis.io/buymeacoffee/llms/buymeacoffee-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/buymeacoffee-llms.txt
- group: auth
  href: https://artifacts.apis.io/buymeacoffee/well-known/buymeacoffee-help-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/buymeacoffee-help-security.txt
- group: agent
  href: https://artifacts.apis.io/buymeacoffee/well-known/buymeacoffee-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/buymeacoffee-well-known.yml
- group: other
  href: https://artifacts.apis.io/buymeacoffee/hosts/buymeacoffee-hosts.yml
  title: ''
  type: Hosts
  url: hosts/buymeacoffee-hosts.yml
- group: build
  href: https://artifacts.apis.io/buymeacoffee/integrations/buymeacoffee-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/buymeacoffee-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/buymeacoffee/vendors/buymeacoffee-vendors.yml
  title: ''
  type: Vendors
  url: vendors/buymeacoffee-vendors.yml
- group: build
  href: https://artifacts.apis.io/buymeacoffee/packages/buymeacoffee-packages.yml
  title: ''
  type: SDKs
  url: packages/buymeacoffee-packages.yml
- group: build
  href: https://artifacts.apis.io/buymeacoffee/packages/buymeacoffee-packages.yml
  title: ''
  type: Packages
  url: packages/buymeacoffee-packages.yml
- group: other
  title: ''
  type: Leadership
  url: https://buymeacoffee.com/team
- group: start
  title: ''
  type: GettingStarted
  url: http://help.buymeacoffee.com/en/articles/15743173-how-to-setup-and-use-buy-me-a-coffee-webhooks
- group: company
  title: ''
  type: Blog
  url: https://buymeacoffee.com/blog/
- group: company
  title: ''
  type: BlogRSS
  url: https://buymeacoffee.com/blog/feed/
- group: agent
  href: https://artifacts.apis.io/buymeacoffee/agentic-access/buymeacoffee-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/buymeacoffee-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/buymeacoffee/security/buymeacoffee-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/buymeacoffee-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/buymeacoffee/authentication/buymeacoffee-authentication.yml
  title: ''
  type: Authentication
  url: authentication/buymeacoffee-authentication.yml
- group: company
  title: ''
  type: Website
  url: https://www.buymeacoffee.com
- group: docs
  title: ''
  type: Documentation
  url: https://developers.buymeacoffee.com/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://developers.buymeacoffee.com/
- group: docs
  title: ''
  type: APIReference
  url: https://developers.buymeacoffee.com/#/apireference
- group: operate
  title: ''
  type: Support
  url: https://help.buymeacoffee.com/en/
- group: start
  title: ''
  type: SignUp
  url: https://buymeacoffee.com/signup
- group: commercial
  title: ''
  type: TermsOfService
  url: https://buymeacoffee.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://buymeacoffee.com/privacy-policy
- group: auth
  title: ''
  type: Security
  url: https://buymeacoffee.com/security
- group: commercial
  href: https://artifacts.apis.io/buymeacoffee/plans/buymeacoffee-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/buymeacoffee-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/buymeacoffee/rate-limits/buymeacoffee-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/buymeacoffee-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/buymeacoffee/finops/buymeacoffee-finops.yml
  title: ''
  type: FinOps
  url: finops/buymeacoffee-finops.yml
created: '2026-07-05'
description: Buy Me a Coffee is a creator-support platform that lets fans tip creators ("buy a coffee"), subscribe to recurring memberships, and buy extras from a creator's shop. Its developer API is a read-only REST interface (base https://developers.buymeacoffee.com/api/v1) authenticated with a personal access Bearer token created self-serve in the Developer Dashboard. The API exposes a creator's own one-time supporters, memberships/subscriptions, and extra purchases, and the platform also delivers server-push webhooks for donation, membership, and shop events. Buy Me a Coffee charges a flat 5% platform fee on transactions with no monthly fee.
finops:
- has_sources: true
  method: generated
  name: Buy Me a Coffee Finops
  primary_unit: ''
  service_category: Creator Monetization and Payments
  slug: buymeacoffee-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/buymeacoffee.png
layout: provider
modified: '2026-10-06'
name: Buy Me a Coffee
nav: Providers
network: true
overview: 'Buy Me a Coffee publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 4 APIs, including Webhooks, Extras API, Subscriptions API, and 1 more. Tagged areas include Creator Economy, Membership, Subscription, Tips, and Payments.


  The Buy Me a Coffee catalog on APIs.io includes 1 event-driven AsyncAPI specification.


  Buy Me a Coffee''s developer surface includes changelog, sandbox, getting-started guide, engineering blog, authentication, documentation, API reference, and 29 more developer resources.'
plans:
- name: Buy Me a Coffee Plans Pricing
  plan_count: 2
  slug: buymeacoffee-plans-pricing
random_paper: 19
rate_limits:
- limit_count: 0
  name: Buy Me a Coffee Rate Limits
  slug: buymeacoffee-rate-limits
scopes:
- name: Buy Me a Coffee Scopes
  scope_count: 1
  slug: buymeacoffee-scopes
  summary_line: 1 scope
score:
  band: developing
  composite: 49.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.98
      facet: regulatory
      mean: 19.5
      score: 32.7
      weight: 0.15
    base: 47.71
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 49.69
  coverage:
    artifact_dirs: 32
    catalog_earned: 40.0
    catalog_earned_first_party: 8.0
    catalog_gap: 75.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 44.7
    contract_governance: 18.2
    contract_quality: 45.6
    developer_ergonomics: 67.4
    discoverability: 76.8
    operational_transparency: 31.0
  previous_composite: 49.7
  provenance:
    agentic_access: derived
    conformance: first-party
    contracts:
      callable: 0.0
      derived: 0
      marker_coverage: 0.0
      total: 1
    mcp: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Payments
    regime_id: payments
    score: 32.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/buymeacoffee/buymeacoffee-2026-07-25T204126.png
security:
- kind: authentication
  name: Buy Me a Coffee Authentication
  slug: buymeacoffee-authentication
  summary_line: http/hmac · 2 schemes
- kind: domain-security
  name: Buy Me a Coffee Domain Security
  slug: buymeacoffee-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: buymeacoffee
tags:
- Creator Economy
- Membership
- Subscription
- Tips
- Payments
- Donations
website: https://www.buymeacoffee.com
---
