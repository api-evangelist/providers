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
  band: agent-ready
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: bearer
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: derived
    event_surface_described: verified
    idempotency: documented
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
  score: 31.7
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 7
  human_in_the_loop: 0
  name: Palla Agentic Access
  operation_count: 13
  slug: palla-agentic-access
  summary_line: 13 operations · 7 acting
api_count: 7
apis:
- baseURL: https://api.platform.palla.app
  baseurl_source: declared
  description: An Account belongs to a User authorized to use Palla.
  name: Palla Accounts API
  slug: palla-accounts-api
- baseURL: https://api.platform.palla.app
  baseurl_source: declared
  description: Authentication endpoints return tokens for user access.
  name: Palla Auth API
  slug: palla-auth-api
- baseURL: https://api.platform.palla.app
  baseurl_source: declared
  description: Service health.
  name: Palla Health API
  slug: palla-health-api
- baseURL: https://api.platform.palla.app
  baseurl_source: declared
  description: A Link is a unique URL belonging to an Account, used to create Relationships.
  name: Palla Links API
  slug: palla-links-api
- baseURL: https://api.platform.palla.app
  baseurl_source: declared
  description: Payment Methods are used to send and/or receive Transfers.
  name: Palla Payment Methods API
  slug: palla-payment-methods-api
- baseURL: https://api.platform.palla.app
  baseurl_source: declared
  description: A Relationship is the connection between two Accounts.
  name: Palla Relationships API
  slug: palla-relationships-api
- baseURL: https://api.platform.palla.app
  baseurl_source: declared
  description: A Transfer is a record of funds sent to a Relationship.
  name: Palla Transfers API
  slug: palla-transfers-api
artifact_total: 22
asyncapis:
- description: ''
  name: Palla Webhooks
  slug: palla-webhooks
collections:
- collection_type: open
  name: Palla Platform Partner Accounts API
  slug: open-palla-accounts-api
- collection_type: open
  name: Palla Platform Partner Accounts Auth API
  slug: open-palla-auth-api
- collection_type: open
  name: Palla Platform Partner Accounts Health API
  slug: open-palla-health-api
- collection_type: open
  name: Palla Platform Partner Accounts Links API
  slug: open-palla-links-api
- collection_type: open
  name: Palla Platform Partner Accounts Payment Methods API
  slug: open-palla-payment-methods-api
- collection_type: open
  name: Palla Platform Partner Accounts Relationships API
  slug: open-palla-relationships-api
- collection_type: open
  name: Palla Platform Partner Accounts Transfers API
  slug: open-palla-transfers-api
common:
- group: other
  href: https://artifacts.apis.io/palla/overlays/palla-platform-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/palla-platform-overlay.yaml
- group: company
  title: ''
  type: Website
  url: https://www.palla.com
- group: start
  title: ''
  type: DeveloperPortal
  url: https://docs.platform.palla.app
- group: docs
  title: ''
  type: Documentation
  url: https://docs.platform.palla.app
- group: docs
  title: ''
  type: APIReference
  url: https://documenter.getpostman.com/view/306637/TzkyP11Z
- group: build
  title: ''
  type: Postman
  url: https://documenter.getpostman.com/view/306637/TzkyP11Z
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/PallaFinancial
- group: operate
  title: ''
  type: StatusPage
  url: https://status.palla.app
- group: commercial
  title: ''
  type: TermsOfService
  url: https://palla.app/terms-and-conditions
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://palla.app/privacy-policy
- group: auth
  href: https://artifacts.apis.io/palla/security/palla-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/palla-trust-center.yml
- group: auth
  title: ''
  type: Compliance
  url: https://trust.palla.com/
- group: build
  href: https://artifacts.apis.io/palla/packages/palla-packages.yml
  title: ''
  type: SDKs
  url: packages/palla-packages.yml
- group: build
  href: https://artifacts.apis.io/palla/packages/palla-packages.yml
  title: ''
  type: Packages
  url: packages/palla-packages.yml
- group: design
  href: https://artifacts.apis.io/palla/components/palla-components.yml
  title: ''
  type: Components
  url: components/palla-components.yml
- group: agent
  href: https://artifacts.apis.io/palla/mcp/palla-mcp.yml
  title: ''
  type: X-MCPServerCandidate
  url: mcp/palla-mcp.yml
- group: agent
  href: https://artifacts.apis.io/palla/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: agent
  href: https://artifacts.apis.io/palla/llms/palla-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/palla-llms.txt
- group: design
  href: https://artifacts.apis.io/palla/asyncapi/palla-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/palla-webhooks.yml
- group: design
  href: https://artifacts.apis.io/palla/conventions/palla-conventions.yml
  title: ''
  type: Conventions
  url: conventions/palla-conventions.yml
- group: design
  href: https://artifacts.apis.io/palla/conventions/palla-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/palla-conventions.yml
- group: design
  href: https://artifacts.apis.io/palla/errors/palla-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/palla-problem-types.yml
- group: design
  href: https://artifacts.apis.io/palla/lifecycle/palla-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/palla-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/palla/conformance/palla-conformance.yml
  title: ''
  type: Conformance
  url: conformance/palla-conformance.yml
- group: design
  href: https://artifacts.apis.io/palla/data-model/palla-data-model.yml
  title: ''
  type: DataModel
  url: data-model/palla-data-model.yml
- group: agent
  href: https://artifacts.apis.io/palla/well-known/palla-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/palla-well-known.yml
- group: auth
  href: https://artifacts.apis.io/palla/authentication/palla-authentication.yml
  title: ''
  type: Authentication
  url: authentication/palla-authentication.yml
- group: agent
  href: https://artifacts.apis.io/palla/agentic-access/palla-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/palla-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/palla/security/palla-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/palla-domain-security.yml
- group: commercial
  href: https://artifacts.apis.io/palla/terms/palla-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/palla-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/palla/privacy/palla-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/palla-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/palla/eligibility/palla-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/palla-eligibility.yml
created: '2026-07-17'
description: 'Palla Financial is a fintech infrastructure company that powers instant cross-border peer-to-peer (P2P) money transfers to 180+ countries. The Palla Platform Partner API lets trusted partners embed transfers into their own apps: exchange partner client credentials for a user-scoped Bearer token, then create and manage a user''s Account, encrypted Payment Methods, relationship Links, Relationships, and Transfers, with server-to-server transfer callbacks. Palla also ships embeddable UI (Embed, Checkout, Redirect) and a JavaScript Web SDK, with PCI-scoped card storage plus KYC, OFAC, card verification, fraud prevention, and transaction monitoring built in. Backed by Cowboy Ventures.'
image: https://www.palla.com/page-preview.png
layout: provider
modified: '2026-07-20'
name: Palla
nav: Providers
network: true
overview: 'Palla is listed with 7 APIs on the [APIs.io](https://apis.io/) network, including Accounts API, Auth API, Health API, and 4 more. Tagged areas include Company, Fintech, Payments, Cross-Border Payments, and Remittances.


  The Palla catalog on APIs.io includes 1 event-driven AsyncAPI specification and 1 Spectral governance ruleset.


  Palla''s developer surface includes documentation, API reference, authentication, and 29 more developer resources.'
random_paper: 2
rules:
- authorship: generated
  effective_rule_count: 109
  extends:
  - spectral:oas
  name: Palla API Rules
  rule_count: 68
  severity_counts:
    error: 63
    hint: 0
    info: 2
    warn: 3
  slug: palla-rules
score:
  band: developing
  composite: 40.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.45
      facet: regulatory
      mean: 19.5
      score: 29.2
      weight: 0.15
    - against: peer mean
      contribution: 0.4
      facet: upsert
      mean: 7.06
      score: 11.1
      weight: 0.1
    base: 38.72
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 40.58
  coverage:
    artifact_dirs: 31
    catalog_earned: 44.5
    catalog_earned_first_party: 0.0
    catalog_gap: 70.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 40.4
    contract_governance: 18.2
    contract_quality: 25.8
    developer_ergonomics: 50.6
    discoverability: 78.6
    operational_transparency: 31.0
  previous_composite: 40.6
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 8
      marker_coverage: 100.0
      total: 8
    mcp: derived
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
    score: 29.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 11.1
screenshot: https://apis.io/screenshots/palla/palla-2026-08-07T191320.png
security:
- kind: authentication
  name: Palla Authentication
  slug: palla-authentication
  summary_line: http/oauth2 · 2 schemes
- kind: domain-security
  name: Palla Domain Security
  slug: palla-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: trust-center
  name: Palla Trust Center
  slug: palla-trust-center
  summary_line: SOC 2, ISO 27001, PCI DSS, GDPR
skill_count: 2
skills:
- name: Connect two Palla accounts and track transfers
  slug: palla-connect-and-track-transfers
  url: https://artifacts.apis.io/palla/skills/palla-connect-and-track-transfers.md
- name: Onboard a Palla user and add a card
  slug: palla-onboard-and-add-card
  url: https://artifacts.apis.io/palla/skills/palla-onboard-and-add-card.md
slug: palla
tags:
- Company
- Fintech
- Payments
- Cross-Border Payments
- Remittances
- P2P Payments
- Money Transfer
- Embedded Finance
website: https://www.palla.com
---
