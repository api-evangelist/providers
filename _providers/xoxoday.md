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
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: verified
    event_surface_described: verified
    idempotency: false
    markdown_negotiation: true
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 52.7
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 3
  human_in_the_loop: 1
  name: Xoxoday Agentic Access
  operation_count: 4
  slug: xoxoday-agentic-access
  summary_line: 4 operations · 3 acting · 1 human-in-the-loop
api_count: 1
apis:
- description: API for creating and sending personalized reward links via email, SMS, or chat. Supports campaign management, link generation, and link delivery without requiring recipients to have a Xoxoday account.
  name: Xoxoday Reward Links API
  slug: reward-links-api
- description: API for distributing, tracking, and managing loyalty and engagement points programs. Supports sending points to users, canceling points transactions, and fetching points balances for loyalty and recog
  name: Xoxoday Reward Points API
  slug: reward-points-api
- description: API for embedding a white-labeled reward storefront into existing applications via SSO/SAML. Enables end-users to browse and redeem rewards from a branded marketplace without leaving the host applicat
  name: Xoxoday Storefront Integration API
  slug: storefront-integration-api
- description: Token generation, validation, and refresh
  name: Xoxoday Authentication API
  slug: REDACTED_SLACK_TOKEN
- baseURL: https://accounts.xoxoday.com/chef
  baseurl_source: declared
  description: Browse and order gift card vouchers
  name: Xoxoday Gift Cards API
  slug: xoxoday-gift-cards-api
- description: Generate and send personalized reward links
  name: Xoxoday Reward Links API
  slug: REDACTED_SLACK_TOKEN
- baseURL: https://accounts.xoxoday.com/chef
  baseurl_source: declared
  description: Token generation, validation, and refresh
  name: Xoxoday Authentication API
  slug: xoxoday-authentication-api
- baseURL: https://accounts.xoxoday.com/chef
  baseurl_source: declared
  description: Generate and send personalized reward links
  name: Xoxoday Reward Links API
  slug: xoxoday-reward-links-api
artifact_total: 32
asyncapis:
- description: ''
  name: Xoxoday Webhooks
  slug: xoxoday-webhooks
collections:
- collection_type: open
  name: Xoxoday Plum Rewards Authentication API
  slug: open-xoxoday-authentication-api
- collection_type: open
  name: Xoxoday Plum Rewards Authentication Balance API
  slug: open-xoxoday-balance-api
- collection_type: open
  name: Xoxoday Plum Rewards Authentication Gift Cards API
  slug: open-xoxoday-gift-cards-api
- collection_type: open
  name: Xoxoday Plum Rewards Authentication Orders API
  slug: open-xoxoday-orders-api
- collection_type: open
  name: Xoxoday Plum Rewards Authentication Payments API
  slug: open-xoxoday-payments-api
- collection_type: open
  name: Xoxoday Plum Rewards Authentication Reward Links API
  slug: open-xoxoday-reward-links-api
- collection_type: open
  name: Xoxoday Plum Rewards Authentication Reward Points API
  slug: open-xoxoday-reward-points-api
common:
- group: agent
  href: https://artifacts.apis.io/xoxoday/agentic-access/xoxoday-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/xoxoday-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/xoxoday/security/xoxoday-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/xoxoday-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/xoxoday/security/xoxoday-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/xoxoday-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/xoxoday/security/xoxoday-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/xoxoday-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/xoxoday/authentication/xoxoday-authentication.yml
  title: ''
  type: Authentication
  url: authentication/xoxoday-authentication.yml
- group: design
  href: https://artifacts.apis.io/xoxoday/errors/xoxoday-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/xoxoday-problem-types.yml
- group: build
  href: https://artifacts.apis.io/xoxoday/integrations/xoxoday-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/xoxoday-integration-edges.yml
- group: design
  href: https://artifacts.apis.io/xoxoday/rules/xoxoday-rules.yml
  title: ''
  type: Spectral
  url: rules/xoxoday-rules.yml
- group: design
  href: https://artifacts.apis.io/xoxoday/json-ld/xoxoday-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/xoxoday-context.jsonld
- group: design
  href: https://artifacts.apis.io/xoxoday/vocabulary/xoxoday-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/xoxoday-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/xoxoday/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/xoxoday/asyncapi/xoxoday-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/xoxoday-webhooks.yml
- group: design
  href: https://artifacts.apis.io/xoxoday/data-model/xoxoday-data-model.yml
  title: ''
  type: DataModel
  url: data-model/xoxoday-data-model.yml
- group: auth
  title: ''
  type: Compliance
  url: https://trust.xoxoday.com/
- group: design
  href: https://artifacts.apis.io/xoxoday/conformance/xoxoday-conformance.yml
  title: ''
  type: Conformance
  url: conformance/xoxoday-conformance.yml
- group: agent
  href: https://artifacts.apis.io/xoxoday/llms/xoxoday-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/xoxoday-llms.txt
- group: agent
  href: https://artifacts.apis.io/xoxoday/well-known/xoxoday-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/xoxoday-well-known.yml
- group: other
  href: https://artifacts.apis.io/xoxoday/hosts/xoxoday-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/xoxoday-hosts.yml
- group: other
  href: https://artifacts.apis.io/xoxoday/vendors/xoxoday-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/xoxoday-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.xoxoday.com/terms
- group: auth
  title: ''
  type: Security
  url: https://www.xoxoday.com/security
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.xoxoday.com/privacy
- group: start
  title: ''
  type: Login
  url: https://api-docs.xoxoday.com/login
- group: start
  title: ''
  type: DeveloperPortal
  url: https://developer.xoxoday.com
- group: docs
  title: ''
  type: APIReference
  url: https://developers.xoxoday.com/reference
- group: start
  title: ''
  type: GettingStarted
  url: https://developers.xoxoday.com/docs/storefront-integrations
- group: auth
  href: https://artifacts.apis.io/xoxoday/scopes/xoxoday-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/xoxoday-scopes.yml
- group: company
  title: ''
  type: Website
  url: https://www.xoxoday.com/
- group: docs
  title: ''
  type: Documentation
  url: https://developers.xoxoday.com/docs/overview
- group: build
  title: ''
  type: GitHubOrg
  url: https://github.com/xoxoday
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/xoxoday/
- group: company
  title: ''
  type: Blog
  url: https://blog.xoxoday.com/
- group: commercial
  title: ''
  type: Pricing
  url: https://plum.xoxoday.com/pricing
- group: operate
  title: ''
  type: StatusPage
  url: https://status.xoxoday.com/
- group: other
  title: ''
  type: X
  url: https://twitter.com/thexoxoday
- group: commercial
  href: https://artifacts.apis.io/xoxoday/finops/xoxoday-finops.yml
  title: ''
  type: FinOps
  url: finops/xoxoday-finops.yml
- group: other
  href: https://artifacts.apis.io/xoxoday/compliance/xoxoday-compliance.yml
  title: ''
  type: Attestations
  url: compliance/xoxoday-compliance.yml
coverage:
  checked: '2026-12-23'
  detail: Access to OpenAPI spec at https://api.xoxoday.com/openapi.json returns 403 Forbidden, indicating the API is behind authentication.
  evidence:
  - status: 403
    url: https://api.xoxoday.com/openapi.json
  reason: auth-required
  state: gated
created: '2026-06-13'
description: Xoxoday is an AI-powered enterprise platform for rewards, loyalty, and incentive operations. Its Plum Rewards API enables organizations to programmatically distribute digital rewards including gift cards, merchandise, experiences, travel, mobile top-ups, and charitable donations across 150+ countries. The platform supports employee recognition workflows, sales incentive programs, customer loyalty campaigns, and channel partner rewards through REST APIs, webhook integrations, and a white-labeled storefront.
finops:
- has_sources: false
  method: generated
  name: Xoxoday Finops
  primary_unit: ''
  service_category: ''
  slug: xoxoday-finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/xoxoday.png
json_schemas:
- name: PlumRequest
  property_count: 3
  slug: xoxoday-plum-request
- name: PlumResponse
  property_count: 1
  slug: xoxoday-plum-response
- name: TokenResponse
  property_count: 3
  slug: xoxoday-token-response
jsonld:
- class_count: 14
  name: Xoxoday Context
  property_count: 35
  slug: xoxoday-context
- class_count: 16
  name: Xoxoday Context
  property_count: 0
  slug: xoxoday
layout: provider
modified: '2026-06-13'
name: Xoxoday
nav: Providers
network: true
overview: 'Xoxoday publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 8 APIs, including Gift Cards API, Authentication API, Reward Links API, and 5 more. Tagged areas include Rewards, Employee Engagement, Gift Cards, Incentives, and Loyalty.


  The Xoxoday catalog on APIs.io includes 1 event-driven AsyncAPI specification, 2 JSON-LD contexts, and 1 Spectral governance ruleset.


  Xoxoday''s developer surface includes authentication, API reference, getting-started guide, documentation, engineering blog, pricing, and 31 more developer resources.'
plans:
- name: Xoxoday Plans Pricing
  plan_count: 0
  slug: xoxoday-plans-pricing
random_paper: 20
rate_limits:
- limit_count: 0
  name: Xoxoday Rate Limits
  slug: xoxoday-rate-limits
rules:
- authorship: generated
  effective_rule_count: 97
  extends:
  - spectral:oas
  name: Xoxoday API Rules
  rule_count: 56
  severity_counts:
    error: 54
    hint: 0
    info: 1
    warn: 1
  slug: xoxoday-rules
scopes:
- name: Xoxoday Scopes
  scope_count: 2
  slug: xoxoday-scopes
  summary_line: 2 scopes · clientCredentials
score:
  band: strong
  composite: 57.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 3.54
      facet: regulatory
      mean: 19.5
      score: 43.1
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 54.78
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 57.62
  coverage:
    artifact_dirs: 32
    catalog_earned: 53.8
    catalog_earned_first_party: 0.0
    catalog_gap: 61.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 18.4
  facets:
    access_clarity: 53.2
    contract_governance: 22.0
    contract_quality: 67.8
    developer_ergonomics: 57.6
    discoverability: 83.9
    operational_transparency: 35.7
  previous_composite: 39.2
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 3
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Payments
    regime_id: payments
    score: 43.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: rising
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/xoxoday/xoxoday-2026-06-20T201711.png
security:
- kind: authentication
  name: Xoxoday Authentication
  slug: xoxoday-authentication
  summary_line: http/oauth2 · 2 schemes
- kind: domain-security
  name: Xoxoday Domain Security
  slug: xoxoday-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
- kind: vulnerability-disclosure
  name: Xoxoday Vulnerability Disclosure
  slug: xoxoday-vulnerability-disclosure
  summary_line: no policy recorded
- kind: trust-center
  name: Xoxoday Trust Center
  slug: xoxoday-trust-center
  summary_line: SOC 2, ISO 27001, GDPR
skill_count: 1
skills:
- name: xoxoday-authenticate
  slug: xoxoday-authenticate
  url: https://artifacts.apis.io/xoxoday/skills/xoxoday-authenticate.md
slug: xoxoday
tags:
- Rewards
- Employee Engagement
- Gift Cards
- Incentives
- Loyalty
- Recognition
- Digital Rewards
- Points Programs
- Redemptions
- Fintech
- Loyalty & Incentives
website: https://www.xoxoday.com/
---
